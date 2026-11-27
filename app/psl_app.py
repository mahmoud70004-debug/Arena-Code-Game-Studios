import base64
import html
import json
import os
import subprocess
import sys
import threading
import time
import urllib.parse
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import httpx

# ==============================================================================
# 1. المسارات والإعدادات التلقائية (Pottsfield Studio Lab / PSL)
# ==============================================================================
ROOT_DIR = Path(__file__).resolve().parent
ENV_FILE = ROOT_DIR / ".env"
WORKSPACE_DIR = ROOT_DIR / "workspace"
INBOX_DIR = ROOT_DIR / "inbox"
DATA_DIR = ROOT_DIR / ".psl_data"
ARTIFACTS_DIR = DATA_DIR / "artifacts"

STATE_FILE = DATA_DIR / "state.json"
MEMORY_FILE = DATA_DIR / "memory.md"
LOG_FILE = DATA_DIR / "activity.log"
HISTORY_FILE = DATA_DIR / "ui_messages.json"

DEFAULT_BASE_URL = "https://api.tokenrouter.com/v1"
DEFAULT_MODEL = "deepseek/deepseek-v4.1-flash-1017-free"
DEFAULT_BRANCH = "main"
WEB_PORT = int(os.environ.get("PSL_WEB_PORT", "8765"))

for folder in (WORKSPACE_DIR, INBOX_DIR, DATA_DIR, ARTIFACTS_DIR):
    folder.mkdir(parents=True, exist_ok=True)


def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_event(message: str) -> None:
    line = f"[{now_iso()}] {message}\n"
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(line)


def atomic_write_text(target: Path, content: str) -> None:
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, target)


def read_env_dict() -> dict:
    data = {}
    if ENV_FILE.exists():
        for raw_line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def write_env_dict(values: dict) -> None:
    ordered_keys = [
        "TOKENROUTER_API_KEY",
        "TOKENROUTER_BASE_URL",
        "TOKENROUTER_MODEL",
        "GITHUB_TOKEN",
        "GITHUB_REPO",
        "GITHUB_BRANCH",
    ]
    current = read_env_dict()
    current.update({k: v for k, v in values.items() if v is not None})

    lines = [f"{k}={current.get(k, '')}" for k in ordered_keys]
    for k, v in current.items():
        if k not in ordered_keys:
            lines.append(f"{k}={v}")

    atomic_write_text(ENV_FILE, "\n".join(lines) + "\n")
    for k, v in current.items():
        os.environ[k] = v


def load_env_file() -> None:
    if not ENV_FILE.exists():
        write_env_dict({
            "TOKENROUTER_API_KEY": "",
            "TOKENROUTER_BASE_URL": DEFAULT_BASE_URL,
            "TOKENROUTER_MODEL": DEFAULT_MODEL,
            "GITHUB_TOKEN": "",
            "GITHUB_REPO": "",
            "GITHUB_BRANCH": DEFAULT_BRANCH,
        })
    for k, v in read_env_dict().items():
        if k and (k not in os.environ or not os.environ[k]):
            os.environ[k] = v


load_env_file()


def get_runtime_config() -> dict:
    return {
        "api_key": os.environ.get("TOKENROUTER_API_KEY", "").strip(),
        "base_url": (os.environ.get("TOKENROUTER_BASE_URL") or DEFAULT_BASE_URL).strip().rstrip("/"),
        "model": (os.environ.get("TOKENROUTER_MODEL") or DEFAULT_MODEL).strip(),
        "github_token": os.environ.get("GITHUB_TOKEN", "").strip(),
        "github_repo": os.environ.get("GITHUB_REPO", "").strip(),
        "github_branch": (os.environ.get("GITHUB_BRANCH") or DEFAULT_BRANCH).strip() or DEFAULT_BRANCH,
    }


# ==============================================================================
# 2. حفظ الحالة والذاكرة وسجل الرسائل للواجهة
# ==============================================================================
def default_state() -> dict:
    return {
        "turns": 0,
        "updated_at": now_iso(),
        "busy": False,
        "background_keepalive": True,
        "assets": {},
    }


def load_state() -> dict:
    if STATE_FILE.exists():
        try:
            data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            base = default_state()
            base.update(data)
            return base
        except Exception:
            pass
    st = default_state()
    save_state(st)
    return st


def save_state(state: dict) -> None:
    state["updated_at"] = now_iso()
    atomic_write_text(STATE_FILE, json.dumps(state, ensure_ascii=False, indent=2))


def load_ui_messages() -> list:
    if HISTORY_FILE.exists():
        try:
            return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return []


def append_ui_message(role: str, text: str, meta: str = "") -> None:
    msgs = load_ui_messages()
    msgs.append({
        "id": int(time.time() * 1000),
        "role": role,  # "user" | "assistant" | "tool" | "system"
        "text": text,
        "meta": meta,
        "time": datetime.now().strftime("%H:%M"),
    })
    atomic_write_text(HISTORY_FILE, json.dumps(msgs[-200:], ensure_ascii=False, indent=2))


def clear_ui_messages() -> None:
    atomic_write_text(HISTORY_FILE, json.dumps([], ensure_ascii=False, indent=2))


def load_memory() -> str:
    if MEMORY_FILE.exists():
        return MEMORY_FILE.read_text(encoding="utf-8")
    initial = "# ذاكرة المشروع المستمرة\n\n- لا توجد ملاحظات سابقة بعد.\n"
    atomic_write_text(MEMORY_FILE, initial)
    return initial


def save_memory(content: str) -> None:
    atomic_write_text(MEMORY_FILE, content)


def save_artifact(filename: str, content: str) -> Path:
    target = ARTIFACTS_DIR / Path(filename).name
    atomic_write_text(target, content)
    return target


def safe_workspace_path(rel_path: str) -> Path:
    clean = rel_path.lstrip("/\\")
    target = (WORKSPACE_DIR / clean).resolve()
    if target != WORKSPACE_DIR and WORKSPACE_DIR not in target.parents:
        raise ValueError(f"مسار مرفوض خارج مجلد العمل: {rel_path}")
    return target


# ==============================================================================
# 3. الإعداد السريع عند أول تشغيل
# ==============================================================================
def prompt_val(label: str, current: str = "", secret: bool = False) -> str:
    suffix = ""
    if current:
        shown = (current[:4] + "..." + current[-4:]) if (secret and len(current) > 8) else ("****" if secret else current)
        suffix = f" [{shown} — Enter للإبقاء]"
    ans = input(f"{label}{suffix}: ").strip()
    return ans if ans else current


def first_run_setup() -> None:
    cfg = get_runtime_config()
    print("\n--- إعداد الربط الأولي (اضغط Enter لتخطي الاختياري) ---")
    api_key = prompt_val("مفتاح API Key", cfg["api_key"], secret=True)
    while not api_key:
        api_key = input("مفتاح API Key مطلوب: ").strip()

    base_url = prompt_val("رابط المزود Base URL", cfg["base_url"] or DEFAULT_BASE_URL)
    model = prompt_val("النموذج Model", cfg["model"] or DEFAULT_MODEL)
    gh_token = prompt_val("GitHub Token (اختياري)", cfg["github_token"], secret=True)
    gh_repo = prompt_val("GitHub Repo مثل user/repo (اختياري)", cfg["github_repo"])
    gh_branch = prompt_val("GitHub Branch", cfg["github_branch"] or DEFAULT_BRANCH)

    write_env_dict({
        "TOKENROUTER_API_KEY": api_key,
        "TOKENROUTER_BASE_URL": base_url.rstrip("/"),
        "TOKENROUTER_MODEL": model,
        "GITHUB_TOKEN": gh_token,
        "GITHUB_REPO": gh_repo,
        "GITHUB_BRANCH": gh_branch or DEFAULT_BRANCH,
    })
    print("تم الحفظ.\n")


# ==============================================================================
# 4. أدوات الوكيل (ملفات، صور/أصول، بايثون، GitHub)
# ==============================================================================
def tool_list_files(subdir: str = "") -> str:
    base = safe_workspace_path(subdir) if subdir else WORKSPACE_DIR
    if not base.exists():
        return "المجلد غير موجود."
    files = [str(p.relative_to(WORKSPACE_DIR)) for p in sorted(base.rglob("*")) if p.is_file()]
    return json.dumps(files[:300], ensure_ascii=False)


def tool_read_file(path: str, max_chars: int = 14000) -> str:
    p = safe_workspace_path(path)
    if not p.exists() or not p.is_file():
        return "الملف غير موجود."
    txt = p.read_text(encoding="utf-8", errors="replace")
    if len(txt) > max_chars:
        return txt[:max_chars] + f"\n... [تم الاقتطاع؛ الطول الكلي {len(txt)} حرف]"
    return txt


def tool_write_file(path: str, content: str) -> str:
    p = safe_workspace_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(p, content)
    log_event(f"كتابة: {path} ({len(content)} حرف)")
    return f"تم حفظ {path} ({len(content)} حرف)."


def tool_list_inbox() -> str:
    items = [
        {"name": f.name, "size_bytes": f.stat().st_size}
        for f in sorted(INBOX_DIR.iterdir())
        if f.is_file()
    ]
    return json.dumps(items, ensure_ascii=False)


def tool_import_asset(filename: str, dest_rel_path: str, description: str = "") -> str:
    src = (INBOX_DIR / Path(filename).name).resolve()
    if not src.exists() or not src.is_file():
        return f"الملف غير موجود في inbox: {filename}"
    dst = safe_workspace_path(dest_rel_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(src.read_bytes())

    st = load_state()
    st["assets"][dest_rel_path] = {
        "source_name": src.name,
        "size_bytes": dst.stat().st_size,
        "description": description,
        "imported_at": now_iso(),
    }
    save_state(st)
    log_event(f"استيراد: {src.name} -> {dest_rel_path}")
    return f"تم استيراد {src.name} إلى {dest_rel_path}."


def tool_run_python(rel_path: str, timeout_sec: int = 30) -> str:
    p = safe_workspace_path(rel_path)
    if not p.exists() or p.suffix != ".py":
        return "ملف بايثون غير موجود أو صيغته ليست .py"
    try:
        proc = subprocess.run(
            [sys.executable, str(p)],
            cwd=str(WORKSPACE_DIR),
            capture_output=True,
            text=True,
            timeout=min(max(timeout_sec, 3), 90),
        )
        out = (proc.stdout or "")[-4000:]
        err = (proc.stderr or "")[-4000:]
        report = json.dumps(
            {"returncode": proc.returncode, "stdout": out, "stderr": err},
            ensure_ascii=False,
            indent=2,
        )
        save_artifact(f"run_{p.stem}.json", report)
        log_event(f"تشغيل {rel_path} -> code={proc.returncode}")
        return report
    except subprocess.TimeoutExpired:
        return "انتهت مهلة تنفيذ السكربت."


def tool_github_upsert(repo_path: str, local_rel_path: str, commit_message: str) -> str:
    cfg = get_runtime_config()
    if not cfg["github_token"] or not cfg["github_repo"]:
        return "إعدادات GitHub غير مضبوطة."
    local_file = safe_workspace_path(local_rel_path)
    if not local_file.exists():
        return f"الملف غير موجود في workspace: {local_rel_path}"

    clean_repo_path = repo_path.lstrip("/")
    api_url = f"https://api.github.com/repos/{cfg['github_repo']}/contents/{clean_repo_path}"
    headers = {
        "Authorization": f"Bearer {cfg['github_token']}",
        "Accept": "application/vnd.github+json",
    }
    with httpx.Client(timeout=30.0) as client:
        sha = None
        g = client.get(api_url, headers=headers, params={"ref": cfg["github_branch"]})
        if g.status_code == 200:
            sha = g.json().get("sha")

        payload = {
            "message": commit_message,
            "content": base64.b64encode(local_file.read_bytes()).decode("ascii"),
            "branch": cfg["github_branch"],
        }
        if sha:
            payload["sha"] = sha

        p = client.put(api_url, headers=headers, json=payload)
        if p.status_code in (200, 201):
            log_event(f"GitHub: {clean_repo_path}")
            return f"تم رفع/تحديث {clean_repo_path} على GitHub."
        return f"فشل الرفع ({p.status_code}): {p.text[:400]}"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "عرض الملفات الموجودة داخل مجلد workspace.",
            "parameters": {"type": "object", "properties": {"subdir": {"type": "string"}}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "قراءة محتوى ملف داخل workspace.",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string"}, "max_chars": {"type": "integer"}},
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "إنشاء أو تحديث ملف داخل workspace.",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
                "required": ["path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_inbox",
            "description": "عرض الملفات أو الصور الجديدة الموجودة في مجلد inbox.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "import_asset",
            "description": "نقل ملف من inbox إلى workspace وتسجيله.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "dest_rel_path": {"type": "string"},
                    "description": {"type": "string"},
                },
                "required": ["filename", "dest_rel_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_python",
            "description": "تشغيل سكربت أو اختبار بايثون داخل workspace وإرجاع مخرجاته.",
            "parameters": {
                "type": "object",
                "properties": {"rel_path": {"type": "string"}, "timeout_sec": {"type": "integer"}},
                "required": ["rel_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "github_upsert",
            "description": "رفع أو تحديث ملف من workspace إلى مستودع GitHub.",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo_path": {"type": "string"},
                    "local_rel_path": {"type": "string"},
                    "commit_message": {"type": "string"},
                },
                "required": ["repo_path", "local_rel_path", "commit_message"],
            },
        },
    },
]

TOOL_MAP = {
    "list_files": tool_list_files,
    "read_file": tool_read_file,
    "write_file": tool_write_file,
    "list_inbox": tool_list_inbox,
    "import_asset": tool_import_asset,
    "run_python": tool_run_python,
    "github_upsert": tool_github_upsert,
}


# ==============================================================================
# 5. محرك المحادثة والأدوات والذاكرة المستمرة
# ==============================================================================
AGENT_LOCK = threading.Lock()
CONVERSATION_MESSAGES: list = []
RECENT_TURNS: list = []
STOP_EVENT = threading.Event()


def ensure_conversation_initialized() -> None:
    global CONVERSATION_MESSAGES
    if CONVERSATION_MESSAGES:
        return
    state = load_state()
    system_prompt = (
        "أنت مساعد هندسة وبرمجة مباشر وعملي يشبه Claude Code وCodex، ضمن Pottsfield Studio Lab (PSL).\n"
        "- تواصل مع المستخدم بطبيعية وحرية دون فرض قوائم مهام أو أوامر مقيدة.\n"
        "- نفّذ التعديلات والملفات والاختبارات مباشرة عبر الأدوات عند الحاجة، وتحقق من الكود بتشغيله.\n"
        "- كن واضحاً ومباشراً في ردودك، ولا تختلق نتائج أدوات لم تستدعِها."
    )
    memory_context = (
        f"ذاكرة المشروع المستمرة:\n{load_memory()}\n"
        f"الأصول المسجلة: {json.dumps(state.get('assets', {}), ensure_ascii=False)}"
    )
    CONVERSATION_MESSAGES = [
        {"role": "system", "content": system_prompt},
        {"role": "system", "content": memory_context},
    ]


def call_model(messages: list, tools: list | None = None, retries: int = 5) -> dict:
    cfg = get_runtime_config()
    if not cfg["api_key"]:
        raise RuntimeError("TOKENROUTER_API_KEY غير مضبوط.")

    url = f"{cfg['base_url']}/chat/completions"
    headers = {"Authorization": f"Bearer {cfg['api_key']}", "Content-Type": "application/json"}
    body = {"model": cfg["model"], "messages": messages}
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"

    for attempt in range(1, retries + 1):
        try:
            with httpx.Client(timeout=150.0) as client:
                resp = client.post(url, headers=headers, json=body)
                if resp.status_code in (429, 500, 502, 503, 504):
                    time.sleep(min(2 ** attempt, 20))
                    continue
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]
        except Exception as exc:
            if attempt == retries:
                raise RuntimeError(f"تعذر الاتصال بالنموذج بعد {retries} محاولات: {exc}")
            time.sleep(min(2 ** attempt, 20))


def update_background_memory(state: dict, recent_turns: list) -> None:
    prompt = [
        {
            "role": "system",
            "content": (
                "حدّث ذاكرة المشروع المستمرة باختصار ودقة بالعربية: "
                "ما تم بناؤه أو تعديله، الملفات والأصول المهمة، الاتجاه الحالي، وما يتوقع متابعته لاحقاً."
            ),
        },
        {
            "role": "user",
            "content": json.dumps(
                {
                    "previous_memory": load_memory(),
                    "assets": state.get("assets", {}),
                    "recent_turns": recent_turns[-8:],
                },
                ensure_ascii=False,
            ),
        },
    ]
    try:
        msg = call_model(prompt, tools=None, retries=2)
        txt = (msg.get("content") or "").strip()
        if txt:
            save_memory(txt)
    except Exception:
        pass


def process_user_prompt(user_text: str, on_event=None) -> str:
    """ينفّذ رسالة المستخدم مع الأدوات ويحفظ الحالة والذاكرة بعد كل خطوة."""
    global CONVERSATION_MESSAGES, RECENT_TURNS

    def emit(kind: str, text: str, meta: str = ""):
        if on_event:
            on_event(kind, text, meta)

    with AGENT_LOCK:
        ensure_conversation_initialized()
        state = load_state()
        state["turns"] += 1
        state["busy"] = True
        save_state(state)

        CONVERSATION_MESSAGES.append({"role": "user", "content": user_text})
        RECENT_TURNS.append({"user": user_text})

        final_reply = ""
        try:
            for _ in range(24):
                if STOP_EVENT.is_set():
                    STOP_EVENT.clear()
                    append_ui_message("system", "تم الإيقاف بناءً على طلبك.")
                    final_reply = "تم الإيقاف."
                    RECENT_TURNS.append({"assistant": final_reply})
                    break

                msg = call_model(CONVERSATION_MESSAGES, tools=TOOLS)
                assistant_entry = {"role": "assistant", "content": msg.get("content") or ""}
                if msg.get("tool_calls"):
                    assistant_entry["tool_calls"] = msg["tool_calls"]
                CONVERSATION_MESSAGES.append(assistant_entry)

                tool_calls = msg.get("tool_calls") or []
                if not tool_calls:
                    final_reply = msg.get("content") or ""
                    RECENT_TURNS.append({"assistant": final_reply})
                    break

                if msg.get("content"):
                    emit("assistant_note", msg["content"], "")

                for call in tool_calls:
                    fn_name = call["function"]["name"]
                    raw_args = call["function"].get("arguments") or "{}"
                    fn = TOOL_MAP.get(fn_name)
                    try:
                        args = json.loads(raw_args)
                        res = fn(**args) if fn else f"أداة غير معروفة: {fn_name}"
                    except Exception as exc:
                        res = f"خطأ في الأداة {fn_name}: {exc}"

                    short_res = str(res).replace("\n", " ")[:180]
                    emit("tool", short_res, fn_name)
                    CONVERSATION_MESSAGES.append({
                        "role": "tool",
                        "tool_call_id": call["id"],
                        "content": str(res),
                    })
                    save_state(load_state())

            if len(CONVERSATION_MESSAGES) > 28:
                update_background_memory(state, RECENT_TURNS)
                sys_msg = CONVERSATION_MESSAGES[0]
                CONVERSATION_MESSAGES = [
                    sys_msg,
                    {"role": "system", "content": f"ذاكرة المشروع المستمرة:\n{load_memory()}"},
                    *CONVERSATION_MESSAGES[-12:],
                ]
            elif state["turns"] % 3 == 0:
                update_background_memory(state, RECENT_TURNS)

            return final_reply
        finally:
            st = load_state()
            st["busy"] = False
            save_state(st)


def reset_conversation() -> None:
    global CONVERSATION_MESSAGES, RECENT_TURNS
    CONVERSATION_MESSAGES = []
    RECENT_TURNS = []
    clear_ui_messages()
    STOP_EVENT.clear()


# ==============================================================================
# 6. خادم الويب المحلي (واجهة محادثة رسمية + زر إرفاق + عمل مستمر)
# ==============================================================================
def load_ui_html() -> str:
    ui_path = ROOT_DIR / "psl_ui.html"
    if ui_path.exists():
        return ui_path.read_text(encoding="utf-8")
    return "<!DOCTYPE html><meta charset='utf-8'><title>PSL</title><h1>Pottsfield Studio Lab</h1>"


HTML_PAGE = load_ui_html()


def make_handler():
    class PslHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            return

        def _send_json(self, code: int, payload: dict):
            raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path in ("/", "/index.html"):
                raw = HTML_PAGE.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
            elif parsed.path == "/api/state":
                cfg = get_runtime_config()
                st = load_state()
                self._send_json(200, {
                    "model": cfg["model"],
                    "busy": st.get("busy", False),
                    "messages": load_ui_messages(),
                })
            else:
                self.send_response(404)
                self.end_headers()

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            length = int(self.headers.get("Content-Length", "0") or "0")
            body = self.rfile.read(length) if length > 0 else b""

            if parsed.path == "/api/upload":
                qs = urllib.parse.parse_qs(parsed.query)
                raw_name = (qs.get("filename") or ["asset.bin"])[0]
                safe_name = Path(urllib.parse.unquote(raw_name)).name or "asset.bin"
                dest = (INBOX_DIR / safe_name).resolve()
                if INBOX_DIR not in dest.parents:
                    self._send_json(400, {"ok": False, "error": "اسم ملف غير صالح"})
                    return
                dest.write_bytes(body)
                log_event(f"رفع مرفق عبر الواجهة إلى inbox: {safe_name} ({len(body)} بايت)")
                self._send_json(200, {"ok": True, "filename": safe_name, "size": len(body)})

            elif parsed.path == "/api/send":
                try:
                    data = json.loads(body.decode("utf-8") or "{}")
                except Exception:
                    data = {}
                msg_text = (data.get("message") or "").strip()
                attached = (data.get("attached_file") or "").strip()

                combined = msg_text
                if attached:
                    attach_note = f"[تم إرفاق الملف/الصورة: {attached} في مجلد inbox]"
                    combined = f"{msg_text}\n\n{attach_note}".strip() if msg_text else f"تم إرفاق الملف/الصورة {attached} في مجلد inbox، افحصه واستورده إذا لزم."

                if not combined:
                    self._send_json(400, {"ok": False, "error": "رسالة فارغة"})
                    return

                append_ui_message("user", combined)

                def worker():
                    def on_ev(kind, txt, meta):
                        if kind == "tool":
                            append_ui_message("tool", txt, meta)
                        elif kind == "assistant_note" and txt.strip():
                            append_ui_message("assistant", txt.strip())

                    try:
                        reply = process_user_prompt(combined, on_event=on_ev)
                        if reply.strip():
                            append_ui_message("assistant", reply.strip())
                    except Exception as exc:
                        append_ui_message("system", f"خطأ: {exc}")

                threading.Thread(target=worker, daemon=True).start()
                self._send_json(200, {"ok": True})

            elif parsed.path == "/api/stop":
                STOP_EVENT.set()
                self._send_json(200, {"ok": True})

            elif parsed.path == "/api/new":
                reset_conversation()
                self._send_json(200, {"ok": True})

            else:
                self.send_response(404)
                self.end_headers()

    return PslHandler


def start_web_ui(port: int = WEB_PORT) -> None:
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler())
    url = f"http://127.0.0.1:{port}"
    print(f"\nواجهة Pottsfield Studio Lab جاهزة على: {url}")
    print("افتح هذا الرابط في متصفح الهاتف لاستخدام الواجهة وزر الإرفاق (📎).")
    print("أو اكتب رسالتك مباشرة هنا في الطرفية (اكتب /web لإظهار الرابط أو /cli للوضع النصي فقط).\n")

    if not sys.stdin.isatty():
        # Headless / background / no terminal: serve in the foreground.
        print("(وضع بلا طرفية — الخادم يعمل في المقدمة. أوقفه بـ Ctrl+C)\n")
        try:
            server.serve_forever()
        finally:
            st = load_state()
            st["busy"] = False
            save_state(st)
        return

    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()

    while True:
        try:
            line = input("أنت > ").strip()
        except (EOFError, KeyboardInterrupt):
            st = load_state()
            st["busy"] = False
            save_state(st)
            print("\nتم الحفظ.")
            break

        if not line:
            continue
        if line == "/web":
            print(f"الرابط: {url}")
            continue

        append_ui_message("user", line)
        try:
            def on_ev(kind, txt, meta):
                if kind == "tool":
                    print(f"  [{meta}] {txt}")
                    append_ui_message("tool", txt, meta)

            reply = process_user_prompt(line, on_event=on_ev)
            print(f"\nالنموذج > {reply}\n")
            if reply.strip():
                append_ui_message("assistant", reply.strip())
        except Exception as exc:
            print(f"\n[خطأ] {exc}\n")
            append_ui_message("system", f"خطأ: {exc}")


if __name__ == "__main__":
    if not get_runtime_config()["api_key"]:
        first_run_setup()
    start_web_ui(WEB_PORT)
