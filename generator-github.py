from __future__ import annotations
SOURCE_GROUPS = [
    {
        "name": "大FQ运动",
        "primary": [
            "discover:sublink:https://end-gfw.com",
            "https://end-gfw.com/ss-key",
            "discover:sublink:https://github.com/hello-world-1989/cn-news",
        ],
        "referer": "https://end-gfw.com",
        "bare_link": "all",
    },
    {
        "name": "Pawdroid",
        "primary": "discover:sublink:https://github.com/Pawdroid/Free-servers",
    },
    {
        "name": "FreeV2-Base64",
        "primary": "https://xmxosfepggzm.503403.xyz",
    },
    {
        "name": "Bocchi2b-Base64",
        "primary": "https://links.bocchi2b.top/clash",
        "user_agent": "Chrome",
    },
    {
        "name": "Freesocks",
        "primary": [
            "https://freesocks.org/api/v1/sub/02b897e8e77f19176b0b9f2c75864b00",
            "https://freesocks.org/api/v1/sub/4cae35810e6f5c4d92e28e32104e0080",
        ],
    },
    {
        "name": "NekoWarp",
        "primary": "https://neko-warp.nloli.xyz/neko_warp.yaml",
    },
    {
        "name": "OpenRunner-RSS",
        "primary": "discover:article:https://free.datiya.com",
        "bare_link": "none",
    },
    {
        "name": "V2Rayshare-RSS",
        "primary": [
            "discover:article:https://v2rayshare.com",
            "discover:sublink:https://github.com/firefoxmmx2/v2rayshare_subcription",
        ],
        "bare_link": "none",
    },
    {
        "name": "Mibei77-RSS",
        "primary": "discover:article:https://www.mibei77.com",
        "bare_link": "none",
    },
    {
        "name": "Yoyapai-RSS",
        "primary": "discover:article:https://yoyapai.com",
        "bare_link": "none",
    },
    {
        "name": "免费节点1",
        "primary": "discover:sublink:https://github.com/free18/v2ray",
    },
    {
        "name": "免费节点2",
        "primary": "discover:sublink:https://github.com/ermaozi/get_subscribe",
    },
    {
        "name": "免费节点3",
        "primary": "discover:sublink:https://github.com/sunmiao4458/free-proxy-airport",
    },
    {
        "name": "免费节点4",
        "primary": "discover:sublink:https://github.com/mfuu/FreeProxies",
    },
    {
        "name": "免费节点5",
        "primary": "discover:sublink:https://github.com/vxiaov/free_proxies",
    },
    {
        "name": "免费节点6",
        "primary": "discover:sublink:https://github.com/anaer/Sub",
    },
    {
        "name": "免费节点7",
        "primary": "discover:sublink:https://github.com/snakem982/proxypool",
    },
    {
        "name": "免费节点8",
        "primary": "discover:sublink:https://github.com/mahdibland/V2RayAggregator",
    },
    {
        "name": "免费节点9",
        "primary": "discover:sublink:https://github.com/w1770946466/Auto_proxy",
        "bare_link": "all",
    },
    {
        "name": "免费节点10",
        "primary": "discover:sublink:https://github.com/PuddinCat/BestClash",
    },
    {
        "name": "免费节点11",
        "primary": "discover:sublink:https://github.com/kooker/FreeSubsCheck",
    },
    {
        "name": "ChromeGO-Toolkit",
        "primary": "discover:toolkit:crg:https://github.com/bannedbook/fanqiang",
        "prefer": "ChromeGo",
    },
    {
        "name": "ChromeGO-ShiteThings",
        "primary": "discover:sublink:https://github.com/ShiteThings/extractNodes",
    },
    {
        "name": "ChromeGO-Merge",
        "primary": [
            "discover:sublink:https://github.com/shangui999/chromego_merge",
            "discover:sublink:https://github.com/yaney01/chromego",
            "discover:sublink:https://github.com/Misaka-blog/chromego_merge",
        ],
    },
    {
        "name": "Pawdroid-SR-APK",
        "primary": "discover:toolkit:sr-apk:https://github.com/Pawdroid/shadowrocket_for_android",
        "prefer": "apk",
    },
    {
        "name": "Pawdroid-SS-APK",
        "primary": "discover:toolkit:ss-apk:https://shadowshare.v2cross.com",
        "prefer": "apk",
    },
    {
        "name": "1VPN-CRX",
        "primary": "discover:toolkit:1vpn-crx:https://chromewebstore.google.com/detail/free-vpn-proxy-1vpn/akcocjjpkmlniicdeemdceeajlmoabhg",
    },
    {
        "name": "Clashfree",
        "primary": "discover:sublink:https://github.com/free-nodes/clashfree",
    },
    {
        "name": "Epodonios",
        "primary": "discover:sublink:https://github.com/Epodonios/v2ray-configs",
    },
    {
        "name": "Free-clash-v2ray",
        "primary": "discover:sublink:https://github.com/free-clash-v2ray/free-clash-v2ray.github.io",
    },
    {
        "name": "V2rayclashfree-RSS",
        "primary": "discover:article:https://v2rayclashfree.com",
        "bare_link": "none",
    },
]


DEBUG_ONLY_SOURCES = []
PROXIES = None

import requests
import urllib3
import yaml


from contextlib import contextmanager

import base64
import contextvars
import gzip
import hashlib
import html
import importlib.util
import inspect
import json
import math
import os
import platform
import random
import re
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
import multiprocessing
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, quote, unquote, urljoin, urlparse, urlunparse


try:
    sys.stdout.reconfigure(line_buffering=True)
    sys.stderr.reconfigure(line_buffering=True)
except Exception:
    pass
_orig_print = print
_PRINT_LOCK = threading.Lock()
def print(*args, **kwargs):
    kwargs.setdefault("flush", True)
    with _PRINT_LOCK:
        return _orig_print(*args, **kwargs)

_REQUIRED_PACKAGES = {
    "requests": "requests",
    "urllib3": "urllib3",
    "yaml": "PyYAML",
}
_OPTIONAL_PACKAGES = {
    "maxminddb": "maxminddb",
    "feedparser": "feedparser",
    "py7zr": "py7zr",
    "rarfile": "rarfile",
    "Crypto": "pycryptodome",
}

def _pkg_missing(mod: str) -> bool:
    return importlib.util.find_spec(mod) is None

def _which_any(*names: str) -> str:
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    extra = (
        "/usr/bin",
        "/usr/local/bin",
        "/opt/homebrew/bin",
        "/data/data/com.termux/files/usr/bin",
        "/system/bin",
        "/system/xbin",
    )
    for folder in extra:
        for name in names:
            path = Path(folder) / name
            if path.exists() and os.access(path, os.X_OK):
                return str(path)
    return ""


def _have_7z_tool() -> str:
    return _which_any("7z", "7za", "7zz", "7zr", "p7zip")


def _have_rar_tool() -> str:
    return _have_7z_tool() or _which_any("unrar", "unar", "rar", "bsdtar")


_missing_required = [pip for mod, pip in _REQUIRED_PACKAGES.items() if _pkg_missing(mod)]
_missing_optional = [pip for mod, pip in _OPTIONAL_PACKAGES.items() if _pkg_missing(mod)]
if _have_7z_tool():
    _missing_optional = [name for name in _missing_optional if name != "py7zr"]
if _have_rar_tool():
    _missing_optional = [name for name in _missing_optional if name != "rarfile"]
if _missing_required or _missing_optional:
    if _missing_required:
        print("[WARN] required packages missing | names=" + ", ".join(_missing_required))
    if _missing_optional:
        print("[WARN] optional packages missing | names=" + ", ".join(_missing_optional))
    print(
        "[WARN] install with: pip install "
        + " ".join(_missing_required + _missing_optional)
    )
if _missing_required:
    raise SystemExit(1)

# 关闭 SSL 警告（配合 verify=False）
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

OUTPUT_PATH = Path("output/clash.yaml")
RAW_PATH = Path("output/raw.yaml")
HISTORY_DIR = Path("history")
TEST_URL = "http://www.gstatic.com/generate_204"
SOURCE_TIMEOUT = 20
_LAST_CHECKSUM_LINKS: list[str] = []
_HASH_BY_NAME: dict[str, list] = {}
CFG_FETCH_TIMEOUT = 6
CFG_FETCH_WORKERS = 50
CFG_FETCH_RETRIES = 1
_DROP_NAMES: list[str] = []
_TEST_TOTAL = 0
_TEST_DONE = 0
_LAT_TABLE: dict[str, int] = {}
_TEST_LOCK = threading.Lock()
_BENCH_LIMIT = 6
_BENCH_SPLIT_AT = 32
_BENCH_SLOTS = threading.Semaphore(_BENCH_LIMIT)
_FIRST_HUNDRED = threading.Event()
_BENCH_INUSE = 0
_BENCH_INUSE_LOCK = threading.Lock()
_BENCH_FINISHED: set[int] = set()
_BRANCH_NEXT = 1
_RUN_STAMPS: list[str] = []
_RUN_USAGE: list[str] = []
_RUN_PROC: list[str] = []
_RUN_QUEUE: list[str] = []
_SCORED_LINES: list[str] = []
_DEBUG_NOTES: list[str] = []
_SOURCE_SPANS: list[str] = []
_DEBUG_FILES: list[str] = []
_STAMP_LOCK = threading.Lock()
_CPU_LAST: tuple[int, int] | None = None
_SELF_CPU_LAST: tuple[int, int, float] | None = None


_PREFETCH_QUIET = threading.local()
_LOG_CAPTURE = threading.local()
_CAPTURE_BUF: contextvars.ContextVar[list[str] | None] = contextvars.ContextVar("capture_buf", default=None)
_MAIN_TID = threading.get_ident()
_TOOLKIT_JOBS: dict[str, dict[str, Any]] = {}
_TOOLKIT_JOB_LOCK = threading.Lock()
_SOURCE_JOBS: dict[str, dict[str, Any]] = {}
_SOURCE_JOB_LOCK = threading.Lock()
_BODY_CACHE: dict[str, str] = {}
_BODY_CACHE_LOCK = threading.Lock()
_FILE_CACHE: dict[str, Path] = {}
_FILE_CACHE_TIME: dict[str, float] = {}
_FILE_CACHE_LOCK = threading.Lock()
_DL_INFLIGHT: dict[str, threading.Event] = {}
_DL_FRONT_DEADLINE: dict[str, float] = {}
_DL_RETRY_COUNT: dict[str, int] = {}
_DL_FRONT_RETRY0: dict[str, int] = {}
_DL_INFLIGHT_LOCK = threading.Lock()


def _arm_download_front(url: str = "") -> float:
    now = time.time()
    with _DL_INFLIGHT_LOCK:
        urls = [url] if url else list(_DL_INFLIGHT.keys())
        last = now + 120
        for item in urls:
            if not item:
                continue
            prev = _DL_FRONT_DEADLINE.get(item)
            if prev is None:
                _DL_FRONT_DEADLINE[item] = now + 120
                _DL_FRONT_RETRY0.setdefault(item, _DL_RETRY_COUNT.get(item, 0))
            last = _DL_FRONT_DEADLINE.get(item, now + 120)
        return last


def _download_front_hit(url: str) -> bool:
    with _DL_INFLIGHT_LOCK:
        limit = _DL_FRONT_DEADLINE.get(url)
    return limit is not None and time.time() >= limit
_FETCH_SLOTS = threading.Semaphore(50)
_FETCH_INFLIGHT: dict[str, threading.Event] = {}
_FETCH_INFLIGHT_LOCK = threading.Lock()
_FETCH_DONE: dict[str, tuple[str | None, str]] = {}
_HOST_FETCH_SLOTS: dict[str, threading.Semaphore] = {}
_HOST_FETCH_LOCK = threading.Lock()
_HOST_FETCH_LIMIT = 24
_HOST_FAIL_N: dict[str, int] = {}
_HOST_SLOW: dict[str, threading.Lock] = {}
_SCAN_BUSY = 0
_SCAN_BUSY_LOCK = threading.Lock()
_SCAN_ELAPSED: list[float] = []
_SCORED_PATH: Path | None = None
_PREFETCH_PULL_POOL: ThreadPoolExecutor | None = None
_GEO_READY_LOG = ""
_ENGINE_READY_LOG = ""
_FOLLOWUP_LOGS: dict[str, list[str]] = {}
_FOLLOWUP_RESULT: dict[str, Any] = {}
_PREFETCH_DIR = Path(tempfile.gettempdir()) / "free-node-autotest-prefetch"


def _prefetch_quiet() -> bool:
    return bool(getattr(_PREFETCH_QUIET, "on", False))


_BUSY: dict[int, tuple[float, str]] = {}
_BUSY_LOCK = threading.Lock()
_BUSY_NOTE_AT = 0.0


@contextmanager
def _busy(detail: str):
    token = time.time()
    tid = threading.get_ident()
    with _BUSY_LOCK:
        _BUSY[tid] = (token, detail)
    try:
        yield
    finally:
        with _BUSY_LOCK:
            current = _BUSY.get(tid)
            if current and current[0] == token:
                _BUSY.pop(tid, None)


def _note_busy_snapshot() -> None:
    global _BUSY_NOTE_AT
    now = time.time()
    with _BUSY_LOCK:
        rows = [(started, detail) for started, detail in _BUSY.values()]
    stuck = [(started, detail) for started, detail in rows if now - started >= 8]
    if not stuck or now - _BUSY_NOTE_AT < 8:
        return
    _BUSY_NOTE_AT = now
    lines = []
    for started, detail in stuck:
        others = [
            f"{now - other:.0f}s {item}"
            for other, item in rows
            if item != detail
        ]
        tail = " | running=" + " ; ".join(others) if others else " | running=none"
        lines.append(f"[NOTE-busy] elapsed={now - started:.0f}s | {detail}{tail}")
    with _STAMP_LOCK:
        _DEBUG_NOTES.extend(lines)
        if len(_DEBUG_NOTES) > 200:
            del _DEBUG_NOTES[:-200]


def _busy_watch() -> None:
    while True:
        time.sleep(4)
        try:
            _note_busy_snapshot()
        except Exception:
            continue


def _link_missing(exc: BaseException | str) -> bool:
    text = str(exc)
    return "404" in text or "Not Found" in text


def _note_debug(
    exc: BaseException | str,
    *,
    where: str = "run",
    url: str = "",
    source: str = "",
) -> None:
    raw = str(exc)
    brief = format_reason(exc) if not isinstance(exc, str) else str(exc)
    where = str(where or "run").strip() or "run"
    head = f"[NOTE-{where}]"
    bits = []
    if source:
        bits.append(f"source={source}")
    if url:
        bits.append(f"url={url}")
    if brief:
        bits.append(f"brief={brief}")
    lines = [head + ((" " + " | ".join(bits)) if bits else "")]
    body = raw.strip()
    if body and body != brief:
        for part in body.splitlines():
            piece = part.rstrip()
            if piece:
                lines.append(f"{head} {piece}")
    with _STAMP_LOCK:
        _DEBUG_NOTES.extend(lines)
        if len(_DEBUG_NOTES) > 200:
            del _DEBUG_NOTES[:-200]


def _yaml_escape_count(text: str) -> int:
    return len(re.findall(r"\\U[0-9a-fA-F]{8}|\\u[0-9a-fA-F]{4}", text or ""))


def _record_yaml_debug(kind: str, path: Path, text: str, proxies: int) -> None:
    try:
        size = format_size(len(text.encode("utf-8")))
    except Exception:
        size = str(len(text))
    line = (
        f"[WRITE] kind={kind} | path={path} | size={size} "
        f"| proxies={proxies} | esc={_yaml_escape_count(text)}"
    )
    with _STAMP_LOCK:
        _DEBUG_FILES.append(line)


def _child_count() -> int:
    pid = os.getpid()
    n = 0
    try:
        for entry in Path("/proc").iterdir():
            if not entry.name.isdigit():
                continue
            try:
                status = (entry / "status").read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue
            for line in status.splitlines():
                if line.startswith("PPid:"):
                    if line.split(":", 1)[1].strip() == str(pid):
                        n += 1
                    break
    except Exception:
        pass
    return n


def _sample_cpu_ram() -> str:
    global _CPU_LAST, _SELF_CPU_LAST
    cpu = 0.0
    ram = 0.0
    self_cpu = 0.0
    rss = "0b"
    threads = 0
    try:
        parts = Path("/proc/stat").read_text(encoding="utf-8").splitlines()[0].split()
        nums = [int(item) for item in parts[1:8]]
        idle = nums[3] + nums[4]
        total = sum(nums)
        prev = _CPU_LAST
        _CPU_LAST = (idle, total)
        if prev:
            delta_idle = idle - prev[0]
            delta_total = total - prev[1]
            if delta_total > 0:
                cpu = max(0.0, (1.0 - delta_idle / delta_total) * 100.0)
    except Exception:
        pass
    try:
        info: dict[str, int] = {}
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if ":" not in line:
                continue
            key, raw = line.split(":", 1)
            info[key] = int(raw.split()[0])
        total = info.get("MemTotal") or 0
        avail = info.get("MemAvailable") or info.get("MemFree") or 0
        if total:
            ram = max(0.0, (1.0 - avail / total) * 100.0)
    except Exception:
        pass
    try:
        status = Path("/proc/self/status").read_text(encoding="utf-8")
        for line in status.splitlines():
            if line.startswith("VmRSS:"):
                kb = int(line.split()[1])
                rss = format_size(kb * 1024)
            elif line.startswith("Threads:"):
                threads = int(line.split()[1])
    except Exception:
        pass
    try:
        fields = Path("/proc/self/stat").read_text(encoding="utf-8").split()
        ticks = int(fields[13]) + int(fields[14])
        now = time.time()
        prev = _SELF_CPU_LAST
        _SELF_CPU_LAST = (ticks, os.cpu_count() or 1, now)
        if prev:
            dt = now - prev[2]
            hz = os.sysconf("SC_CLK_TCK") if hasattr(os, "sysconf") else 100
            if dt > 0:
                self_cpu = max(0.0, (ticks - prev[0]) / hz / dt * 100.0)
    except Exception:
        pass
    with _DL_INFLIGHT_LOCK:
        flying = len(_DL_INFLIGHT)
    rest = max(0, int(_TEST_TOTAL) - int(_TEST_DONE))
    try:
        target = OUTPUT_PATH.parent if "OUTPUT_PATH" in globals() else Path(".")
        disk = shutil.disk_usage(str(target))
        free = format_size(disk.free)
    except Exception:
        free = "-"
    host = f"cpu={cpu:.0f}% | ram={ram:.0f}%"
    proc = (
        f"self={self_cpu:.0f}% | rss={rss} | thr={threads} "
        f"| child={_child_count()} | dl={flying}"
    )
    queue = f"rest={rest} | branch={_BRANCH_NEXT} | free={free}"
    return host, proc, queue


class _StampStream:
    def __init__(self, inner: Any) -> None:
        self.inner = inner
        self._buf = ""

    def write(self, data: str) -> int:
        text = str(data or "")
        cap = getattr(_LOG_CAPTURE, "buf", None)
        if cap is None:
            cap = _CAPTURE_BUF.get()
        if cap is not None:
            cap.append(text)
            return len(text)
        if _prefetch_quiet() and threading.get_ident() != _MAIN_TID:
            return len(text)
        written = self.inner.write(text)
        self._buf += text
        fresh = 0
        while "\n" in self._buf:
            self._buf = self._buf.split("\n", 1)[1]
            fresh += 1
        if fresh:
            host, proc, queue = _sample_cpu_ram()
            now = datetime.now(timezone.utc).isoformat()
            with _STAMP_LOCK:
                _RUN_STAMPS.extend([now] * fresh)
                _RUN_USAGE.extend([host] * fresh)
                _RUN_PROC.extend([proc] * fresh)
                _RUN_QUEUE.extend([queue] * fresh)
        return written

    def flush(self) -> None:
        self.inner.flush()

    def __getattr__(self, name: str) -> Any:
        return getattr(self.inner, name)


sys.stdout = _StampStream(sys.stdout)
sys.stderr = _StampStream(sys.stderr)


def _bench_log(msg: str) -> None:
    line = (str(msg) + "\n").encode()
    try:
        os.write(1, line)
    except Exception:
        sys.stdout.write(str(msg) + "\n")
        sys.stdout.flush()
    now = datetime.now(timezone.utc).isoformat()
    with _STAMP_LOCK:
        _RUN_STAMPS.append(now)
        _RUN_USAGE.append("")
        _RUN_PROC.append("")
        _RUN_QUEUE.append("")
# Temporary diagnostic prints must use prefix [DEBUG], not [INFO]/[OK]/[WARN].


def _alloc_branch() -> str:
    global _BRANCH_NEXT
    with _TEST_LOCK:
        n = _BRANCH_NEXT
        _BRANCH_NEXT += 1
        return str(n)
LATENCY_TIMEOUT_MS = 5000
CONTROLLER_READY_SEC = 8.0
CONTROLLER_READY_STEP = 0.15
MAX_RETRIES = 1
MAX_WORKERS = int(os.getenv("FREE_NODE_AUTOTEST_MAX_WORKERS", "100"))
MAX_CANDIDATES = int(os.getenv("FREE_NODE_AUTOTEST_MAX_CANDIDATES", "0"))
MAX_LIVE_PER_SOURCE = int(os.getenv("FREE_NODE_AUTOTEST_MAX_LIVE_PER_SOURCE", "50"))
MAX_LIVE_TOTAL = int(os.getenv("FREE_NODE_AUTOTEST_MAX_LIVE_TOTAL", "400"))
_FILE_SCAN_WORKERS = 50

_kept_sources: list[dict[str, Any]] = []
_debug_only = [
    str(item).strip()
    for item in (DEBUG_ONLY_SOURCES if isinstance(DEBUG_ONLY_SOURCES, (list, tuple)) else [DEBUG_ONLY_SOURCES])
    if str(item).strip()
]
for _src in SOURCE_GROUPS:
    _name = str(_src.get("name") or "").strip()
    if not _name:
        print("[WARN] skip source without name")
        continue
    if _debug_only and _name not in _debug_only:
        continue
    _kept_sources.append(_src)
SOURCE_GROUPS = _kept_sources
if _debug_only:
    print(f"[DEBUG] only sources={','.join(_debug_only)} | kept={len(SOURCE_GROUPS)}")


_RUN_IDS: tuple[str, str, str] | None = None


def run_history_ids() -> tuple[str, str, str]:
    global _RUN_IDS
    if _RUN_IDS:
        return _RUN_IDS
    env_inv = os.getenv("INV", "").strip()
    env_hm = os.getenv("RUN_HM", "").strip()
    env_date = os.getenv("RUN_DATE", "").strip()
    if env_inv and env_hm and env_date:
        _RUN_IDS = (env_inv, env_hm, env_date)
        return _RUN_IDS
    now = datetime.now(timezone.utc)
    date = now.strftime("%Y%m%d")
    hm = now.strftime("%H%M")
    inv = str(999999999999 - int(date + hm))
    _RUN_IDS = (inv, hm, date)
    return _RUN_IDS


def history_named(kind: str, ext: str = "yaml") -> Path:
    inv, hm, date = run_history_ids()
    os.makedirs(str(HISTORY_DIR), exist_ok=True)
    return HISTORY_DIR / f"{inv}-{kind}-{hm}-{date}.{ext}"


def source_label(source: dict[str, Any]) -> str:
    return str(source.get("name") or "").strip()


def source_tag(source: dict[str, Any]) -> str:
    name = source_label(source)
    return f"[{name}] " if name else ""


def source_bracket(source: dict[str, Any]) -> str:
    name = source_label(source)
    return f"[{name}]" if name else ""


def _dedupe_proxies(
    items: list[dict[str, Any]],
    seen: set[str],
    prefix: str = "",
) -> tuple[list[str], list[dict[str, Any]]]:
    marks: list[str] = []
    kept: list[dict[str, Any]] = []
    for proxy in items:
        if not isinstance(proxy, dict):
            continue
        item = dict(proxy)
        if prefix:
            item["name"] = prefix + str(item.get("name") or "").strip()
        mark = proxy_fingerprint(item)
        if mark in marks:
            continue
        marks.append(mark)
        if mark in seen:
            continue
        seen.add(mark)
        kept.append(item)
    return marks, kept

SUPPORTED_PROXY_TYPES = {
    "ss",
    "ssr",
    "vmess",
    "vless",
    "trojan",
    "hysteria",
    "hysteria2",
    "hy2",
    "tuic",
    "socks5",
    "http",
    "wireguard",
}

REQUIRED_GROUPS = (
    "PROXY",
    "CN-SITE",
    "URL-TEST",
    "MANUAL-SELECT",
    "HK-POOL",
    "JP-POOL",
    "US-POOL",
    "FAST-POOL",
)


@dataclass
class ProxyMetric:
    proxy: dict[str, Any]
    latency: int
    region: str
    geo_region: str
    health_score: float
    score_parts: dict[str, float] | None = None
    geo_iso: str = ""
    geo_via: str = ""
    geo_hits: str = ""


UA_PRESETS = {
    "ClashMeta": "ClashMeta/1.19.30",
    "v2rayNG": "v2rayNG/10.10.5",
    "Chrome": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
}



def format_size(num: int | float) -> str:
    n = float(num)
    if n < 1024:
        return f"{int(n)}b"
    if n < 1024 * 1024:
        val = n / 1024
        return f"{val:.1f}kb".replace(".0kb", "kb")
    val = n / (1024 * 1024)
    return f"{val:.1f}mb".replace(".0mb", "mb")


def resolve_ua(name: str = "") -> str:
    key = (name or "ClashMeta").strip()
    return UA_PRESETS.get(key, key)


def _path_search_bases() -> list[Path]:
    bases: list[Path] = []
    try:
        bases.append(Path(__file__).resolve().parent)
    except Exception:
        pass
    try:
        bases.append(Path(os.getcwd()))
    except OSError:
        pass
    try:
        bases.append(Path.home())
    except Exception:
        pass
    return bases


def _writable_dir(name: str) -> Path:
    bases = _path_search_bases()
    last_exc: Exception | None = None
    for base in bases:
        target = base / name
        try:
            os.makedirs(str(target), exist_ok=True)
            probe = target / ".write_probe"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink(missing_ok=True)
            return target
        except OSError as exc:
            last_exc = exc
    raise RuntimeError(f"cannot create {name} directory: {last_exc}")


def _bind_dirs() -> None:
    global OUTPUT_PATH, RAW_PATH, HISTORY_DIR
    output_dir = _writable_dir("output")
    OUTPUT_PATH = output_dir / "clash.yaml"
    RAW_PATH = output_dir / "raw.yaml"
    HISTORY_DIR = _writable_dir("history")


def _safe_http_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc or "." not in parsed.netloc:
        return url
    path = quote(parsed.path or "", safe="/-._~@")
    query = quote(parsed.query or "", safe="=&%+-._~")
    return urlunparse((parsed.scheme, parsed.netloc, path, parsed.params, query, parsed.fragment))


def _host_key(url: str) -> str:
    return (urlparse(str(url or "")).netloc or "").lower() or "-"


class _SlotBypass:
    def __enter__(self) -> None:
        return None

    def __exit__(self, *_args: Any) -> bool:
        return False


def _host_fetch_slot(url: str) -> Any:
    if threading.current_thread().name == "prefetch-mihomo":
        return _SlotBypass()
    host = _host_key(url)
    with _HOST_FETCH_LOCK:
        slot = _HOST_FETCH_SLOTS.get(host)
        if slot is None:
            slot = threading.Semaphore(_HOST_FETCH_LIMIT)
            _HOST_FETCH_SLOTS[host] = slot
        return slot


def _host_slow_lock(url: str) -> threading.Lock | None:
    host = _host_key(url)
    if host.endswith("githubusercontent.com") or host.endswith("github.com"):
        return None
    with _HOST_FETCH_LOCK:
        if _HOST_FAIL_N.get(host, 0) < 4:
            return None
        lock = _HOST_SLOW.get(host)
        if lock is None:
            lock = threading.Lock()
            _HOST_SLOW[host] = lock
        return lock


def _mark_host_fail(url: str) -> None:
    host = _host_key(url)
    with _HOST_FETCH_LOCK:
        _HOST_FAIL_N[host] = _HOST_FAIL_N.get(host, 0) + 1


def fetch_text(
    url: str,
    retries: int = MAX_RETRIES,
    user_agent: str = "",
    referer: str = "",
    accept: str = "",
    timeout: int | None = None,
    count_fail: bool = True,
) -> str:
    headers = {
        "User-Agent": resolve_ua(user_agent),
        "Accept": accept or "text/plain, text/yaml, application/yaml, */*",
    }
    if referer:
        headers["Referer"] = referer
    url = _safe_http_url(url)
    with _BODY_CACHE_LOCK:
        cached = _BODY_CACHE.get(url)
    if cached is not None:
        return cached
    with _FETCH_INFLIGHT_LOCK:
        inflight = _FETCH_INFLIGHT.get(url)
        owner = inflight is None
        if owner:
            inflight = threading.Event()
            _FETCH_INFLIGHT[url] = inflight
    if not owner:
        inflight.wait(timeout=SOURCE_TIMEOUT + 5)
        with _BODY_CACHE_LOCK:
            cached = _BODY_CACHE.get(url)
        if cached is not None:
            return cached
        with _FETCH_INFLIGHT_LOCK:
            done = _FETCH_DONE.get(url)
        if done and done[0]:
            return done[0]
    session = requests.Session()
    session.trust_env = False
    session.verify = False
    wait = SOURCE_TIMEOUT if timeout is None else timeout
    attempts = max(1, int(retries if retries is not None else MAX_RETRIES) + 1)
    last: Exception | None = None
    slow = _host_slow_lock(url)
    if slow is not None:
        slow.acquire()
    try:
        for _attempt in range(attempts):
            try:
                with _host_fetch_slot(url):
                    with _FETCH_SLOTS:
                        with _busy(f"fetch | url={url}"):
                            response = session.get(
                                url,
                                headers=headers,
                                timeout=wait,
                                proxies=PROXIES,
                            )
                        response.raise_for_status()
                        text = response.content.decode("utf-8", errors="replace")
                        with _BODY_CACHE_LOCK:
                            _BODY_CACHE[url] = text
                        with _FETCH_INFLIGHT_LOCK:
                            _FETCH_DONE[url] = (text, "")
                        return text
            except Exception as exc:
                last = exc
                if count_fail:
                    _mark_host_fail(url)
        with _FETCH_INFLIGHT_LOCK:
            _FETCH_DONE[url] = (None, str(last or "fetch failed"))
        if last is not None:
            raise last
        raise RuntimeError("fetch failed")
    finally:
        if slow is not None:
            slow.release()
        if owner:
            inflight.set()
            with _FETCH_INFLIGHT_LOCK:
                _FETCH_INFLIGHT.pop(url, None)


def format_reason(exc: object | None = None, fallback: str = "") -> str:
    text = str(exc if exc is not None else fallback or "failed")
    code = re.search(r"\b([45]\d\d)\b", text)
    if code:
        return f"http {code.group(1)}"
    low = text.lower()
    if "timed out" in low or "timeout" in low:
        return "read timed out"
    if "name or service not known" in low or "getaddrinfo" in low:
        return "dns failed"
    if "connection refused" in low:
        return "connection refused"
    if "ssl" in low or "certificate" in low:
        return "tls failed"
    if fallback:
        return fallback
    compact = re.sub(r"failed to fetch \S+:\s*", "", text)
    compact = re.sub(r"\s+", " ", compact).strip()
    return (compact[:80] or "failed")


def maybe_base64_decode(text: str) -> str:
    compact = "".join(text.split())
    if not compact or len(compact) % 4 != 0:
        return text
    if not re.fullmatch(r"[A-Za-z0-9+/=]+", compact):
        return text
    try:
        decoded = base64.b64decode(compact, validate=True).decode("utf-8")
    except Exception:
        return text
    return decoded if "proxies:" in decoded or "://" in decoded else text


_YAML_WARN_SEEN: set[str] = set()
_YAML_WARN_SILENT = True


def _yaml_warn(brief: str) -> None:
    return


def _yaml_error_brief(exc: Exception) -> str:
    text = str(exc)
    name = ""
    match = re.search(r"name:\s*(.+)", text)
    if match:
        name = match.group(1).split(",")[0].strip().strip("'\"")
        name = re.sub(r"\s+", " ", name)[:80]
    snippet = ""
    mark = getattr(exc, "problem_mark", None)
    if mark is not None:
        try:
            snippet = " ".join(str(mark.get_snippet() or "").split())[:80]
        except Exception:
            snippet = ""
        if not snippet:
            snippet = f"line {mark.line + 1} col {mark.column + 1}"
    if not snippet:
        line_match = re.search(r"column \d+:\s*\n\s*(.+)", text)
        if line_match:
            snippet = line_match.group(1).strip()[:80]
    reason = "YAML syntax"
    if "expected ',' or '}'" in text:
        reason = "broken quotes in flow mapping"
    elif "while scanning" in text:
        reason = "YAML scan error"
    bits = [reason]
    if name:
        bits.append(f"name={name}")
    if snippet:
        bits.append(f"at={snippet}")
    return " ".join(bits)


def load_yaml_document(text: str) -> Any:
    try:
        return yaml.safe_load(maybe_base64_decode(text))
    except yaml.YAMLError as exc:
        _yaml_warn(_yaml_error_brief(exc))
        return None


def extract_proxy_block(text: str) -> list[Any]:
    lines = maybe_base64_decode(text).splitlines()
    start: int | None = None
    for index, line in enumerate(lines):
        if re.match(r"^proxies\s*:\s*$", line):
            start = index
            break
    if start is None:
        # 有些源直接是纯列表，没有 proxies: 头部，整文件当 block 处理
        block = lines
    else:
        block = []
        for line in lines[start + 1 :]:
            if line and not line.startswith((" ", "\t", "-")) and re.match(r"^[A-Za-z0-9_-]+\s*:", line):
                break
            block.append(line)

    # 1. 先尝试完整解析
    yaml_fail = ""
    try:
        parsed = yaml.safe_load("proxies:\n" + "\n".join(block))
        if isinstance(parsed, dict) and isinstance(parsed.get("proxies"), list):
            return parsed["proxies"]
    except yaml.YAMLError as exc:
        yaml_fail = _yaml_error_brief(exc)

    proxies: list[Any] = []
    skipped = 0
    for line in block:
        stripped = line.strip()
        if not stripped or not stripped.startswith("-"):
            continue
        try:
            item = yaml.safe_load(stripped)
            if isinstance(item, list) and item and isinstance(item[0], dict):
                proxies.append(item[0])
            elif isinstance(item, dict):
                proxies.append(item)
        except yaml.YAMLError:
            skipped += 1
            continue
    if yaml_fail:
        extra = f" skipped={skipped}" if skipped else ""
        _yaml_warn(f"{yaml_fail}{extra}")
    elif skipped:
        _yaml_warn(f"skipped {skipped} invalid proxy line(s)")
    return proxies


_SHARE_URI_RE = re.compile(
    r"(?:ss|ssr|vmess|vless|trojan|hysteria2?|hy2|tuic|socks5h?|socks|wireguard)://",
    re.IGNORECASE,
)


def extract_share_uris(text: str) -> list[str]:
    stripped = re.sub(r"<[^>]+>", " ", text)
    starts = list(_SHARE_URI_RE.finditer(stripped))
    if not starts:
        return []
    uris: list[str] = []
    for index, match in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(stripped)
        piece = stripped[match.start():end].split("```")[0]
        scheme = match.group(0).split("://", 1)[0].lower()
        if scheme == "vmess":
            body = re.match(r"vmess://[A-Za-z0-9+/=\s]+", piece, re.I)
            if not body:
                continue
            chunk = re.sub(r"\s+", "", body.group(0))
            frag = re.match(r"#[^\s`#]+", piece[body.end():])
            if frag:
                chunk += frag.group(0)
        else:
            chunk = re.split(r"\s+", piece, maxsplit=1)[0]
        chunk = re.split(r"[<>\"']", chunk)[0]
        if "://" in chunk:
            uris.append(chunk)
    return uris


_SINGBOX_SKIP_TYPES = {
    "direct", "block", "dns", "selector", "urltest", "loadbalance",
    "pass", "reject", "compatible",
}


def _singbox_tls(proxy: dict[str, Any], tls: Any) -> None:
    if not isinstance(tls, dict) or not tls:
        return
    if tls.get("enabled") is False:
        return
    proxy["tls"] = True
    sni = tls.get("server_name") or tls.get("sni")
    if sni:
        proxy["sni"] = sni
    if tls.get("insecure") is True:
        proxy["skip-cert-verify"] = True
    alpn = tls.get("alpn")
    if alpn:
        proxy["alpn"] = alpn
    utls = tls.get("utls") if isinstance(tls.get("utls"), dict) else {}
    fp = utls.get("fingerprint") or tls.get("fingerprint")
    if fp:
        proxy["client-fingerprint"] = fp
    reality = tls.get("reality") if isinstance(tls.get("reality"), dict) else {}
    if reality.get("enabled"):
        proxy["reality-opts"] = {
            "public-key": reality.get("public_key") or "",
            "short-id": reality.get("short_id") or "",
        }


def _singbox_transport(proxy: dict[str, Any], transport: Any) -> None:
    if not isinstance(transport, dict):
        return
    net = str(transport.get("type") or "").lower()
    if not net:
        return
    if net == "ws":
        proxy["network"] = "ws"
        headers = transport.get("headers") if isinstance(transport.get("headers"), dict) else {}
        proxy["ws-opts"] = {
            "path": transport.get("path") or "/",
            "headers": {"Host": headers.get("Host") or headers.get("host") or ""},
        }
    elif net == "grpc":
        proxy["network"] = "grpc"
        proxy["grpc-opts"] = {
            "grpc-service-name": transport.get("service_name") or transport.get("servicename") or "",
        }
    elif net in {"http", "h2", "httpupgrade"}:
        proxy["network"] = "http"
        proxy["http-opts"] = {"path": transport.get("path") or "/"}


def convert_singbox_outbound(item: dict[str, Any]) -> dict[str, Any] | None:
    raw_type = str(item.get("type") or "").lower().strip()
    if raw_type in _SINGBOX_SKIP_TYPES or not raw_type:
        return None
    mapped = {
        "shadowsocks": "ss",
        "shadowsocks2022": "ss",
        "hy2": "hysteria2",
        "socks": "socks5",
    }.get(raw_type, raw_type)
    if mapped not in SUPPORTED_PROXY_TYPES:
        return None
    server = item.get("server") or item.get("address")
    port = item.get("server_port") or item.get("port")
    if not server or not port:
        return None
    proxy: dict[str, Any] = {
        "name": str(item.get("tag") or item.get("name") or "singbox"),
        "type": mapped,
        "server": str(server),
        "port": int(port),
    }
    if mapped == "ss":
        method = item.get("method") or item.get("cipher")
        password = item.get("password")
        if method:
            proxy["cipher"] = method
        if password:
            proxy["password"] = password
    elif mapped in {"vmess", "vless"}:
        uuid = item.get("uuid") or item.get("id")
        if uuid:
            proxy["uuid"] = uuid
        if mapped == "vmess":
            proxy["alterId"] = int(item.get("alter_id") or item.get("alterId") or 0)
            proxy["cipher"] = item.get("security") or "auto"
        if mapped == "vless":
            proxy["encryption"] = item.get("encryption") or "none"
            flow = item.get("flow")
            if flow:
                proxy["flow"] = flow
    elif mapped in {"trojan", "hysteria", "hysteria2", "tuic"}:
        password = item.get("password") or item.get("uuid") or item.get("auth_str") or item.get("auth")
        if password:
            if mapped == "hysteria":
                proxy["auth-str"] = password
            else:
                proxy["password"] = password
        if mapped == "hysteria":
            if item.get("up_mbps") or item.get("up"):
                proxy["up"] = item.get("up_mbps") or item.get("up")
            if item.get("down_mbps") or item.get("down"):
                proxy["down"] = item.get("down_mbps") or item.get("down")
        if mapped == "hysteria2" and item.get("obfs"):
            obfs = item["obfs"]
            if isinstance(obfs, dict):
                proxy["obfs"] = obfs.get("type") or "salamander"
                if obfs.get("password"):
                    proxy["obfs-password"] = obfs.get("password")
        if mapped == "tuic":
            if item.get("uuid"):
                proxy["uuid"] = item.get("uuid")
            if item.get("congestion_control"):
                proxy["congestion-controller"] = item.get("congestion_control")
    elif mapped == "wireguard":
        proxy["private-key"] = item.get("private_key") or item.get("private-key") or ""
        peers = item.get("peers") if isinstance(item.get("peers"), list) else []
        peer = peers[0] if peers and isinstance(peers[0], dict) else item
        proxy["public-key"] = peer.get("public_key") or peer.get("public-key") or ""
        if peer.get("allowed_ips"):
            proxy["allowed-ips"] = peer.get("allowed_ips")
        if peer.get("reserved"):
            proxy["reserved"] = peer.get("reserved")
    elif mapped == "socks5":
        if item.get("username"):
            proxy["username"] = item.get("username")
        if item.get("password"):
            proxy["password"] = item.get("password")
    _singbox_tls(proxy, item.get("tls"))
    _singbox_transport(proxy, item.get("transport"))
    return proxy


def extract_singbox_from_data(data: dict[str, Any]) -> list[dict[str, Any]]:
    outbounds = data.get("outbounds")
    items = outbounds if isinstance(outbounds, list) else [data]
    found: list[dict[str, Any]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        proxy = convert_singbox_outbound(item)
        if proxy:
            found.append(proxy)
    return found


def _split_host_port(server: str, default_port: int = 443) -> tuple[str, int] | None:
    text = str(server or "").strip()
    if not text:
        return None
    if text.startswith("["):
        host, _, rest = text[1:].partition("]")
        port = rest[1:] if rest.startswith(":") else str(default_port)
        return host, int(port or default_port)
    if text.count(":") == 1:
        host, port = text.rsplit(":", 1)
        return host, int(port or default_port)
    return text, default_port


def extract_hysteria_client(data: dict[str, Any]) -> list[dict[str, Any]]:
    if "auth_str" not in data or "server" not in data:
        return []
    hp = _split_host_port(str(data.get("server") or ""))
    if not hp:
        return []
    host, port = hp
    proxy: dict[str, Any] = {
        "name": "hysteria",
        "type": "hysteria",
        "server": host,
        "port": port,
        "auth-str": data.get("auth_str") or "",
        "protocol": data.get("protocol") or "udp",
        "up": data.get("up_mbps") or data.get("up"),
        "down": data.get("down_mbps") or data.get("down"),
    }
    if data.get("server_name"):
        proxy["sni"] = data.get("server_name")
    if data.get("insecure") is True:
        proxy["skip-cert-verify"] = True
    if data.get("alpn"):
        proxy["alpn"] = [data.get("alpn")] if isinstance(data.get("alpn"), str) else data.get("alpn")
    if data.get("obfs"):
        proxy["obfs"] = data.get("obfs")
    return [proxy]


def extract_hysteria2_client(data: dict[str, Any]) -> list[dict[str, Any]]:
    if "outbounds" in data or "auth_str" in data:
        return []
    if "auth" not in data or "server" not in data:
        return []
    hp = _split_host_port(str(data.get("server") or ""))
    if not hp:
        return []
    host, port = hp
    tls = data.get("tls") if isinstance(data.get("tls"), dict) else {}
    bw = data.get("bandwidth") if isinstance(data.get("bandwidth"), dict) else {}
    proxy: dict[str, Any] = {
        "name": "hysteria2",
        "type": "hysteria2",
        "server": host,
        "port": port,
        "password": data.get("auth") or "",
    }
    if tls.get("sni"):
        proxy["sni"] = tls.get("sni")
    if tls.get("insecure") is True:
        proxy["skip-cert-verify"] = True
    if bw.get("up"):
        proxy["up"] = bw.get("up")
    if bw.get("down"):
        proxy["down"] = bw.get("down")
    return [proxy]


def extract_xray_proxies(data: dict[str, Any]) -> list[dict[str, Any]]:
    outbounds = data.get("outbounds")
    if not isinstance(outbounds, list):
        return []
    found: list[dict[str, Any]] = []
    for item in outbounds:
        if not isinstance(item, dict):
            continue
        protocol = str(item.get("protocol") or item.get("type") or "").lower()
        if protocol in {"freedom", "blackhole", "dns", "direct", "block"}:
            continue
        settings = item.get("settings") if isinstance(item.get("settings"), dict) else {}
        stream = item.get("streamSettings") if isinstance(item.get("streamSettings"), dict) else {}
        server = ""
        port = 0
        uuid = ""
        password = ""
        method = ""
        vnext = settings.get("vnext") if isinstance(settings.get("vnext"), list) else []
        servers = settings.get("servers") if isinstance(settings.get("servers"), list) else []
        if vnext and isinstance(vnext[0], dict):
            node = vnext[0]
            server = str(node.get("address") or "")
            port = int(node.get("port") or 0)
            users = node.get("users") if isinstance(node.get("users"), list) else []
            if users and isinstance(users[0], dict):
                uuid = str(users[0].get("id") or "")
                password = str(users[0].get("password") or "")
                method = str(users[0].get("encryption") or users[0].get("security") or "")
        elif servers and isinstance(servers[0], dict):
            node = servers[0]
            server = str(node.get("address") or "")
            port = int(node.get("port") or 0)
            uuid = str(node.get("id") or "")
            password = str(node.get("password") or "")
            method = str(node.get("method") or "")
        if not server or not port:
            continue
        mapped = {"shadowsocks": "ss", "socks": "socks5"}.get(protocol, protocol)
        if mapped not in SUPPORTED_PROXY_TYPES:
            continue
        proxy: dict[str, Any] = {
            "name": str(item.get("tag") or mapped),
            "type": mapped,
            "server": server,
            "port": port,
        }
        if mapped in {"vmess", "vless"} and uuid:
            proxy["uuid"] = uuid
            if mapped == "vless":
                proxy["encryption"] = method or "none"
            if mapped == "vmess":
                proxy["alterId"] = 0
                proxy["cipher"] = method or "auto"
        elif mapped in {"trojan", "ss"} and (password or uuid):
            proxy["password"] = password or uuid
            if mapped == "ss" and method:
                proxy["cipher"] = method
        net = str(stream.get("network") or "tcp").lower()
        if net in {"ws", "grpc", "http", "h2"}:
            proxy["network"] = "http" if net == "h2" else net
            if net == "ws":
                ws = stream.get("wsSettings") if isinstance(stream.get("wsSettings"), dict) else {}
                headers = ws.get("headers") if isinstance(ws.get("headers"), dict) else {}
                proxy["ws-opts"] = {"path": ws.get("path") or "/", "headers": {"Host": headers.get("Host") or ""}}
            if net == "grpc":
                grpc = stream.get("grpcSettings") if isinstance(stream.get("grpcSettings"), dict) else {}
                proxy["grpc-opts"] = {"grpc-service-name": grpc.get("serviceName") or ""}
        security = str(stream.get("security") or "").lower()
        if security in {"tls", "reality"}:
            proxy["tls"] = True
            tls = stream.get("tlsSettings") if isinstance(stream.get("tlsSettings"), dict) else {}
            reality = stream.get("realitySettings") if isinstance(stream.get("realitySettings"), dict) else {}
            sni = tls.get("serverName") or reality.get("serverName")
            if sni:
                proxy["sni"] = sni
            if tls.get("allowInsecure") is True:
                proxy["skip-cert-verify"] = True
            if security == "reality":
                proxy["reality-opts"] = {
                    "public-key": reality.get("publicKey") or "",
                    "short-id": (reality.get("shortId") or ""),
                }
        found.append(proxy)
    return found


def _iter_json_values(text: str, nested: bool = False) -> list[Any]:
    stripped = str(text or "").strip()
    if not stripped:
        return []
    if not nested:
        try:
            return [json.loads(stripped)]
        except Exception:
            pass
    decoder = json.JSONDecoder()
    values: list[Any] = []
    index = 0
    length = len(stripped)
    while index < length:
        while index < length and stripped[index] not in "{[":
            index += 1
        if index >= length:
            break
        try:
            value, end = decoder.raw_decode(stripped, index)
        except Exception:
            index += 1
            continue
        values.append(value)
        index = (index + 1) if nested else max(end, index + 1)
    return values


def _proxies_from_json_value(data: Any) -> list[dict[str, Any]]:
    if isinstance(data, list):
        found: list[dict[str, Any]] = []
        for item in data:
            found.extend(_proxies_from_json_value(item))
        return found
    if not isinstance(data, dict):
        return []
    proxies = data.get("proxies")
    if isinstance(proxies, list) and proxies:
        return [item for item in proxies if isinstance(item, dict)]
    if data.get("protocol") and isinstance(data.get("settings"), dict):
        from_xray = extract_xray_proxies({"outbounds": [data]})
        if from_xray:
            return from_xray
    for extracted in (
        extract_singbox_from_data(data),
        extract_xray_proxies(data),
        extract_hysteria_client(data),
        extract_hysteria2_client(data),
    ):
        if extracted:
            return extracted
    return []


def extract_client_json_proxies(text: str) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for value in _iter_json_values(text):
        found.extend(_proxies_from_json_value(value))
    if found:
        return found
    for value in _iter_json_values(text, nested=True):
        found.extend(_proxies_from_json_value(value))
    return found


_PARSE_POOL: ProcessPoolExecutor | None = None
_PARSE_POOL_LOCK = threading.Lock()
_PARSE_HUGE = 400_000


def start_parse_pool() -> ProcessPoolExecutor | None:
    global _PARSE_POOL
    if _PARSE_POOL is not None:
        return _PARSE_POOL
    with _PARSE_POOL_LOCK:
        if _PARSE_POOL is not None:
            return _PARSE_POOL
        workers = max(2, min(8, os.cpu_count() or 2))
        try:
            ctx = multiprocessing.get_context("forkserver")
        except ValueError:
            ctx = multiprocessing.get_context("spawn")
        _PARSE_POOL = ProcessPoolExecutor(max_workers=workers, mp_context=ctx)
        return _PARSE_POOL


def shutdown_parse_pool() -> None:
    global _PARSE_POOL
    pool = _PARSE_POOL
    _PARSE_POOL = None
    if pool is None:
        return
    pool.shutdown(wait=False, cancel_futures=True)


def _extract_proxies_pool(texts: list[str]) -> list[list[dict[str, Any]]]:
    if not texts:
        return []
    huge_items = [(index, item) for index, item in enumerate(texts) if len(item or "") >= _PARSE_HUGE]
    small_items = [(index, item) for index, item in enumerate(texts) if len(item or "") < _PARSE_HUGE]
    out: list[list[dict[str, Any]] | None] = [None] * len(texts)
    if small_items:
        if len(small_items) == 1:
            index, item = small_items[0]
            out[index] = extract_proxies(item)
        else:
            workers = min(8, max(1, len(small_items)))
            with ThreadPoolExecutor(max_workers=workers) as pool:
                results = list(pool.map(extract_proxies, [item for _index, item in small_items]))
            for (index, _item), parsed in zip(small_items, results):
                out[index] = parsed
    if huge_items:
        pool = start_parse_pool()
        if pool is None:
            for index, item in huge_items:
                out[index] = extract_proxies(item)
        else:
            futs = [(index, pool.submit(extract_proxies, item)) for index, item in huge_items]
            for index, fut in futs:
                try:
                    out[index] = fut.result(timeout=180)
                except Exception:
                    out[index] = extract_proxies(texts[index])
    return [item or [] for item in out]


def extract_proxies(text: str) -> list[dict[str, Any]]:
    decoded = maybe_base64_decode(text)
    stripped = decoded.strip()
    proxies: list[Any] = []
    if stripped.startswith("{") or stripped.startswith("["):
        proxies = extract_client_json_proxies(decoded)
    else:
        share_uris = extract_share_uris(decoded)
        if share_uris and "proxies:" not in decoded:
            clean = []
            for uri in share_uris:
                parsed = parse_share_uri(uri)
                if parsed:
                    clean.append(parsed)
            clean.extend(extract_client_json_proxies(decoded))
            return clean
        document = load_yaml_document(decoded)
        if isinstance(document, dict):
            proxies = document.get("proxies", [])
        elif isinstance(document, list):
            proxies = document
        else:
            proxies = []
        if not proxies:
            proxies = extract_proxy_block(decoded)
        if not proxies:
            proxies = extract_client_json_proxies(decoded)

    clean: list[dict[str, Any]] = []
    for proxy in proxies:
        if isinstance(proxy, dict):
            clean.append(dict(proxy))
    for uri in extract_share_uris(decoded):
        parsed = parse_share_uri(uri)
        if parsed:
            clean.append(parsed)
    return clean


def parse_share_uri(uri: str) -> dict[str, Any] | None:
    raw = uri.strip().rstrip(",;")
    scheme = raw.split("://", 1)[0].lower()
    try:
        if scheme == "vmess":
            return _parse_vmess_uri(raw)
        if scheme == "ss":
            return _parse_ss_uri(raw)
        if scheme == "ssr":
            return _parse_ssr_uri(raw)
        if scheme == "tuic":
            return _parse_tuic_uri(raw)
        if scheme in {"socks", "socks5", "socks5h"}:
            return _parse_userhost_uri(raw, "socks5")
        if scheme in {"http", "https"}:
            parsed = _parse_userhost_uri(raw, scheme)
            if parsed and (parsed.get("username") or parsed.get("password")):
                return parsed
            return None
        if scheme in {"wireguard", "wg"}:
            return _parse_wireguard_uri(raw)
        if scheme in {"vless", "trojan", "hysteria", "hysteria2", "hy2"}:
            return _parse_standard_uri(raw, scheme)
    except Exception:
        return None
    return None


def _b64url_decode(payload: str) -> str:
    text = payload.strip().replace("-", "+").replace("_", "/")
    pad = "=" * ((4 - len(text) % 4) % 4)
    return base64.b64decode(text + pad).decode("utf-8", errors="replace")


def _parse_ssr_uri(uri: str) -> dict[str, Any] | None:
    payload = uri.split("://", 1)[1].split("#", 1)[0]
    decoded = _b64url_decode(payload)
    main, _, query = decoded.partition("/?")
    if "?" in decoded and not query:
        main, _, query = decoded.partition("?")
    parts = main.split(":")
    if len(parts) < 6:
        return None
    host, port, protocol, method, obfs = parts[0], parts[1], parts[2], parts[3], parts[4]
    password = _b64url_decode(":".join(parts[5:]))
    params = {k.lower(): v[0] for k, v in parse_qs(query).items() if v}

    def _param_text(key: str) -> str:
        raw_val = params.get(key, "")
        if not raw_val:
            return ""
        try:
            return _b64url_decode(raw_val)
        except Exception:
            return unquote(raw_val)

    name = _param_text("remarks") or _fragment_name(uri, "ssr")
    proxy: dict[str, Any] = {
        "name": name,
        "type": "ssr",
        "server": host,
        "port": int(port),
        "cipher": method,
        "password": password,
        "protocol": protocol,
        "obfs": obfs,
    }
    proto_param = _param_text("protoparam")
    obfs_param = _param_text("obfsparam")
    if proto_param:
        proxy["protocol-param"] = proto_param
    if obfs_param:
        proxy["obfs-param"] = obfs_param
    return proxy


def _parse_tuic_uri(uri: str) -> dict[str, Any] | None:
    name = _fragment_name(uri, "tuic")
    parsed = urlparse(uri.split("#", 1)[0])
    if not parsed.hostname:
        return None
    qs = {k.lower(): v[0] for k, v in parse_qs(parsed.query).items() if v}
    user = unquote(parsed.username or "")
    password = unquote(parsed.password or "")
    if parsed.password is None and ":" in user:
        user, password = user.split(":", 1)
    uuid = qs.get("uuid") or user
    secret = password or qs.get("password") or ""
    if not uuid:
        return None
    proxy: dict[str, Any] = {
        "name": name,
        "type": "tuic",
        "server": parsed.hostname,
        "port": int(parsed.port or 443),
        "uuid": uuid,
        "password": secret,
        "udp": True,
    }
    sni = qs.get("sni") or qs.get("peer") or ""
    if sni:
        proxy["sni"] = sni
    cc = qs.get("congestion_control") or qs.get("congestion-control")
    if cc:
        proxy["congestion-controller"] = cc
    mode = qs.get("udp_relay_mode") or qs.get("udp-relay-mode")
    if mode:
        proxy["udp-relay-mode"] = mode
    if qs.get("alpn"):
        proxy["alpn"] = [item.strip() for item in qs["alpn"].split(",") if item.strip()]
    if qs.get("allowinsecure") in {"1", "true"} or qs.get("insecure") in {"1", "true"}:
        proxy["skip-cert-verify"] = True
    return proxy


def _parse_userhost_uri(uri: str, scheme: str) -> dict[str, Any] | None:
    name = _fragment_name(uri, scheme)
    parsed = urlparse(uri.split("#", 1)[0])
    if not parsed.hostname:
        return None
    proxy_type = "http" if scheme in {"http", "https"} else "socks5"
    default_port = 443 if scheme == "https" else 80 if scheme == "http" else 1080
    proxy: dict[str, Any] = {
        "name": name,
        "type": proxy_type,
        "server": parsed.hostname,
        "port": int(parsed.port or default_port),
    }
    if parsed.username:
        proxy["username"] = unquote(parsed.username)
    if parsed.password:
        proxy["password"] = unquote(parsed.password)
    if scheme == "https":
        proxy["tls"] = True
    return proxy


def _fragment_name(uri: str, fallback: str) -> str:
    if "#" in uri:
        return unquote(uri.split("#", 1)[1]).strip() or fallback
    return fallback


def _parse_vmess_uri(uri: str) -> dict[str, Any] | None:
    payload = uri.split("://", 1)[1].split("#", 1)[0]
    pad = "=" * ((4 - len(payload) % 4) % 4)
    data = json.loads(base64.b64decode(payload + pad).decode("utf-8", errors="replace"))
    if not isinstance(data, dict):
        return None
    name = str(data.get("ps") or _fragment_name(uri, "vmess")).strip()
    proxy: dict[str, Any] = {
        "name": name,
        "type": "vmess",
        "server": str(data.get("add", "")).strip(),
        "port": int(data.get("port", 0)),
        "uuid": str(data.get("id", "")).strip(),
        "alterId": int(data.get("aid") or 0),
        "cipher": str(data.get("scy") or "auto"),
        "network": str(data.get("net") or "tcp"),
        "tls": str(data.get("tls") or "").lower() in {"tls", "true", "1"},
        "udp": True,
    }
    host = str(data.get("host") or "").strip()
    path = str(data.get("path") or "/").strip() or "/"
    sni = str(data.get("sni") or host).strip()
    if proxy["tls"] and sni:
        proxy["servername"] = sni
    if data.get("fp"):
        proxy["client-fingerprint"] = str(data.get("fp"))
    if proxy["network"] == "ws":
        proxy["ws-opts"] = {"path": path, "headers": {"Host": host or proxy["server"]}}
    elif proxy["network"] == "grpc":
        proxy["grpc-opts"] = {"grpc-service-name": path.lstrip("/")}
    return proxy


def _parse_ss_uri(uri: str) -> dict[str, Any] | None:
    rest = uri.split("://", 1)[1]
    name = _fragment_name(uri, "ss")
    main = rest.split("#", 1)[0]
    plugin = ""
    if "/?" in main:
        main, plugin = main.split("/?", 1)
    elif "?" in main:
        main, plugin = main.split("?", 1)
    if "@" not in main:
        pad = "=" * ((4 - len(main) % 4) % 4)
        main = base64.b64decode(main + pad).decode("utf-8", errors="replace")
    userinfo, hostport = main.rsplit("@", 1)
    if ":" not in userinfo:
        pad = "=" * ((4 - len(userinfo) % 4) % 4)
        userinfo = base64.b64decode(userinfo + pad).decode("utf-8", errors="replace")
    method, password = userinfo.split(":", 1)
    host, port = hostport.rsplit(":", 1)
    proxy: dict[str, Any] = {
        "name": name,
        "type": "ss",
        "server": unquote(host),
        "port": int(port),
        "cipher": unquote(method),
        "password": unquote(password),
        "udp": True,
    }
    if plugin:
        qs = parse_qs(plugin)
        if qs.get("plugin"):
            proxy["plugin"] = qs["plugin"][0]
    return proxy


def _parse_wireguard_uri(uri: str) -> dict[str, Any] | None:
    name = _fragment_name(uri, "wireguard")
    parsed = urlparse(uri.split("#", 1)[0])
    qs = {k.lower().replace("_", "-"): v[0] for k, v in parse_qs(parsed.query).items() if v}
    private_key = unquote(parsed.username or "") or qs.get("privatekey") or qs.get("private-key") or ""
    public_key = qs.get("publickey") or qs.get("public-key") or qs.get("peer-public-key") or ""
    host = parsed.hostname or qs.get("server") or qs.get("endpoint") or ""
    port = parsed.port or qs.get("port") or 51820
    if not private_key or not host:
        return None
    try:
        port = int(port)
    except Exception:
        return None
    proxy: dict[str, Any] = {
        "name": name,
        "type": "wireguard",
        "server": host,
        "port": port,
        "private-key": private_key,
        "udp": True,
    }
    if public_key:
        proxy["public-key"] = public_key
    address = qs.get("address") or qs.get("ip") or ""
    if address:
        first = address.split(",")[0].split("/")[0].strip()
        if ":" in first:
            proxy["ipv6"] = first
        elif first:
            proxy["ip"] = first
    if qs.get("ipv6"):
        proxy["ipv6"] = qs["ipv6"].split("/")[0].strip()
    if qs.get("dns"):
        proxy["dns"] = [item.strip() for item in qs["dns"].split(",") if item.strip()]
    if qs.get("mtu"):
        try:
            proxy["mtu"] = int(qs["mtu"])
        except Exception:
            pass
    reserved = qs.get("reserved") or ""
    if reserved:
        if "," in reserved:
            try:
                proxy["reserved"] = [int(item.strip()) for item in reserved.split(",") if item.strip()]
            except Exception:
                proxy["reserved"] = reserved
        else:
            proxy["reserved"] = reserved
    psk = qs.get("presharedkey") or qs.get("preshared-key") or ""
    if psk:
        proxy["preshared-key"] = psk
    return proxy


def _parse_standard_uri(uri: str, scheme: str) -> dict[str, Any] | None:
    name = _fragment_name(uri, scheme)
    main = uri.split("#", 1)[0]
    parsed = urlparse(main)
    if not parsed.hostname or not parsed.port:
        return None
    user = unquote(parsed.username or "")
    qs = {k.lower(): v[0] for k, v in parse_qs(parsed.query).items() if v}
    net = (qs.get("type") or qs.get("network") or "tcp").lower()
    security = (qs.get("security") or "").lower()
    proxy_type = "hysteria2" if scheme in {"hy2", "hysteria2"} else scheme
    proxy: dict[str, Any] = {
        "name": name,
        "type": proxy_type,
        "server": parsed.hostname,
        "port": int(parsed.port),
        "udp": True,
    }
    if proxy_type == "vless":
        proxy["uuid"] = user
        proxy["encryption"] = qs.get("encryption") or "none"
        if qs.get("flow"):
            proxy["flow"] = qs["flow"]
    elif proxy_type == "trojan":
        proxy["password"] = user
    else:
        proxy["password"] = user

    tls = security in {"tls", "reality"} or qs.get("sni") or proxy_type in {"trojan", "hysteria2"}
    if tls:
        proxy["tls"] = True
    sni = qs.get("sni") or qs.get("servername") or qs.get("host") or ""
    if sni:
        proxy["servername"] = sni
        if proxy_type == "trojan":
            proxy["sni"] = sni
    if qs.get("fp"):
        proxy["client-fingerprint"] = qs["fp"]
    if qs.get("insecure") in {"1", "true"} or qs.get("allowinsecure") in {"1", "true"}:
        proxy["skip-cert-verify"] = True
    if security == "reality":
        proxy["tls"] = True
        reality: dict[str, Any] = {}
        if qs.get("pbk"):
            reality["public-key"] = qs["pbk"]
        if qs.get("sid"):
            reality["short-id"] = qs["sid"]
        if reality:
            proxy["reality-opts"] = reality

    proxy["network"] = net
    path = qs.get("path") or "/"
    host = qs.get("host") or sni or parsed.hostname
    if net == "ws":
        proxy["ws-opts"] = {"path": path, "headers": {"Host": host}}
    elif net == "grpc":
        proxy["grpc-opts"] = {"grpc-service-name": (qs.get("servicename") or path).lstrip("/")}
    return proxy


def _run_toolkit_item(
    source: dict[str, Any],
    spec: dict[str, Any],
    source_seen: set[str] | None = None,
) -> dict[str, Any]:
    url = str(spec.get("url") or "")
    toolkit_spec = url[len("discover:toolkit:"):]
    child, _sep, rest = toolkit_spec.partition(":")
    child_l = child.lower()
    prefer = spec.get("prefer") or ""
    verify_hash = spec.get("verify_hash") or False
    result: dict[str, Any] = {
        "kind": child_l,
        "rest": rest,
        "direct": [],
        "used_url": "",
        "candidates": [],
        "embedded": [],
        "archive": "",
        "merge_all": False,
        "ok": False,
    }
    if not rest:
        print(f"[WARN] toolkit need kind | reason=ss-apk|sr-apk|crg|1vpn-crx | url={url}")
        return result
    seen = source_seen if source_seen is not None else set()
    prefix = source_tag(source)
    if child_l == "1vpn-crx":
        vpn_found, vpn_url = _discover_toolkit_1vpn_crx(rest)
        if vpn_found:
            _marks, kept = _dedupe_proxies(vpn_found, seen, prefix=prefix)
            result["direct"] = kept
            result["used_url"] = vpn_url or rest
            result["ok"] = True
        return result
    if child_l in {"ss-apk", "sr-apk"}:
        apk_found, apk_url = _discover_toolkit_encrypted_apk(
            child_l,
            source,
            rest,
            _APK_FILE_ORDER[child_l],
            prefer=prefer,
            verify_hash=verify_hash,
            user_agent=spec.get("user_agent") or "",
            referer=spec.get("referer") or "",
        )
        if apk_found:
            _marks, kept = _dedupe_proxies(apk_found, seen, prefix=prefix)
            result["direct"] = kept
            result["used_url"] = apk_url or url
            result["ok"] = True
        return result
    if child_l == "crg":
        candidates, embedded, archive = _discover_toolkit_crg(
            rest,
            prefer=prefer,
            verify_hash=verify_hash,
        )
        result["candidates"] = candidates
        result["embedded"] = embedded
        result["archive"] = archive
        result["merge_all"] = not spec.get("first_hit")
        result["ok"] = True
        return result
    print(f"[WARN] toolkit need kind | reason=ss-apk|sr-apk|crg|1vpn-crx | url={url}")
    return result


def _collect_single_source(source: dict[str, Any]) -> list[dict[str, Any]]:
    started = time.time()
    source_found: list[dict[str, Any]] = []
    source_seen: set[str] = set()
    used_url = ""
    crg_archive = ""
    crg_embedded: list[dict[str, Any]] = []
    discover_pages: list[str] = []
    first_pages: list[str] = []
    ingest_hits: list[tuple[str, list[str], int]] = []
    contrib_urls: list[str] = []
    tried_addrs: set[str] = set()
    discovered_pages: set[str] = set()
    reserved_addrs: set[str] = set()
    for later in _source_queue(source)[1:]:
        reserved_addrs.update(_queue_addr_keys(later, source))

    def _print_hits() -> None:
        nonlocal ingest_hits, contrib_urls
        if not ingest_hits:
            return
        for url, _, new in ingest_hits:
            if new > 0 and not url.startswith("embedded:"):
                contrib_urls.append(url)
        head = set(first_pages)
        ordered = [row for row in ingest_hits if row[0] in head] + [
            row for row in ingest_hits if row[0] not in head
        ]
        _print_ingest_groups(ordered)
        ingest_hits = []

    main_count = len(_primary_items(source))
    for item_index, item in enumerate(_source_queue(source)):
        if source_found and item_index >= main_count:
            break
        spec = _item_spec(item, source)
        url = spec["url"]
        prefer = spec["prefer"]
        exclude = spec["exclude"]
        verify_hash = spec["verify_hash"]
        first_hit = spec["first_hit"]
        bare_link = spec["bare_link"]
        merge_all = False
        first_pages = []
        crg_embedded = []
        crg_archive = ""
        _bare_stash(clear=True)
        if url.startswith("discover:article:"):
            candidates = discover_article(
                url[len("discover:article:"):],
                prefer=prefer,
                bare_link=bare_link,
            )
            merge_all = not first_hit
            discover_pages = _discover_pages_get()
            if merge_all:
                first_pages = unique_ordered(
                    [_blob_to_raw(p) for p in discover_pages if p]
                )
                candidates = unique_ordered(first_pages + list(candidates))
        elif url.startswith("discover:sublink:"):
            page = url[len("discover:sublink:"):]
            resolved = _resolve_github_readme(_blob_to_raw(page.strip()))
            page_keys = {_source_addr_key(page), _source_addr_key(resolved)}
            reserved_hit = bool(page_keys & reserved_addrs) and item_index > 0
            already = bool(page_keys & discovered_pages) and not reserved_hit
            if already:
                candidates = []
            else:
                candidates = discover_sublink(
                    page,
                    prefer=prefer,
                    exclude=exclude,
                    bare_link=bare_link,
                )
                discovered_pages.add(_source_addr_key(page))
                discovered_pages.add(_source_addr_key(resolved))
            merge_all = not first_hit
            discover_pages = _discover_pages_get() or [_blob_to_raw(page)]
            if merge_all:
                first_pages = unique_ordered(
                    [_blob_to_raw(p) for p in discover_pages if p]
                )
                candidates = unique_ordered(first_pages + list(candidates))
        elif url.startswith("discover:toolkit:"):
            job = _take_toolkit_job(source)
            if job and job.get("done"):
                packed = job.get("packed") or {}
            else:
                packed = _run_toolkit_item(source, spec, source_seen)
            if packed.get("direct"):
                source_found.extend(packed["direct"])
                used_url = packed.get("used_url") or used_url
                continue
            if not packed.get("ok"):
                continue
            candidates = list(packed.get("candidates") or [])
            crg_embedded = list(packed.get("embedded") or [])
            crg_archive = packed.get("archive") or ""
            merge_all = bool(packed.get("merge_all"))
        else:
            addr = _source_addr_key(url)
            if addr in tried_addrs and item_index == 0:
                continue
            if addr in tried_addrs and item_index > 0:
                tried_addrs.discard(addr)
            candidates = [url]
            print(f"[INFO] source try link | url={url}")
        if crg_embedded:
            prefix = source_tag(source)
            marks, kept_embed = _dedupe_proxies(
                crg_embedded, source_seen, prefix=prefix
            )
            if marks:
                ingest_hits.append(("embedded://archive-config", marks, len(kept_embed)))
            source_found.extend(kept_embed)
        pending = []
        for item in unique_ordered(candidates):
            key = _source_addr_key(item)
            if key in tried_addrs and not (item_index > 0 and key in reserved_addrs):
                continue
            pending.append(item)
        ua = spec["user_agent"]
        ref = spec["referer"]

        def _ingest(url: str, text: str, found: list[dict[str, Any]] | None = None) -> bool:
            nonlocal used_url
            tried_addrs.add(_source_addr_key(url))
            if found is None:
                if len(text) >= 400_000:
                    found = (_extract_proxies_pool([text]) or [[]])[0]
                else:
                    found = extract_proxies(text)
            if not found:
                if not merge_all:
                    _note_debug("empty", where="source-try", url=url)
                return False
            prefix = source_tag(source)
            marks, kept = _dedupe_proxies(found, source_seen, prefix=prefix)
            ingest_hits.append((url, marks, len(kept)))
            if not kept:
                return bool(found)
            source_found.extend(kept)
            used_url = url
            return True

        if merge_all and pending:
            def _fetch_one(url: str) -> tuple[str, str | None, str]:
                try:
                    body = fetch_text(
                        url,
                        retries=0,
                        user_agent=ua,
                        referer=ref,
                        timeout=CFG_FETCH_TIMEOUT,
                    )
                    return url, body, ""
                except Exception as exc:
                    _note_debug(exc, where="source-try", url=url)
                    return url, None, str(exc)

            def _fetch_pool(urls: list[str]) -> dict[str, str]:
                got: dict[str, str] = {}
                if not urls:
                    return got
                workers = _adapt_workers("io", min(CFG_FETCH_WORKERS, len(urls)))
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    futs = [pool.submit(_fetch_one, url) for url in urls]
                    for future in as_completed(futs):
                        url, text, err = future.result()
                        if err or text is None:
                            continue
                        got[url] = text
                return got

            def _ingest_groups(urls: list[str]) -> None:
                groups = _ingest_url_groups(urls)
                if not groups:
                    return
                index = {url: gi for gi, group in enumerate(groups) for url in group}
                left = [len(group) for group in groups]
                bucket: list[dict[str, str]] = [{} for _ in groups]
                ordered = [url for group in groups for url in group]
                workers = _adapt_workers("io", min(CFG_FETCH_WORKERS, len(ordered)))
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    futs = [pool.submit(_fetch_one, url) for url in ordered]
                    for future in as_completed(futs):
                        url, text, _err = future.result()
                        gi = index.get(url)
                        if gi is None:
                            continue
                        if text:
                            bucket[gi][url] = text
                        left[gi] -= 1
                        if left[gi] != 0:
                            continue
                        ready = [item for item in groups[gi] if item in bucket[gi]]
                        parsed = _extract_proxies_pool([bucket[gi][item] for item in ready])
                        for item, found in zip(ready, parsed):
                            _ingest(item, bucket[gi][item], found)
                        _print_hits()

            _ingest_groups(pending)
            if (
                str(bare_link or "").strip().lower() not in {"all", "none"}
                and _bare_stash()
                and (
                (not first_hit and len(source_seen) <= 10)
                or (first_hit and not source_seen)
                )
            ):
                extra = [
                    link
                    for link in unique_ordered(_bare_stash())
                    if link not in pending
                    and _source_addr_key(link) not in tried_addrs
                    and _source_addr_key(link) not in reserved_addrs
                ]
                if extra:
                    print(
                        f"[INFO] sublink file_nodes={len(source_seen)} "
                        f"| bare links={len(extra)}"
                    )
                    _ingest_groups(extra)
        else:
            for url in pending:
                try:
                    text = fetch_text(url, user_agent=ua, referer=ref)
                except Exception as exc:
                    _note_debug(exc, where="source-try", url=url)
                    continue
                if _ingest(url, text):
                    break
                if source_found:
                    break
        _print_hits()
    if ingest_hits:
        _print_hits()
    live_n = len(source_found)
    if live_n < 10:
        previous, raw_name, raw_stamp = load_previous_source_proxies(source)
        raw_n = len(previous)
        reuse = live_n == 0 or raw_n >= 10
        if reuse and raw_n:
            kind = "no proxies" if live_n == 0 else "few proxies"
            print(
                f"[WARN] {kind} | found={live_n} | raw={raw_n}"
            )
            _marks, kept = _dedupe_proxies(previous, source_seen)
            source_found.extend(kept)
            print(
                f"[REUSE] raw | file={raw_name} | stamp={raw_stamp}"
            )
    if not source_found:
        page = ""
        if discover_pages:
            page = str(discover_pages[0])
        elif used_url:
            page = str(used_url)
        else:
            page = str(source.get("primary") or "")
        label = "discovery failed" if discover_pages else "source failed"
        print(f"[WARN] {label} | url={page}")
    if source_found:
        items = _primary_items(source)
        urls = []
        for item in items:
            raw = str(item)
            if raw.startswith("discover:toolkit:"):
                raw = raw.split(":", 3)[-1]
            elif raw.startswith("discover:"):
                raw = raw.split(":", 2)[-1]
            urls.append(raw)
        if crg_archive:
            urls = [crg_archive]
        if urls:
            agg = _aggregate_urls(urls)
            extra = f" | from={len(urls)} | url={agg}"
        else:
            extra = ""
        print(f"[OK] proxies={len(source_found)} | source={source_bracket(source)}{extra}")
    _SOURCE_SPANS.append(
        f"[SOURCE] name={source_bracket(source)} | elapsed={time.time() - started:.1f}s "
        f"| proxies={len(source_found)}"
    )
    return source_found


def collect_proxies() -> tuple[int, list[dict[str, Any]], dict[str, int]]:
    global _SEP_JUST_PRINTED
    collected: list[dict[str, Any]] = []
    jobs = [source for source in SOURCE_GROUPS if source_label(source)]
    skipped = len(SOURCE_GROUPS) - len(jobs)
    for _ in range(skipped):
        print("[WARN] skip source without name")
    live: dict[int, list[str]] = {}
    done: dict[int, threading.Event] = {}
    found_box: dict[int, list[dict[str, Any]]] = {}
    next_i = 0
    first = True

    def _run(index: int, source: dict[str, Any]) -> int:
        chunks: list[str] = []
        live[index] = chunks
        done[index] = threading.Event()
        _LOG_CAPTURE.buf = chunks
        token = _CAPTURE_BUF.set(chunks)
        try:
            found_box[index] = _collect_single_source(source)
        finally:
            _LOG_CAPTURE.buf = None
            _CAPTURE_BUF.reset(token)
            done[index].set()
        return index

    workers = min(3, max(1, len(jobs)))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(_run, index, source) for index, source in enumerate(jobs)]
        while next_i < len(jobs):
            if not first:
                _SEP_JUST_PRINTED = False
                print_sep()
                sys.stdout.flush()
            first = False
            printed = 0
            while True:
                chunks = live.get(next_i)
                if chunks is not None:
                    text = "".join(chunks)
                    fresh = text[printed:]
                    if "\n" in fresh:
                        head, tail = fresh.rsplit("\n", 1)
                        print(head)
                        sys.stdout.flush()
                        printed = len(text) - len(tail)
                ev = done.get(next_i)
                if ev is not None and ev.is_set():
                    rest = "".join(live.get(next_i) or [])[printed:]
                    if rest:
                        print(rest, end="" if rest.endswith("\n") else "\n")
                        sys.stdout.flush()
                    collected.extend(found_box.get(next_i) or [])
                    next_i += 1
                    break
                time.sleep(0.05)
        for fut in futs:
            fut.result()

    _SEP_JUST_PRINTED = False
    print_sep()
    prepare_geo_score()
    _SEP_JUST_PRINTED = False
    print_sep()
    snapshot = [dict(item) if isinstance(item, dict) else item for item in collected]
    _RAW_WRITE_DONE.clear()

    def _write_raw_bg() -> None:
        try:
            write_raw_backup(snapshot)
        except Exception as exc:
            _note_debug(exc, where="raw-write")
            global _RAW_WRITE_LOG
            _RAW_WRITE_LOG = ""
        finally:
            _RAW_WRITE_DONE.set()

    threading.Thread(target=_write_raw_bg, name="raw-write", daemon=True).start()
    sanitized = sanitize_and_deduplicate(collected)
    if MAX_CANDIDATES > 0 and len(sanitized) > MAX_CANDIDATES:
        print(f"[WARN] limiting candidates | from={len(sanitized)} | to={MAX_CANDIDATES}")
        sanitized = sanitized[:MAX_CANDIDATES]
    collected_counts: dict[str, int] = {}
    for proxy in collected:
        if not isinstance(proxy, dict):
            continue
        key = source_prefix_of(str(proxy.get("name") or ""))
        collected_counts[key] = collected_counts.get(key, 0) + 1
    with _BODY_CACHE_LOCK:
        _BODY_CACHE.clear()
    return len(collected), sanitized, collected_counts


def _primary_items(source: dict[str, Any]) -> list[Any]:
    value = source.get("primary")
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return list(value)
    return [value]


def _source_queue(source: dict[str, Any]) -> list[Any]:
    items = list(_primary_items(source))
    items.extend(source.get("fallbacks") or [])
    return items


def _queue_addr_keys(item: Any, source: dict[str, Any]) -> set[str]:
    spec = _item_spec(item, source)
    raw = str(spec.get("url") or "")
    if raw.startswith("discover:"):
        raw = raw.split(":", 2)[-1]
    keys = {_source_addr_key(raw), _source_addr_key(_blob_to_raw(raw))}
    resolved = _resolve_github_readme(_blob_to_raw(raw.strip()))
    if resolved:
        keys.add(_source_addr_key(resolved))
    return {key for key in keys if key}


# Reserved source flag: first_hit=True → stop after the first URL that yields nodes.
# Not set on existing sources.
# bare_link: "all" scan every bare URL; "none" never scan bare links.


def _pick_field(item: Any, source: dict[str, Any], key: str, default: Any = "") -> Any:
    if isinstance(item, dict) and key in item:
        return item[key]
    if key in source:
        return source[key]
    return default


def _flag(value: Any, default: bool = False) -> bool:
    if value is None or value == "":
        return default
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _item_spec(item: Any, source: dict[str, Any]) -> dict[str, Any]:
    url = str(item.get("url") or "") if isinstance(item, dict) else str(item or "")
    return {
        "url": url,
        "prefer": ",".join(_prefer_tokens(_pick_field(item, source, "prefer", "") or "")),
        "exclude": str(_pick_field(item, source, "exclude", "") or ""),
        "verify_hash": _flag(_pick_field(item, source, "verify_hash", None)),
        "bare_link": str(_pick_field(item, source, "bare_link", "") or "").strip().lower(),
        "first_hit": _flag(_pick_field(item, source, "first_hit", None)),
        "user_agent": str(_pick_field(item, source, "user_agent", "") or ""),
        "referer": str(_pick_field(item, source, "referer", "") or ""),
    }


def _github_repo_home(url: str) -> tuple[str, str] | None:
    parsed = urlparse(str(url or "").strip())
    host = (parsed.netloc or "").lower()
    if host not in {"github.com", "www.github.com"}:
        return None
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) != 2:
        return None
    if parts[1].lower().endswith(".git"):
        parts[1] = parts[1][:-4]
    return parts[0], parts[1]


def _github_listing_paths(html_text: str, owner: str, repo: str, kind: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    wanted = "file" if kind == "blob" else "directory"

    def _add(ref: str, path: str) -> None:
        ref = unquote(str(ref or "")).strip()
        path = unquote(str(path or "")).split("#", 1)[0].split("?", 1)[0].strip("/")
        if not ref or not path or (ref, path) in seen:
            return
        seen.add((ref, path))
        rows.append((ref, path))

    for block in re.findall(r'<script type="application/json"[^>]*>(.*?)</script>', html_text or ""):
        try:
            payload = json.loads(block)
        except Exception:
            continue
        route = (payload.get("payload") or {}).get("codeViewTreeRoute") or {}
        tree = route.get("tree") or {}
        items = tree.get("items") if isinstance(tree, dict) else None
        if not isinstance(items, list):
            continue
        ref = (route.get("refInfo") or {}).get("name") or "master"
        for item in items:
            if not isinstance(item, dict):
                continue
            if str(item.get("contentType") or "") != wanted:
                continue
            _add(ref, str(item.get("path") or ""))
    if rows:
        return rows
    pattern = re.compile(
        rf"/{re.escape(owner)}/{re.escape(repo)}/{kind}/([^/\"\'?]+)/([^\"\'?]+)",
        re.I,
    )
    for match in pattern.finditer(html_text or ""):
        _add(match.group(1), match.group(2))
    return rows


def _readme_score(path: str) -> int:
    name = path.rsplit("/", 1)[-1].lower()
    if "readme" not in name:
        return 0
    if name == "readme.md":
        return 3
    if name.startswith("readme."):
        return 2
    return 1


def _try_readme_raws(owner: str, repo: str, items: list[tuple[str, str]]) -> str:
    ranked = sorted(
        (( _readme_score(path), ref, path) for ref, path in items if _readme_score(path)),
        reverse=True,
    )
    for _, ref, path in ranked:
        raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}"
        try:
            body = fetch_text(raw, retries=1, timeout=10)
        except Exception:
            continue
        if body.strip():
            return raw
    return ""


def _resolve_github_readme(url: str) -> str:
    home = _github_repo_home(url)
    if not home:
        return url
    owner, repo = home
    page = f"https://github.com/{owner}/{repo}"
    html_text = ""
    try:
        html_text = fetch_text(page, retries=1, timeout=15)
    except Exception:
        html_text = ""
    blobs = _github_listing_paths(html_text, owner, repo, "blob")
    root_hits = [(ref, path) for ref, path in blobs if "/" not in path]
    hit = _try_readme_raws(owner, repo, root_hits)
    if hit:
        return hit
    trees = [
        (ref, path) for ref, path in _github_listing_paths(html_text, owner, repo, "tree")
        if "/" not in path
    ]
    nested: list[tuple[str, str]] = []
    for ref, path in trees[:20]:
        try:
            sub = fetch_text(
                f"https://github.com/{owner}/{repo}/tree/{ref}/{path}",
                retries=1,
                timeout=10,
            )
        except Exception:
            continue
        nested.extend(_github_listing_paths(sub, owner, repo, "blob"))
    hit = _try_readme_raws(owner, repo, nested)
    if hit:
        return hit
    for ref in ("HEAD", "main", "master"):
        for name in ("README.md", "ReadMe.md", "README.MD", "readme.md", "README"):
            raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{name}"
            try:
                body = fetch_text(raw, retries=1, timeout=10)
            except Exception:
                continue
            if body.strip():
                return raw
    return url


def _source_addr_key(link: str) -> str:
    text = _blob_to_raw(str(link or "").strip()).split("?", 1)[0].rstrip("/")
    text = re.sub(
        r"(https://raw\.githubusercontent\.com/[^/]+/[^/]+/)refs/heads/",
        r"\1",
        text,
        flags=re.I,
    )
    return text.lower()


def _blob_to_raw(link: str) -> str:
    blob = re.search(
        r"github\.com/([^/]+)/([^/]+)/(?:blob|tree)/([^/]+)/(.+)",
        link,
        re.IGNORECASE,
    )
    if blob:
        owner, repo, ref, path = blob.groups()
        return f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}"
    return link


def _prefer_tokens(prefer: Any) -> list[str]:
    if isinstance(prefer, (list, tuple)):
        items = [str(item) for item in prefer]
    else:
        items = re.split(r"[,|]", str(prefer or ""))
    return [item.strip() for item in items if item and item.strip()]


def _prefer_match_tokens(prefer: Any) -> list[str]:
    return [item for item in _prefer_tokens(prefer) if not item.lower().startswith("priority:")]


def _prefer_priority(prefer: Any) -> list[str]:
    found: list[str] = []
    for item in _prefer_tokens(prefer):
        if item.lower().startswith("priority:"):
            name = item.split(":", 1)[1].strip().lower()
            if name and name not in found:
                found.append(name)
    return found


def _prefer_literal(pattern: str) -> bool:
    text = str(pattern or "").strip()
    if not text:
        return False
    if "://" in text or text.lower().startswith("www."):
        return True
    if "\\" not in text and re.fullmatch(r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+", text):
        return True
    return False


def _prefer_pattern(pattern: str) -> str:
    text = str(pattern or "")
    if _prefer_literal(text):
        return re.escape(text)
    if "\\" in text or re.search(r"[()[\]{}+^$|]", text):
        return text
    if "*" in text or "?" in text:
        return "".join(
            ".*" if char == "*" else "." if char == "?" else re.escape(char)
            for char in text
        )
    return re.escape(text)


def _prefer_spans(pattern: str, text: str) -> list[tuple[int, int]]:
    if not pattern or text is None:
        return []
    flags = re.I
    raw = _prefer_pattern(pattern)
    try:
        matches = list(re.finditer(raw, text, flags))
    except re.error:
        matches = list(re.finditer(re.escape(pattern), text, flags))
    return [(m.start(), m.end()) for m in matches]


def _score_sub_link(url: str, context: str = "", prefer: Any = "", distance: int = 9999) -> int:
    tokens = _prefer_match_tokens(prefer)
    if not tokens:
        return 0
    blob = f"{url} {context}"
    score = 0
    hits = 0
    for index, hint in enumerate(tokens):
        if hint and _prefer_spans(hint, blob):
            hits += 1
            score += max(1000, 100000 - index * 5000)
    score += hits * 20000
    score += max(0, 10000 - min(distance, 10000))
    return score


def _collect_sub_links(
    text: str,
    page_url: str = "",
    prefer: str = "",
    exclude: str = "",
) -> list[str]:
    text = html.unescape(text or "")
    files: list[tuple[int, str]] = []
    bare: list[tuple[int, str]] = []
    file_re = re.compile(r"\.(?:yaml|yml|txt|json)(?:$|[?#])", re.I)
    skip_re = re.compile(
        r"(github\.com|youtube\.com|youtu\.be|karing\.app|"
        r"t\.me/|telegram\.(?:me|org)|api\.w\.org|clarity\.ms|v2ray\.com|"
        r"\.(?:html?|png|jpe?g|gif|svg|webp|js|css|zip|exe|dmg|apk)(?:$|[?#&]))",
        re.I,
    )
    exclude_tokens = _prefer_tokens(exclude)
    prefer_positions = []
    for hint in _prefer_tokens(prefer):
        prefer_positions.extend(start for start, _end in _prefer_spans(hint, text))
    for match in re.finditer(r"https?://[^\s\"'`<>\]\|)]+", text, re.I):
        raw = match.group(0).split("`")[0].rstrip(").,;\"'|")
        link = _blob_to_raw(raw)
        if exclude_tokens and any(_prefer_spans(token, link) for token in exclude_tokens):
            continue
        url_start = match.start()
        min_distance = 9999
        if prefer_positions:
            min_distance = min(abs(url_start - pos) for pos in prefer_positions)
        scored = _score_sub_link(link, match.group(0), prefer=prefer, distance=min_distance)
        if file_re.search(link):
            files.append((scored, link))
        elif skip_re.search(link):
            continue
        else:
            bare.append((min_distance, scored, link))
    if page_url:
        for match in re.finditer(
            r"""(?:href|src)=["']([^"']+\.(?:yaml|yml|txt|json)(?:[?#][^"']*)?)["']""",
            text,
            re.I,
        ):
            link = urljoin(page_url, html.unescape(match.group(1)))
            if not link.startswith("http"):
                continue
            if exclude_tokens and any(_prefer_spans(token, link) for token in exclude_tokens):
                continue
            dist = 9999
            if prefer_positions:
                dist = min(abs(match.start() - pos) for pos in prefer_positions)
            files.append((_score_sub_link(link, match.group(0), prefer=prefer, distance=dist), link))
    files.sort(key=lambda item: item[0], reverse=True)
    if prefer_positions:
        bare.sort(key=lambda item: (item[0], -item[1]))
    else:
        bare.sort(key=lambda item: item[1], reverse=True)
    file_links = unique_ordered([url for _, url in files])
    bare_links = unique_ordered([url for _, _, url in bare if url not in file_links])
    ranked = unique_ordered(
        file_links
        + [url for url in bare_links]
    )
    return file_links, bare_links, ranked


def discover_sublink(
    page_url: str,
    prefer: str = "",
    exclude: str = "",
    bare_link: str = "",
) -> list[str]:
    given = _blob_to_raw(page_url.strip())
    page_url = _resolve_github_readme(given)
    if _github_repo_home(given):
        print(f"[INFO] sublink try repo | url={given}")
    _discover_pages_set([page_url])
    print(f"[INFO] sublink try page | url={page_url}")
    try:
        body = fetch_text(page_url)
    except Exception as exc:
        _note_debug(exc, where="sublink", url=page_url)
        return []
    file_links, bare_links, ranked = _collect_sub_links(
        body, page_url, prefer=prefer, exclude=exclude
    )
    mode = str(bare_link or "").strip().lower()
    if mode == "all":
        found = unique_ordered(file_links + bare_links)
        if found:
            return found
        _note_debug("no links", where="sublink", url=page_url)
        return []
    if mode == "none":
        if file_links:
            return file_links
        _note_debug("no links", where="sublink", url=page_url)
        return []
    if _prefer_tokens(prefer):
        found = unique_ordered(file_links + bare_links[:3])
        if found:
            return found
        _note_debug("no links", where="sublink", url=page_url)
        return []
    if file_links:
        _bare_stash(extend=bare_links)
        return file_links
    if bare_links:
        return bare_links
    _note_debug("no links", where="sublink", url=page_url)
    return []


def _collect_article_links(text: str, page_url: str) -> list[str]:
    text = html.unescape(text or "")
    found: list[str] = []
    for match in re.finditer(r"https?://[^\s\"'<>\]]+|href=[\"']([^\"']+)[\"']", text, re.I):
        link = match.group(1) or match.group(0)
        if link.lower().startswith("href="):
            continue
        if link.startswith("/"):
            from urllib.parse import urljoin
            link = urljoin(page_url, link)
        if not link.startswith("http"):
            continue
        if re.search(r"\.(?:yaml|yml|txt|json|apk|exe|dmg|zip|png|jpe?g|gif|svg|webp|js|css)(?:$|[?#])", link, re.I):
            continue
        if re.search(r"/fn/\d{8}|/post/|/p/\d+", link) or link.endswith(".html"):
            found.append(link)
    return unique_ordered(found)


def _page_stamp(text: str) -> str:
    match = re.search(r"(20\d{2})年(\d{1,2})月(\d{1,2})日", text)
    if match:
        return f"{match.group(1)}{int(match.group(2)):02d}{int(match.group(3)):02d}"
    match = re.search(r"(20\d{6})", text)
    if match:
        return match.group(1)
    match = re.search(r"(20\d{2})[/_-](\d{1,2})[/_-](\d{1,2})", text)
    if match:
        return f"{match.group(1)}{int(match.group(2)):02d}{int(match.group(3)):02d}"
    return "00000000"


_ARCHIVE_EXT_RE = re.compile(
    r"\.(?:7z|zip|rar|tar\.gz|tgz|tar)(?:$|[?#).,;\"'])",
    re.I,
)
_ANDROID_PKG_RE = re.compile(
    r"\.(?:apk|xapk|apks|aab)(?:$|[?#).,;\"'])",
    re.I,
)
_BROWSER_PKG_RE = re.compile(
    r"\.(?:crx|xpi|nex)(?:$|[?#).,;\"'])",
    re.I,
)
_INSTALLER_EXT_RE = re.compile(
    r"\.(?:apk|xapk|apks|aab|crx|xpi|nex|exe|msi|msix|appx|"
    r"dmg|pkg|deb|rpm|ipa|cab|mmdb|dat|metadb|db)(?:$|[?#).,;\"'])",
    re.I,
)
_TOOLKIT_SKIP_HOST_RE = re.compile(
    r"7-zip\.org|sourceforge\.net/projects/sevenzip|microsoft\.com|aka\.ms|"
    r"apps\.apple\.com|itunes\.apple\.com|"
    r"(?:^|//)(?:www\.)?(?:t\.me|telegram\.(?:me|org)|youtube\.com|youtu\.be)/",
    re.I,
)
_TOOLKIT_TEXT_EXT = {
    ".bat", ".cmd", ".ps1", ".ps2", ".psm1",
    ".sh", ".bash", ".zsh", ".fish", ".command", ".vbs",
    ".txt", ".url", ".md", ".ini", ".conf", ".cfg", ".config",
    ".js", ".log", ".nfo", ".rst",
    ".yaml", ".yml", ".json", ".toml", ".xml", ".plist",
    ".list", ".sub", ".csv",
}
_TOOLKIT_CONFIG_EXT = {
    ".yaml", ".yml", ".json", ".txt", ".md",
    ".conf", ".cfg", ".list", ".sub",
    ".bat", ".cmd", ".ps1", ".ps2", ".psm1",
    ".sh", ".bash", ".zsh", ".fish", ".command", ".vbs",
}
_DISCOVER_PAGES_STATE = threading.local()


def _discover_pages_get() -> list[str]:
    return list(getattr(_DISCOVER_PAGES_STATE, "pages", []) or [])


def _discover_pages_set(pages: list[str]) -> None:
    _DISCOVER_PAGES_STATE.pages = list(pages)
_SUBLINK_BARE_STATE = threading.local()
_HASH_BY_URL: dict[str, list[tuple[str, str]]] = {}


def _bare_stash(clear: bool = False, extend: list[str] | None = None) -> list[str]:
    items = getattr(_SUBLINK_BARE_STATE, "bare", None)
    if items is None or clear:
        items = []
        _SUBLINK_BARE_STATE.bare = items
    if extend:
        items.extend(extend)
    return items


def _clean_found_url(link: str, page_url: str) -> str:
    from urllib.parse import urljoin
    link = html.unescape(str(link or "")).strip()
    if link.lower().startswith("href="):
        return ""
    if link.startswith("/"):
        link = urljoin(page_url, link)
    link = link.split("#")[0].rstrip("\\").rstrip(").,;\"']")
    if not link.startswith("http"):
        return ""
    if _TOOLKIT_SKIP_HOST_RE.search(link):
        return ""
    return link


def _collect_archive_links(text: str, page_url: str) -> list[str]:
    text = html.unescape(text or "")
    found: list[str] = []
    patterns = (
        r"\[[^\]]*\]\((https?://[^)\s]+)\)",
        r"href=[\"']([^\"']+)[\"']",
        r"https?://[^\s\"'<>]+",
    )
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.I):
            raw = match.group(1) if match.lastindex else match.group(0)
            link = _clean_found_url(raw, page_url)
            if not link:
                continue
            if (
                _ARCHIVE_EXT_RE.search(link)
                or _INSTALLER_EXT_RE.search(link)
                or re.search(r"github\.com/.+/releases(?:/|$)", link, re.I)
            ):
                found.append(link)
    return unique_ordered(found)


def _package_allowed(link: str) -> bool:
    lower = str(link or "").lower()
    return bool(
        _ARCHIVE_EXT_RE.search(lower)
        or _ANDROID_PKG_RE.search(lower)
        or _BROWSER_PKG_RE.search(lower)
        or _INSTALLER_EXT_RE.search(lower)
        or re.search(r"github\.com/.+/releases(?:/|$)", lower)
    )


def _prefer_distance(text: str, hint: Any, pos: int) -> int:
    tokens = _prefer_match_tokens(hint)
    if not tokens or pos < 0:
        return 9999
    best = 9999
    for index, token in enumerate(tokens):
        for found, _end in _prefer_spans(token, text or ""):
            best = min(best, abs(pos - found) + index * 10)
    return best


def _package_score(link: str, prefer: str = "", distance: int = 9999) -> int:
    if not _package_allowed(link):
        return 0
    return 1 + _score_sub_link(link, prefer=prefer, distance=distance)


def _rank_package_links(links: list[str], prefer: str = "", page_text: str = "") -> list[str]:
    ranked: list[tuple[int, str]] = []
    low = (page_text or "").lower()
    for link in links:
        loc = low.find(str(link).lower()[:120]) if low else -1
        dist = _prefer_distance(page_text, prefer, loc)
        score = _package_score(link, prefer, dist)
        if score > 0:
            ranked.append((score, link))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return unique_ordered([url for _, url in ranked])


def _find_local_package(name: str) -> Path | None:
    raw = str(name or "").strip().strip("\"'")
    if not raw or re.match(r"https?://", raw, re.I):
        return None
    path = Path(raw).expanduser()
    if path.is_file():
        return path.resolve()
    filename = path.name
    if not filename:
        return None
    seen: set[str] = set()
    for base in _path_search_bases():
        for folder in (base, base / "output", base / "history"):
            key = str(folder)
            if key in seen:
                continue
            seen.add(key)
            candidate = folder / filename
            if candidate.is_file():
                return candidate.resolve()
    return None


def _toolkit_kind(url: str) -> str:
    if _find_local_package(url):
        return "local"
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    path = parsed.path.lower()
    if "chromewebstore.google.com" in host or "chrome.google.com" in host:
        return "chrome"
    if "microsoftedge.microsoft.com" in host:
        return "edge"
    if "addons.mozilla.org" in host:
        return "firefox"
    gh = re.search(r"github\.com/([^/]+)/([^/]+)(/.*)?$", url, re.I)
    if gh:
        extra = (gh.group(3) or "").lower()
        if "/releases/download/" not in extra:
            if extra in {"", "/", "/releases", "/releases/"}:
                return "release"
            if extra.startswith("/releases"):
                return "release"
    return "probe"


def _payload_is_binary(sample: bytes, content_type: str) -> bool:
    ct = (content_type or "").lower()
    head = sample.lstrip()[:256].lower()
    if any(token in ct for token in ("text/", "html", "xml", "json", "javascript")):
        return False
    if head.startswith((b"<!doctype", b"<html", b"<?xml", b"<rss", b"<feed", b"{", b"[")):
        return False
    if sample.startswith((b"PK\x03\x04", b"7z\xbc\xaf", b"Rar!", b"Cr24", b"\x1f\x8b")):
        return True
    if "octet-stream" in ct or "zip" in ct or "7z" in ct or "compressed" in ct:
        return True
    if b"\x00" in sample[:512]:
        return True
    return False


def _probe_payload(url: str) -> str:
    session = requests.Session()
    session.trust_env = False
    session.verify = False
    proxy_tries = [PROXIES, {}] if PROXIES else [{}]
    for proxies in proxy_tries:
        try:
            with session.get(
                url,
                headers={"User-Agent": resolve_ua("Chrome")},
                timeout=SOURCE_TIMEOUT,
                stream=True,
                verify=False,
                proxies=proxies,
            ) as response:
                response.raise_for_status()
                sample = next(response.iter_content(chunk_size=4096), b"") or b""
                if _payload_is_binary(sample, response.headers.get("Content-Type", "")):
                    return "direct"
                return "page"
        except Exception:
            continue
    return "page"


def _chrome_ext_id(url: str) -> str:
    match = re.search(
        r"(?:chromewebstore\.google\.com|chrome\.google\.com/webstore)/detail(?:/[^/]+)?/([a-p]{32})",
        url,
        re.I,
    )
    return match.group(1) if match else ""


def _edge_ext_id(url: str) -> str:
    match = re.search(r"microsoftedge\.microsoft\.com/addons/detail(?:/[^/]+)?/([a-z0-9]+)", url, re.I)
    return match.group(1) if match else ""


def _firefox_slug(url: str) -> str:
    match = re.search(r"addons\.mozilla\.org/[^/]+/firefox/addon/([^/?#]+)", url, re.I)
    return unquote(match.group(1)).strip("/") if match else ""


def _store_extension_filename(page_url: str) -> str:
    text = unquote(str(page_url or "").strip())
    chrome = re.search(
        r"(?:chromewebstore\.google\.com|chrome\.google\.com/webstore)/detail/([^/]+)/([a-p]{32})",
        text,
        re.I,
    )
    if chrome:
        slug = re.sub(r"[^\w.-]+", "-", chrome.group(1), flags=re.A).strip("-._")
        return f"{slug or chrome.group(2)}.crx"
    edge = re.search(
        r"microsoftedge\.microsoft\.com/addons/detail/([^/]+)/([a-z0-9]+)",
        text,
        re.I,
    )
    if edge:
        slug = re.sub(r"[^\w.-]+", "-", unquote(edge.group(1)), flags=re.A).strip("-._")
        return f"{slug or edge.group(2)}.crx"
    slug = _firefox_slug(text)
    if slug:
        safe = re.sub(r"[^\w.-]+", "-", slug, flags=re.A).strip("-._")
        return f"{safe}.xpi"
    return ""


def _store_package_urls(kind: str, page_url: str) -> list[str]:
    if kind == "chrome":
        ext_id = _chrome_ext_id(page_url)
        if not ext_id:
            return []
        return [
            (
                "https://clients2.google.com/service/update2/crx"
                "?response=redirect&prodversion=131.0.6778.0"
                f"&acceptformat=crx2,crx3&x=id%3d{ext_id}%26uc"
            )
        ]
    if kind == "edge":
        ext_id = _edge_ext_id(page_url)
        if not ext_id:
            return []
        return [
            (
                "https://edge.microsoft.com/extensionwebstorebase/v1/crx"
                f"?response=redirect&x=id%3d{ext_id}%26installsource%3dondemand%26uc"
            )
        ]
    if kind == "firefox":
        slug = _firefox_slug(page_url)
        if not slug:
            return []
        return [
            f"https://addons.mozilla.org/firefox/downloads/latest/{slug}/addon-{slug}-latest.xpi",
            f"https://addons.mozilla.org/firefox/downloads/file/latest/{slug}.xpi",
        ]
    return []



def _prefer_strong_asset(url: str, prefer: Any) -> bool:
    tokens = _prefer_match_tokens(prefer)
    if not tokens:
        return True
    blob = unquote(str(url or "")).lower()
    named = [tok for tok in tokens if "." in tok]
    if named:
        return any(_prefer_spans(tok, blob) for tok in named)
    hits = sum(1 for tok in tokens if _prefer_spans(tok, blob))
    return hits >= min(2, len(tokens))


def _github_tag_source_asset(url: str, name: str, tag: str) -> bool:
    lower = str(url or "").lower()
    if "/archive/refs/" in lower:
        return True
    base = unquote(str(name or "")).split("?")[0].lower()
    tag_l = str(tag or "").lower()
    compact = tag_l[1:] if tag_l.startswith("v") else tag_l
    return base in {
        f"{tag_l}.zip",
        f"{tag_l}.tar.gz",
        f"{tag_l}.tgz",
        f"v{compact}.zip",
        f"v{compact}.tar.gz",
        f"{compact}.zip",
        f"{compact}.tar.gz",
    }


_RELEASE_SPLIT: dict[str, tuple[list[str], list[str]]] = {}


def _expand_github_release_assets(
    page_url: str,
    prefer: str = "",
    verify_hash: bool = False,
    asset_kind: str = "release",
) -> list[str]:
    cached = _RELEASE_SPLIT.get(page_url)
    if cached is not None:
        official_urls, source_urls = cached
        return source_urls if asset_kind == "sourcecode" else official_urls
    match = re.search(r"github\.com/([^/]+)/([^/]+)", page_url, re.I)
    if not match:
        return []
    owner, repo = match.group(1), match.group(2)
    token = prefer
    list_url = f"https://github.com/{owner}/{repo}/releases"
    listing = ""
    try:
        listing = fetch_text(list_url)
        print(f"[INFO] toolkit try release | url={list_url}")
    except Exception:
        listing = ""
    tags: list[tuple[int, str]] = []
    seen_tags: set[str] = set()
    tag_match = re.search(r"/releases/tag/([^/?#\"']+)", page_url, re.I)
    if tag_match:
        tag = unquote(tag_match.group(1))
        tags.append((_score_sub_link(tag, prefer=token, distance=0), tag))
        seen_tags.add(tag)
    for found in re.finditer(r"/releases/tag/([^/?#\"']+)", listing, re.I):
        tag = unquote(found.group(1))
        if tag in seen_tags:
            continue
        seen_tags.add(tag)
        dist = _prefer_distance(listing, token, found.start())
        tags.append((_score_sub_link(tag, prefer=token, distance=dist), tag))
    if "latest" not in seen_tags:
        tags.append((15000, "latest"))
    tags.sort(key=lambda item: item[0], reverse=True)
    ranked: list[tuple[int, str]] = []
    source_ranked: list[tuple[int, str]] = []
    seen: set[str] = set()
    checksum_links: list[str] = []
    prefer_on = bool(_prefer_tokens(token))
    for _, tag in tags:
        asset_page = f"https://github.com/{owner}/{repo}/releases/expanded_assets/{tag}"
        try:
            body = fetch_text(asset_page)
        except Exception:
            continue
        print(f"[INFO] toolkit try release | url={asset_page}")
        page_digests = _parse_page_hashes(body)
        for link in _collect_archive_links(body, asset_page):
            lower = link.lower()
            name = unquote(link.rstrip("/").rsplit("/", 1)[-1]).lower()
            source_hit = _github_tag_source_asset(link, name, tag)
            if "/releases/download/" not in lower and "/archive/refs/" not in lower:
                continue
            if "/releases/download/" not in lower and not source_hit:
                continue
            if source_hit and not prefer_on:
                continue
            if not (
                _ARCHIVE_EXT_RE.search(link)
                or _INSTALLER_EXT_RE.search(link)
                or re.search(r"\.(?:gz|md5|sha1|sha256|sha256sum|sha512|sha512sum)(?:$|[?#])", lower)
            ):
                continue
            if link in seen:
                continue
            seen.add(link)
            if re.search(r"\.(?:md5|sha1|sha256|sha256sum|sha512|sha512sum)$", lower) or lower.endswith("checksums.txt"):
                checksum_links.append(link)
                continue
            digest = page_digests.get(name) or []
            if digest:
                _HASH_BY_URL[link] = list(digest)
            loc = body.lower().find(lower[:120])
            dist = _prefer_distance(body, token, loc)
            item = (_score_sub_link(link, prefer=token, distance=dist), link)
            if source_hit:
                source_ranked.append(item)
            else:
                ranked.append(item)
        if ranked or source_ranked:
            break
    official = sorted(ranked, key=lambda item: item[0], reverse=True)
    source = sorted(source_ranked, key=lambda item: item[0], reverse=True)
    official_urls = unique_ordered([url for _, url in official])
    source_urls = unique_ordered([url for _, url in source]) if prefer_on else []
    _RELEASE_SPLIT[page_url] = (official_urls, source_urls)
    urls = source_urls if asset_kind == "sourcecode" else official_urls
    global _LAST_CHECKSUM_LINKS
    _LAST_CHECKSUM_LINKS = list(checksum_links)
    if checksum_links:
        threading.Thread(
            target=_prefetch_checksum_pages,
            args=(list(checksum_links),),
            name="prefetch-hash",
            daemon=True,
        ).start()
    return urls


def _toolkit_fetch_package(
    page_url: str,
    dest_dir: Path,
    prefer: Any = "",
    verify_hash: bool = False,
) -> Path | None:
    assets = _collect_toolkit_candidates(
        page_url,
        prefer=prefer,
        verify_hash=verify_hash,
    )
    for url in assets:
        archive = _download_archive(
            url,
            dest_dir,
            expected_hashes=None,
            save_as=_store_extension_filename(page_url),
        )
        if archive is None:
            continue
        if not verify_hash:
            return archive
        if _confirm_downloaded_hash(archive):
            return archive
        archive.unlink(missing_ok=True)
    return None


def _toolkit_download_name(url: str, headers: Any = None, head: bytes = b"") -> str:
    from urllib.parse import urlparse, unquote

    headers = headers or {}
    disp = str(headers.get("Content-Disposition") or headers.get("content-disposition") or "")
    match = re.search(r"filename\*?=(?:UTF-8''?)?\"?([^ \";]+)", disp, re.I)
    if match:
        name = Path(unquote(match.group(1).strip().strip("\"'"))).name
        if name:
            return name
    path_name = unquote(Path(urlparse(str(url or "")).path).name)
    if path_name and (
        _ARCHIVE_EXT_RE.search(path_name)
        or _INSTALLER_EXT_RE.search(path_name)
        or re.search(r"\.(?:gz|bin)$", path_name, re.I)
    ):
        return path_name
    blob = unquote(str(url or ""))
    ext_id = re.search(r"(?:^|[?&x=]|id=)([a-p]{32})(?:$|&|%)", blob, re.I)
    if not ext_id:
        ext_id = re.search(r"([a-p]{32})", blob, re.I)
    if ext_id and ("chrome" in blob.lower() or "crx" in blob.lower() or (head[:4] == b"Cr24")):
        return f"{ext_id.group(1).lower()}.crx"
    if head.startswith(b"Cr24"):
        return "extension.crx"
    if head.startswith(b"PK\x03\x04"):
        return "package.zip"
    if head.startswith(b"7z\xbc\xaf"):
        return "package.7z"
    return path_name or "toolkit.bin"


def _download_archive(
    url: str,
    dest_dir: Path,
    expected_hashes: list[tuple[str, str]] | None = None,
    save_as: str = "",
) -> Path | None:
    from urllib.parse import urlparse, unquote
    with _FILE_CACHE_LOCK:
        cached = _FILE_CACHE.get(url)
        if cached is None and save_as:
            cached = _FILE_CACHE.get(Path(str(save_as).strip()).name)
        if cached is None:
            hint_name = _toolkit_download_name(url)
            if hint_name:
                cached = _FILE_CACHE.get(hint_name)
    if cached is not None and cached.is_file() and cached.stat().st_size > 0:
        print(f"[INFO] toolkit try download | url={url}")
        with _FILE_CACHE_LOCK:
            elapsed = _FILE_CACHE_TIME.get(url)
            if elapsed is None:
                elapsed = _FILE_CACHE_TIME.get(cached.name)
        extra = f" | time={elapsed:.1f}s" if elapsed is not None else ""
        print(f"[OK] toolkit downloaded | file={cached.name} | size={format_size(cached.stat().st_size)}{extra}")
        return cached
    local = _find_local_package(url)
    if local is None and _debug_only:
        name_hint = Path(str(save_as).strip()).name if str(save_as or "").strip() else _toolkit_download_name(url)
        local = _find_local_package(name_hint)
    if local is not None:
        print(f"[OK] toolkit using local | file={local} | size={format_size(local.stat().st_size)}")
        if expected_hashes:
            try:
                verify_file_hashes(local, expected_hashes, label=local.name)
            except Exception:
                return None
        return local
    name = Path(str(save_as).strip()).name if str(save_as or "").strip() else _toolkit_download_name(url)
    dest = dest_dir / name
    quiet = _prefetch_quiet()
    owner = False
    inflight: threading.Event | None = None
    with _DL_INFLIGHT_LOCK:
        inflight = _DL_INFLIGHT.get(url)
        if inflight is None:
            inflight = threading.Event()
            _DL_INFLIGHT[url] = inflight
            owner = True
    if not owner:
        print(f"[INFO] toolkit try download | url={url}")
        limit = None if quiet else _arm_download_front(url)
        wait_s = None if limit is None else max(0.1, limit - time.time())
        if not inflight.wait(timeout=wait_s):
            _note_debug("download exceeded 120s", where="toolkit-try", url=url)
            return None
        with _FILE_CACHE_LOCK:
            cached = _FILE_CACHE.get(url) or _FILE_CACHE.get(Path(str(save_as).strip()).name if save_as else "")
        if cached is not None and cached.is_file() and cached.stat().st_size > 0:
            with _FILE_CACHE_LOCK:
                elapsed = _FILE_CACHE_TIME.get(url)
                if elapsed is None:
                    elapsed = _FILE_CACHE_TIME.get(cached.name)
            extra = f" | time={elapsed:.1f}s" if elapsed is not None else ""
            print(f"[OK] toolkit downloaded | file={cached.name} | size={format_size(cached.stat().st_size)}{extra}")
            return cached
        return None
    print(f"[INFO] toolkit try download | url={url}")
    if not quiet:
        _arm_download_front(url)
    try:
        while True:
          if _download_front_hit(url):
            _note_debug("download exceeded 120s", where="toolkit-try", url=url)
            dest.unlink(missing_ok=True)
            return None
          try:
            session = requests.Session()
            session.trust_env = False
            session.verify = False
            written = 0
            with session.get(
                url,
                headers={"User-Agent": resolve_ua("Chrome")},
                timeout=(8, None if quiet else 120),
                stream=True,
                verify=False,
                proxies=PROXIES,
            ) as response:
                response.raise_for_status()
                written = 0
                total = int(response.headers.get("Content-Length") or 0)
                started = time.time()
                last_progress = 0.0
                os.makedirs(str(dest_dir), exist_ok=True)
                part = dest.with_name(dest.name + ".part")
                with part.open("wb") as handle:
                    with _busy(f"download | file={dest.name} | url={url}"):
                        for chunk in response.iter_content(chunk_size=1024 * 256):
                            if not chunk:
                                continue
                            handle.write(chunk)
                            written += len(chunk)
                            elapsed = time.time() - started
                            if elapsed >= last_progress + 60:
                                extra = f"/{format_size(total)}" if total else ""
                                print(
                                    f"[INFO] toolkit download | file={dest.name} "
                                    f"| size={format_size(written)}{extra} | time={elapsed:.0f}s"
                                )
                                last_progress = elapsed
                            if _download_front_hit(url):
                                raise RuntimeError("download exceeded 120s")
                final_url = str(response.url or url)
                resp_headers = dict(response.headers)
            if total and written < total:
                raise RuntimeError(f"incomplete download {written}/{total}")
            hint = Path(str(save_as).strip()).name if str(save_as or "").strip() else _toolkit_download_name(
                final_url,
                headers=resp_headers,
                head=part.read_bytes()[:8] if part.exists() else b"",
            )
            if hint and hint != dest.name:
                dest = dest.with_name(hint)
            if dest.exists():
                dest.unlink()
            part.replace(dest)
            elapsed = time.time() - started
            print(f"[OK] toolkit downloaded | file={dest.name} | size={format_size(written)} | time={elapsed:.1f}s")
            try:
                os.makedirs(str(_PREFETCH_DIR), exist_ok=True)
                stored = _PREFETCH_DIR / dest.name
                if stored.resolve() != dest.resolve():
                    shutil.copy2(dest, stored)
                with _FILE_CACHE_LOCK:
                    _FILE_CACHE[url] = stored
                    _FILE_CACHE[stored.name] = stored
                    _FILE_CACHE_TIME[url] = elapsed
                    _FILE_CACHE_TIME[stored.name] = elapsed
                    _FILE_CACHE_TIME[dest.name] = elapsed
            except Exception:
                pass
            if expected_hashes:
                try:
                    verify_file_hashes(dest, expected_hashes, label=dest.name)
                except Exception:
                    dest.unlink(missing_ok=True)
                    return None
            return dest
          except Exception as exc:
            reason = format_reason(exc)
            dest.unlink(missing_ok=True)
            with _DL_INFLIGHT_LOCK:
                retry_n = _DL_RETRY_COUNT.get(url, 0) + 1
                _DL_RETRY_COUNT[url] = retry_n
                snap = _DL_FRONT_RETRY0.get(url)
                front = url in _DL_FRONT_DEADLINE
            after = 0 if snap is None else retry_n - snap
            if front and after > 2:
                _note_debug(reason, where="toolkit-try", url=url)
                return None
            _note_debug(f"retry | count={retry_n} | reason={reason}", where="toolkit-try", url=url)
            if front and after >= 2:
                return None
            if _download_front_hit(url):
                return None
            wait_s = 2.0
            with _DL_INFLIGHT_LOCK:
                limit = _DL_FRONT_DEADLINE.get(url)
            if limit is not None:
                wait_s = min(2.0, max(0.0, limit - time.time()))
                if wait_s <= 0:
                    return None
            time.sleep(wait_s)
    finally:
        if owner and inflight is not None:
            inflight.set()
            with _DL_INFLIGHT_LOCK:
                _DL_INFLIGHT.pop(url, None)
                _DL_FRONT_DEADLINE.pop(url, None)


def _unwrap_crx(archive: Path) -> Path:
    data = archive.read_bytes()
    marker = data.find(b"PK\x03\x04")
    if marker <= 0:
        return archive
    dest = archive.with_name(archive.stem + ".zip")
    dest.write_bytes(data[marker:])
    return dest


_NESTED_PKG_SUFFIX = {".apk", ".xapk", ".apks", ".aab", ".xpi", ".crx"}
# Runtime / asset files that never hold APK config keys or subscribe URLs.
_APK_SKIP_SO = {
    "libflutter.so",
    "libgojni.so",
    "libhysteria2.so",
    "libhev-socks5-tunnel.so",
    "libtun2socks.so",
    "libmmkv.so",
    "libverificationlib.so",
    "libdatastore_shared_counter.so",
    "libimage_processing_util_jni.so",
    "libsurface_util_jni.so",
}


def _looks_like_zip(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            return handle.read(4) == b"PK\x03\x04"
    except Exception:
        return False


def _is_nested_package(path: Path) -> bool:
    if not path.is_file():
        return False
    suffix = path.suffix.lower()
    if path.stat().st_size < 256 * 1024:
        return False
    if suffix in _NESTED_PKG_SUFFIX:
        return _looks_like_zip(path) or suffix in {".apk", ".xapk", ".apks", ".aab"}
    if suffix not in {"", ".zip", ".bin"}:
        return False
    if not _looks_like_zip(path):
        return False
    try:
        with zipfile.ZipFile(path) as zf:
            names = [item.filename.lower() for item in zf.infolist()[:80]]
    except Exception:
        return False
    return any(
        name.endswith("androidmanifest.xml")
        or name.endswith("libapp.so")
        or "/libapp.so" in name
        or name.endswith("classes.dex")
        or name.endswith(".apk")
        for name in names
    )


def _nested_apk_paths(dest_dir: Path) -> list[Path]:
    found: list[Path] = []
    nested_root = dest_dir / "_nested"
    for path in dest_dir.rglob("*"):
        if nested_root in path.parents or path == nested_root:
            continue
        if not _is_nested_package(path):
            continue
        found.append(path)
    found.sort(key=lambda item: (item.stat().st_size, item.name.lower()), reverse=True)
    return found


def _extract_nested_packages(dest_dir: Path, depth: int = 0) -> list[str]:
    if depth >= 3:
        return []
    unpacked: list[str] = []
    nested_root = dest_dir / "_nested"
    for path in _nested_apk_paths(dest_dir):
        target = nested_root / f"{depth}-{path.stem}"
        if target.exists():
            continue
        target.mkdir(parents=True, exist_ok=True)
        if not _extract_archive(path, target):
            shutil.rmtree(target, ignore_errors=True)
            continue
        unpacked.append(path.name)
        unpacked.extend(_extract_nested_packages(target, depth + 1))
        try:
            path.unlink()
        except Exception:
            pass
    return unpacked


def _zip_member_keep(filename: str, size: int, apk_mode: bool = False) -> bool:
    low = filename.replace("\\", "/").lower()
    base = low.rsplit("/", 1)[-1]
    if base in _APK_SKIP_SO:
        return False
    if base.endswith(".so") and "libapp" not in base:
        return False
    if base.endswith(".dex") or "libapp" in base:
        return True
    suffix = Path(base).suffix
    if suffix in _NESTED_PKG_SUFFIX and size >= 256 * 1024:
        if base.startswith("config.") and "arm64" not in base:
            return False
        return True
    if apk_mode:
        return False
    if suffix in _TOOLKIT_TEXT_EXT:
        return True
    return False


def _prune_extracted(dest_dir: Path, apk_mode: bool) -> None:
    for path in sorted(dest_dir.rglob("*"), reverse=True):
        if path.is_file():
            rel = path.relative_to(dest_dir).as_posix()
            try:
                size = path.stat().st_size
            except Exception:
                size = 0
            if _zip_member_keep(rel, size, apk_mode):
                continue
            try:
                path.unlink()
            except Exception:
                pass
            continue
        if path.is_dir():
            try:
                next(path.iterdir())
            except StopIteration:
                try:
                    path.rmdir()
                except Exception:
                    pass
            except Exception:
                pass


def _dir_entry_counts(root: Path) -> tuple[int, int]:
    files = 0
    dirs = 0
    try:
        for path in root.rglob("*"):
            if path.is_dir():
                dirs += 1
            elif path.is_file():
                files += 1
    except Exception:
        pass
    return files, dirs


def _extract_archive(archive: Path, dest_dir: Path) -> bool:
    label = archive.name
    name = archive.name.lower()
    tool = ""
    apk_mode = name.endswith((".apk", ".xapk", ".apks", ".aab"))
    try:
        head = b""
        try:
            head = archive.read_bytes()[:4]
        except Exception:
            head = b""
        if name.endswith(".crx") or head == b"Cr24":
            archive = _unwrap_crx(archive)
            name = archive.name.lower()
            if not label.lower().endswith(".crx"):
                label = Path(label).stem + ".crx"
        if name.endswith((".zip", ".apk", ".xapk", ".apks", ".xpi", ".crx")):
            import zipfile
            with zipfile.ZipFile(archive) as zf:
                apk_mode = name.endswith((".apk", ".xapk", ".apks", ".aab"))
                zf.extractall(dest_dir)
            tool = "zipfile"
        elif name.endswith(".tar") or name.endswith(".tar.gz") or name.endswith(".tgz"):
            import tarfile
            with tarfile.open(archive) as tf:
                tf.extractall(dest_dir)
            tool = "tarfile"
        elif name.endswith(".7z"):
            seven = _have_7z_tool()
            if seven:
                result = subprocess.run(
                    [seven, "x", str(archive), f"-o{dest_dir}", "-y"],
                    capture_output=True,
                    text=True,
                )
                if result.returncode != 0:
                    raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "7z failed")
                tool = Path(seven).name
            else:
                try:
                    import py7zr
                except ImportError as exc:
                    print(f"[WARN] toolkit py7zr missing | reason={format_reason(exc)}")
                    return False
                with py7zr.SevenZipFile(archive, "r") as zf:
                    zf.extractall(path=dest_dir)
                tool = "py7zr"
        elif name.endswith(".rar"):
            seven = _have_7z_tool()
            if seven:
                result = subprocess.run(
                    [seven, "x", str(archive), f"-o{dest_dir}", "-y"],
                    capture_output=True,
                    text=True,
                )
                if result.returncode == 0:
                    tool = Path(seven).name
            if not tool:
                unrar = _which_any("unrar", "unar", "rar")
                if unrar:
                    result = subprocess.run(
                        [unrar, "x", "-o+", str(archive), str(dest_dir) + "/"],
                        capture_output=True,
                        text=True,
                    )
                    if result.returncode == 0:
                        tool = Path(unrar).name
            if not tool:
                try:
                    import rarfile
                except ImportError as exc:
                    print(f"[WARN] toolkit rarfile missing | reason={format_reason(exc)}")
                    return False
                with rarfile.RarFile(archive) as rf:
                    rf.extractall(dest_dir)
                tool = "rarfile"
        else:
            seven = _have_7z_tool()
            if seven:
                result = subprocess.run(
                    [seven, "x", str(archive), f"-o{dest_dir}", "-y"],
                    capture_output=True,
                    text=True,
                )
                if result.returncode == 0:
                    tool = Path(seven).name
            if not tool:
                print(f"[WARN] toolkit unsupported archive | file={archive.name}")
                return False
    except Exception as exc:
        print(f"[WARN] toolkit extract failed | reason={format_reason(exc)} | archive={label}")
        return False
    files, dirs = _dir_entry_counts(dest_dir)
    print(
        f"[OK] toolkit extracted | archive={label} | tool={tool} "
        f"| files={files} | dirs={dirs}"
    )
    if apk_mode:
        _prune_extracted(dest_dir, True)
    return True


def _toolkit_iter_packages(
    page_url: str,
    prefer: str = "",
    work: Path | None = None,
    limit: int | None = None,
    verify_hash: bool = False,
):
    page_url = str(page_url or "").strip()
    archives = unique_ordered(
        _collect_toolkit_candidates(page_url, prefer=prefer, verify_hash=verify_hash)
    )
    if limit is not None:
        archives = archives[:limit]
    if not archives:
        return
    own_work = work is None
    root = work or Path(tempfile.mkdtemp(prefix="toolkit-"))
    try:
        for index, archive_url in enumerate(archives):
            archive = _download_archive(
                archive_url,
                root,
                expected_hashes=None,
                save_as=_store_extension_filename(page_url),
            )
            if not archive:
                continue
            with _FILE_CACHE_LOCK:
                reused = _FILE_CACHE.get(f"unpack:{archive.name}")
            if isinstance(reused, Path) and reused.is_dir() and any(reused.iterdir()):
                yield archive, reused, archive_url
                continue
            if verify_hash and not _confirm_downloaded_hash(archive):
                archive.unlink(missing_ok=True)
                continue
            unpack = root / f"unpack-{index}"
            os.makedirs(str(unpack), exist_ok=True)
            if not _extract_archive(archive, unpack):
                continue
            with _FILE_CACHE_LOCK:
                _FILE_CACHE[f"unpack:{archive.name}"] = unpack
            nested = _extract_nested_packages(unpack)
            if nested:
                print(f"[OK] toolkit nested unpacked | count={len(nested)}")
            yield archive, unpack, archive_url
    finally:
        if own_work:
            shutil.rmtree(root, ignore_errors=True)


def _name_matches_exts(name: str, allowed: set[str]) -> bool:
    low = str(name or "").lower()
    for ext in sorted(allowed, key=len, reverse=True):
        start = 0
        while True:
            idx = low.find(ext, start)
            if idx < 0:
                break
            end = idx + len(ext)
            if end == len(low) or not low[end].isalnum():
                return True
            start = idx + 1
    return False


def _resource_snap() -> tuple[int, float, int]:
    cores = os.cpu_count() or 2
    load = 0.0
    try:
        load = float(os.getloadavg()[0])
    except Exception:
        pass
    avail_mb = 0
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("MemAvailable:"):
                avail_mb = int(line.split()[1]) // 1024
                break
    except Exception:
        pass
    return cores, load, avail_mb


def _adapt_workers(kind: str, wanted: int) -> int:
    cores, load, avail_mb = _resource_snap()
    want = max(1, int(wanted or 1))
    idle = max(0.0, cores - load)
    if kind == "cpu":
        cap = max(1, int(cores + idle))
        if load > cores * 0.85:
            cap = max(1, cores - 1)
        if avail_mb and avail_mb < 400:
            cap = 1
        return max(1, min(want, cap))
    cap = max(12, int(cores * 12 + idle * 6))
    if load > cores * 1.05:
        cap = max(8, cap // 2)
    if avail_mb and avail_mb < 350:
        cap = min(cap, 8)
    elif avail_mb and avail_mb < 800:
        cap = min(cap, 24)
    return max(1, min(want, cap, 80))


def _scan_worker_count(nfiles: int) -> int:
    return _adapt_workers("cpu", min(_FILE_SCAN_WORKERS, max(1, nfiles)))


def _file_looks_text(path: Path) -> bool:
    try:
        chunk = path.read_bytes()[:8192]
    except Exception:
        return False
    if not chunk:
        return True
    if b"\x00" in chunk:
        return False
    sample = chunk.decode("utf-8", errors="replace")
    bad = sample.count("\ufffd")
    printable = sum(ch.isprintable() or ch.isspace() for ch in sample)
    if bad / max(len(sample), 1) > 0.12:
        return False
    return printable / max(len(sample), 1) >= 0.85


def _toolkit_urls_from_text(text: str) -> list[str]:
    found: list[str] = []
    url_re = re.compile(r"https?://[^\s\"'<>]+", re.I)
    for raw in url_re.findall(text):
        link = raw.rstrip("\\").rstrip(").,;]")
        if not link.startswith("http"):
            continue
        if _TOOLKIT_SKIP_HOST_RE.search(link):
            continue
        if _ARCHIVE_EXT_RE.search(link):
            continue
        try:
            parsed = urlparse(link)
        except ValueError:
            continue
        host = parsed.netloc.lower()
        path_text = parsed.path.lower()
        if host in {"github.com", "www.github.com"} and "/raw/" not in path_text:
            continue
        if re.search(
            r"\.(?:html?|png|jpe?g|gif|svg|webp|js|css|exe|dmg|apk|msi|iso|md)(?:$|[?#])",
            link,
            re.I,
        ):
            continue
        if re.search(r"\.(?:yaml|yml|json|txt)(?:$|[?#])", link, re.I):
            found.append(link)
            continue
        if "raw.githubusercontent.com" in host or "/raw/" in path_text:
            found.append(link)
    return found


def _toolkit_urls_from_file(path: Path) -> list[str]:
    urls, _nodes = _toolkit_scan_file(path)
    return urls


def _toolkit_nodes_from_file(path: Path) -> list[dict[str, Any]]:
    _urls, nodes = _toolkit_scan_file(path)
    return nodes


def _toolkit_scan_file(path: Path) -> tuple[list[str], list[dict[str, Any]]]:
    try:
        blob = path.read_bytes()
    except Exception:
        return [], []
    if b"\x00" in blob[:8192]:
        return [], []
    sample = blob[:8192].decode("utf-8", errors="replace")
    bad = sample.count("\ufffd")
    printable = sum(ch.isprintable() or ch.isspace() for ch in sample)
    if sample and (bad / max(len(sample), 1) > 0.12 or printable / max(len(sample), 1) < 0.85):
        return [], []
    text = blob.decode("utf-8", errors="ignore")
    urls = _toolkit_urls_from_text(text) if _name_matches_exts(path.name, _TOOLKIT_TEXT_EXT) else []
    return urls, extract_proxies(text)


def _collect_toolkit_tree(root: Path) -> tuple[list[str], list[dict[str, Any]]]:
    files = [path for path in root.rglob("*") if path.is_file()]
    urls: list[str] = []
    embedded: list[dict[str, Any]] = []
    global _SCAN_BUSY
    if files:
        with _SCAN_BUSY_LOCK:
            _SCAN_BUSY += 1
        try:
            workers = max(1, min(32, os.cpu_count() or 2))
            started = time.time()
            pool = start_parse_pool()
            try:
                if pool is None:
                    raise RuntimeError("scan pool unavailable")
                for piece_urls, piece_nodes in pool.map(_toolkit_scan_file, files):
                    urls.extend(piece_urls)
                    embedded.extend(piece_nodes)
            except Exception:
                with ThreadPoolExecutor(max_workers=workers) as fallback:
                    for piece_urls, piece_nodes in fallback.map(_toolkit_scan_file, files):
                        urls.extend(piece_urls)
                        embedded.extend(piece_nodes)
            _SCAN_ELAPSED.append(time.time() - started)
        finally:
            with _SCAN_BUSY_LOCK:
                _SCAN_BUSY = max(0, _SCAN_BUSY - 1)
    return unique_ordered(urls), embedded


def _collect_toolkit_sub_urls(root: Path) -> list[str]:
    urls, _embedded = _collect_toolkit_tree(root)
    return urls


def _collect_toolkit_embedded_proxies(root: Path) -> list[dict[str, Any]]:
    _urls, embedded = _collect_toolkit_tree(root)
    return embedded


def _toolkit_collect_payload(root: Path, archive_name: str = "") -> tuple[list[str], list[dict[str, Any]]]:
    urls, embedded = _collect_toolkit_tree(root)
    tag = f" archive={archive_name}" if archive_name else ""
    scan = f" | scan={_SCAN_ELAPSED[-1]:.1f}s" if _SCAN_ELAPSED else ""
    if urls or embedded:
        print(
            f"[OK] toolkit discovered | subs={len(urls)} "
            f"| embedded={len(embedded)}{scan}{(' |' + tag) if tag else ''}"
        )
    return urls, embedded


def _unwrap_proxy_url(url: str) -> str:
    raw = str(url).split("?", 1)[0]
    match = re.match(
        r"https?://(?:ghfast\.top|ghproxy\.[^/]+|mirror\.ghproxy\.com)/+(https?://.+)$",
        raw,
        re.I,
    )
    return match.group(1) if match else raw


def _url_tokens(url: str) -> list[str]:
    raw = _unwrap_proxy_url(url)
    parsed = urlparse(raw)
    host = (parsed.netloc or "").lower()
    parts = [p for p in parsed.path.split("/") if p]
    if ("jsdelivr.net" in host or "onmicrosoft." in host) and len(parts) >= 3 and parts[0].lower() == "gh":
        user = parts[1]
        repo_ref = parts[2]
        if "@" in repo_ref:
            repo, ref = repo_ref.split("@", 1)
        else:
            repo, ref = repo_ref, "main"
        return ["github", user, repo, ref, *parts[3:]]
    if host == "raw.githubusercontent.com" and len(parts) >= 3:
        user, repo, *rest = parts
        if len(rest) >= 3 and rest[0] == "refs" and rest[1] == "heads":
            ref, rest = rest[2], rest[3:]
        else:
            ref, rest = rest[0], rest[1:]
        return ["github", user, repo, ref, *rest]
    if host == "github.com" and len(parts) >= 4 and parts[2] == "raw":
        user, repo = parts[0], parts[1]
        rest = parts[3:]
        if len(rest) >= 3 and rest[0] == "refs" and rest[1] == "heads":
            ref, rest = rest[2], rest[3:]
        else:
            ref, rest = (rest[0] if rest else "main"), rest[1:]
        return ["github", user, repo, ref, *rest]
    if "gitlab." in host or host.endswith("gitlab.com"):
        flat: list[str] = []
        index = 0
        while index < len(parts):
            if parts[index] == "-" and index + 1 < len(parts) and parts[index + 1] == "raw":
                index += 2
                continue
            flat.append(parts[index])
            index += 1
        return [host, *flat]
    return [host, *parts]


def _url_filename(url: str) -> str:
    parts = _url_tokens(url)
    return parts[-1].lower() if parts else ""


def _url_group_key(url: str) -> str:
    name = _url_filename(url)
    return re.sub(r"\d+", "#", name) if name else urlparse(_unwrap_proxy_url(url)).netloc.lower()


def _aggregate_urls(urls: list[str]) -> str:
    items = unique_ordered([str(item).split("?", 1)[0] for item in urls if item])
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    rows = [_url_tokens(item) for item in items]
    prefix: list[str] = []
    for column in zip(*rows):
        unique = list(dict.fromkeys(column))
        if len(unique) != 1:
            break
        prefix.append(unique[0])
    suffix: list[str] = []
    mids = [row[len(prefix):] for row in rows]
    while mids and all(item and item[-1] == mids[0][-1] for item in mids):
        suffix.insert(0, mids[0][-1])
        for item in mids:
            item.pop()
    def _finish(parts: list[str]) -> str:
        rendered = [item for item in parts if item]
        if rendered and rendered[0] == "github":
            hosts = unique_ordered(
                [urlparse(_unwrap_proxy_url(item)).netloc for item in items]
            )
            rendered[0] = hosts[0] if len(hosts) == 1 else "{" + "|".join(hosts) + "}"
        return "https://" + "/".join(rendered)

    if mids and all(len(item) == len(mids[0]) and item for item in mids):
        rendered = list(prefix)
        for index in range(len(mids[0])):
            unique = list(dict.fromkeys(item[index] for item in mids))
            rendered.append(unique[0] if len(unique) == 1 else "{" + "|".join(unique) + "}")
        return _finish(rendered + suffix)
    mid_text = unique_ordered(["/".join(item) for item in mids if item])
    if not mid_text:
        return _finish(prefix + suffix)
    if len(mid_text) == 1:
        return _finish(prefix + mid_text + suffix)
    return _finish(prefix + ["{" + "|".join(mid_text) + "}"] + suffix)


def _print_ingest_groups(hits: list[tuple[str, list[str], int]]) -> None:
    embedded = [row for row in hits if str(row[0]).startswith("embedded:")]
    remote = [row for row in hits if not str(row[0]).startswith("embedded:")]
    if embedded:
        marks = [mark for _, group, _ in embedded for mark in group]
        new_total = sum(new for _, _, new in embedded)
        print(f"[OK] proxies={len(set(marks))} | new={new_total} | embedded=archive-config")
    buckets: dict[tuple[str, int], list[tuple[str, list[str], int]]] = {}
    order: list[tuple[str, int]] = []
    for url, marks, new in remote:
        depth = len(_url_tokens(url))
        key = (_url_group_key(url) or url, depth)
        if key not in buckets:
            buckets[key] = []
            order.append(key)
        buckets[key].append((url, marks, new))
    for key in order:
        rows = buckets[key]
        marks = [mark for _, group, _ in rows for mark in group]
        new_total = sum(new for _, _, new in rows)
        label = _aggregate_urls([url for url, _, _ in rows])
        print(f"[OK] proxies={len(set(marks))} | new={new_total} | url={label}")


def _ingest_url_groups(urls: list[str]) -> list[list[str]]:
    buckets: dict[tuple[str, int], list[str]] = {}
    order: list[tuple[str, int]] = []
    for url in unique_ordered(urls):
        key = (_url_group_key(url) or url, len(_url_tokens(url)))
        if key not in buckets:
            buckets[key] = []
            order.append(key)
        buckets[key].append(url)
    groups = [buckets[key] for key in order]
    groups.sort(key=len)
    return groups



def _prefer_path_score(path: str, tokens: list[str]) -> int:
    name = path.rsplit("/", 1)[-1].lower()
    low = path.lower()
    score = 0
    for index, token in enumerate(tokens):
        weight = (len(tokens) - index) * 20
        hint = token.lower()
        if name == hint:
            score += 100 + weight
        elif _prefer_spans(token, name) or _prefer_spans(token, low):
            score += weight
    return score - low.count("/")


def _toolkit_repo_prefer_files(owner: str, repo: str, prefer: Any) -> list[str]:
    tokens = _prefer_match_tokens(prefer)
    if not tokens:
        return []
    home = f"https://github.com/{owner}/{repo}"
    print(f"[INFO] toolkit try tree | url={home}")
    try:
        html_text = fetch_text(home, retries=1, timeout=15)
    except Exception:
        html_text = ""
    hits: list[tuple[int, str, str]] = []

    def _take(ref: str, path: str) -> None:
        score = _prefer_path_score(path, tokens)
        if score <= 0:
            return
        raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}"
        hits.append((score, raw, path))

    def _scan(page: str, depth: int) -> None:
        blobs = _github_listing_paths(page, owner, repo, "blob")
        for ref, path in blobs:
            _take(ref, path)
        if depth <= 0:
            return
        trees = _github_listing_paths(page, owner, repo, "tree")
        token_names = {token.lower() for token in tokens}
        trees.sort(
            key=lambda item: (
                0 if item[1].rsplit("/", 1)[-1].lower() in token_names else 1,
                -_prefer_path_score(item[1], tokens),
                item[1].lower(),
            )
        )
        for ref, path in trees:
            if hits and any(part.lower() in token_names for part in hits[0][2].split("/")):
                break
            try:
                sub = fetch_text(
                    f"https://github.com/{owner}/{repo}/tree/{ref}/{path}",
                    retries=1,
                    timeout=10,
                )
            except Exception:
                continue
            _scan(sub, depth - 1)

    _scan(html_text, 2)
    hits.sort(key=lambda item: item[0], reverse=True)
    return unique_ordered([raw for _score, raw, _path in hits])


def _collect_toolkit_candidates(
    page_url: str,
    prefer: str = "",
    verify_hash: bool = False,
) -> list[str]:
    kind = _toolkit_kind(page_url)
    if kind == "probe":
        kind = _probe_payload(page_url)
    if _github_repo_home(page_url):
        print(f"[INFO] toolkit try repo | url={page_url}")
    elif kind != "release":
        print(f"[INFO] toolkit try {kind} | url={page_url}")
    if kind == "local":
        found = _find_local_package(page_url)
        return [str(found)] if found else []
    if kind in {"chrome", "edge", "firefox"}:
        return _store_package_urls(kind, page_url)
    if kind == "direct":
        return [page_url]
    if kind == "release":
        match = re.search(r"github\.com/([^/]+)/([^/]+)", page_url, re.I)
        owner = match.group(1) if match else ""
        repo = match.group(2) if match else ""

        def _from_release() -> list[str]:
            return _expand_github_release_assets(
                page_url,
                prefer=prefer,
                verify_hash=verify_hash,
                asset_kind="release",
            )

        def _from_tree() -> list[str]:
            if not owner:
                return []
            return _toolkit_repo_prefer_files(owner, repo, prefer)

        def _from_readme() -> list[str]:
            if not owner:
                return []
            home = f"https://github.com/{owner}/{repo}"
            readme = _resolve_github_readme(home)
            print(f"[INFO] toolkit try readme | url={readme}")
            body = ""
            try:
                body = fetch_text(readme)
            except Exception:
                body = ""
            links = _collect_archive_links(body, readme)
            return _rank_package_links(links, prefer=prefer, page_text=body)

        def _from_sourcecode() -> list[str]:
            found = _expand_github_release_assets(
                page_url,
                prefer=prefer,
                verify_hash=verify_hash,
                asset_kind="sourcecode",
            )
            if found:
                print(f"[INFO] toolkit try sourcecode | url={found[0]}")
            return found

        channels = {
            "release": _from_release,
            "tree": _from_tree,
            "readme": _from_readme,
            "page": _from_readme,
            "sourcecode": _from_sourcecode,
        }
        aliases = {"page": "readme"}
        order: list[str] = []
        for name in _prefer_priority(prefer):
            canonical = aliases.get(name, name)
            if canonical in {"release", "tree", "readme", "sourcecode"} and canonical not in order:
                order.append(canonical)
        for name in ("release", "tree", "readme", "sourcecode"):
            if name not in order:
                order.append(name)
        for name in order:
            found = channels[name]()
            if found:
                return found
        return []
    body = ""
    try:
        body = fetch_text(page_url)
    except Exception:
        body = ""
    links = _collect_archive_links(body, page_url)
    return _rank_package_links(links, prefer=prefer, page_text=body)


def _parse_1vpn_crx_bundle(root: Path) -> list[dict[str, Any]]:
    user_re = re.compile(r'username["\']?\s*[:=]\s*["\']([^"\']+)["\']')
    pass_re = re.compile(r'password["\']?\s*[:=]\s*["\']([^"\']+)["\']')
    host_re = re.compile(
        r'hostname["\']?\s*:\s*["\']([^"\']+)["\']\s*,\s*port\s*:\s*(\d+)',
        re.I,
    )
    username = ""
    password = ""
    hosts: list[tuple[str, int]] = []
    files = [path for path in root.rglob("*") if path.is_file()]

    def _from_file(path: Path) -> tuple[str, str, list[tuple[str, int]]]:
        if not _name_matches_exts(path.name, _TOOLKIT_TEXT_EXT):
            return "", "", []
        if not _file_looks_text(path):
            return "", "", []
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return "", "", []
        user = passwd = ""
        found_user = user_re.search(text)
        found_pass = pass_re.search(text)
        if found_user and found_pass:
            user = found_user.group(1).strip()
            passwd = found_pass.group(1).strip()
        found_hosts: list[tuple[str, int]] = []
        for host, port_text in host_re.findall(text):
            try:
                port = int(port_text)
            except Exception:
                continue
            if 0 < port <= 65535:
                found_hosts.append((host.strip(), port))
        return user, passwd, found_hosts

    if files:
        workers = max(1, min(32, len(files), max(4, (os.cpu_count() or 2) * 4)))
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for user, passwd, found_hosts in pool.map(_from_file, files):
                if user and passwd and not username:
                    username, password = user, passwd
                hosts.extend(found_hosts)
    nodes: list[dict[str, Any]] = []
    seen: set[tuple[str, int]] = set()
    for host, port in hosts:
        key = (host.lower(), port)
        if key in seen or not host:
            continue
        seen.add(key)
        item: dict[str, Any] = {
            "name": host.split(".")[0],
            "type": "http",
            "server": host,
            "port": port,
        }
        if username and password:
            item["username"] = username
            item["password"] = password
        if port == 443:
            item["tls"] = True
        nodes.append(item)
    return nodes


def _discover_toolkit_1vpn_crx(page_url: str) -> tuple[list[dict[str, Any]], str]:
    page_url = str(page_url or "").strip()
    work = Path(tempfile.mkdtemp(prefix="toolkit-"))
    try:
        for archive, unpack, archive_url in _toolkit_iter_packages(page_url, work=work):
            nodes = _parse_1vpn_crx_bundle(unpack)
            print(
                f"[OK] toolkit 1vpn-crx scanned | hosts={len(nodes)} "
                f"| keys={1 if nodes and nodes[0].get('username') else 0} "
                f"| archive={archive.name}"
            )
            if nodes:
                return nodes, archive_url
            _note_debug(f"empty bundle | archive={archive.name}", where="toolkit-1vpn-crx")
        _note_debug("empty bundle", where="toolkit-1vpn-crx", url=page_url)
        return [], ""
    finally:
        shutil.rmtree(work, ignore_errors=True)


def _discover_toolkit_crg(
    page_url: str,
    prefer: str = "",
    verify_hash: bool = False,
) -> tuple[list[str], list[dict[str, Any]], str]:
    page_url = page_url.strip()
    work = Path(tempfile.mkdtemp(prefix="toolkit-"))
    try:
        for archive, unpack, archive_url in _toolkit_iter_packages(
            page_url,
            prefer,
            work,
            verify_hash=verify_hash,
        ):
            urls, embedded = _toolkit_collect_payload(unpack, archive.name)
            if embedded or urls:
                return urls, embedded, archive_url
            _note_debug(f"empty bundle | archive={archive.name}", where="toolkit-crg")
        _note_debug("empty bundle", where="toolkit-crg", url=page_url)
        return [], [], ""
    finally:
        shutil.rmtree(work, ignore_errors=True)


def _pkcs7_unpad(data: bytes) -> bytes:
    if not data:
        return data
    pad = data[-1]
    if pad < 1 or pad > 16 or data[-pad:] != bytes([pad]) * pad:
        return data
    return data[:-pad]


def _aes128_cbc(key: bytes, data: bytes, iv: bytes) -> bytes:
    blob = data[: len(data) - (len(data) % 16)]
    if len(blob) < 32:
        raise RuntimeError("ciphertext too short")
    if len(iv) != 16:
        iv = (iv + b"\x00" * 16)[:16]
    try:
        from Crypto.Cipher import AES

        return AES.new(key, AES.MODE_CBC, iv).decrypt(blob)
    except Exception:
        pass
    proc = subprocess.run(
        [
            "openssl",
            "enc",
            "-aes-128-cbc",
            "-d",
            "-K",
            key.hex(),
            "-iv",
            iv.hex(),
            "-nopad",
        ],
        input=blob,
        capture_output=True,
        check=False,
    )
    if proc.returncode == 0 and proc.stdout:
        return proc.stdout
    raise RuntimeError("AES decrypt unavailable (install pycryptodome or openssl)")


_APK_KEY_PREFIX_DENY = (
    b"get", b"set", b"hash", b"parse", b"encode", b"decode", b"write",
    b"compute", b"game", b"uint", b"chacha", b"iso7", b"numpad", b"idle",
    b"main", b"also", b"hint", b"chunk",
)
_APK_KEY_CTX = (b"aes", b"ecfg", b"sare", b"secret", b"cfg")
_APK_SCAN_NOISE = (
    "audience_network", "facebook", "unityads", "applovin", "admob",
)
_APK_NAME_RE = rb"(?:ecfg(?:\d+)?(?:_[A-Za-z]{2}(?:[-_][A-Za-z]{2,8})?)?|sareserver(?:\d+)?(?:_[A-Za-z]{2}(?:[-_][A-Za-z]{2,8})?)?|socks5)"
_APK_URL_RE = rb"https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%\-]+"
_APK_KEY_SLOT = {
    "sr-apk": "[apk-key-sr] reserve",
    "ss-apk": "[apk-key-ss] reserve",
}
_APK_VERIFIED_KEYS: dict[str, bytes] = {}


def _apk_scan_file(path: Path) -> bool:
    low_name = path.name.lower()
    if any(mark in low_name for mark in _APK_SCAN_NOISE):
        return False
    suffix = path.suffix.lower()
    if suffix == ".dex":
        return True
    if suffix == ".so":
        return any(
            mark in low_name for mark in ("libapp", "libflutter", "cfg", "ecfg")
        )
    return False


def _apk_key_shape(item: bytes) -> int:
    """Score password-like 16-byte keys shared by old/new Play packages.

    Both families are [A-Za-z0-9]{16} with upper+lower+digit, 12+ unique
    chars, 2-6 digits, and do not look like CamelCase API identifiers.
    """
    if len(item) != 16 or not item.isalnum():
        return 0
    upper = sum(65 <= b <= 90 for b in item)
    lower = sum(97 <= b <= 122 for b in item)
    digit = sum(48 <= b <= 57 for b in item)
    if not upper or not lower or not digit:
        return 0
    if digit < 2 or digit > 6:
        return 0
    unique = len(set(item))
    if unique < 12:
        return 0
    low = item.lower()
    if any(low.startswith(prefix) for prefix in _APK_KEY_PREFIX_DENY):
        return 0
    # Java/Kotlin identifiers: isSamsung..., bufferInt..., times2ToThe..., Extensions...
    if re.match(rb"^[a-z]{2,}[A-Z]", item):
        return 0
    if re.match(rb"^[a-z]{3,}\d+[A-Z]", item):
        return 0
    if re.match(rb"^[A-Z][a-z]{4,}", item):
        return 0
    score = 8 + unique - 12
    # old 8Yfi... starts with digit; new d3JV... starts with lowercase
    if 48 <= item[0] <= 57 or 97 <= item[0] <= 122:
        score += 3
    if 5 <= upper <= 8 and 5 <= lower <= 9:
        score += 2
    return score


def _apk_scan_one(
    path: Path,
) -> tuple[list[str], list[str], list[tuple[int, bytes]], list[str]]:
    prefixes: list[str] = []
    names: list[str] = []
    tokens: list[str] = []
    scored: list[tuple[int, bytes]] = []
    try:
        blob = path.read_bytes()
    except Exception:
        return prefixes, names, scored, tokens
    low_name = path.name.lower()
    is_dex = path.suffix.lower() == ".dex"

    def _take_prefix(url: str) -> None:
        piece = url.split("?", 1)[0].rstrip("\\").rstrip()
        try:
            host = urlparse(piece).netloc
        except Exception:
            return
        if "." not in host:
            return
        for mark in ("/config", "/data", "/raw/data"):
            idx = piece.lower().find(mark)
            if idx != -1:
                prefixes.append(piece[: idx + len(mark)])
                return
        prefixes.append(piece.rsplit("/", 1)[0] if "/" in piece[8:] else piece)

    for match in re.finditer(_APK_URL_RE, blob):
        url = match.group(0).decode("ascii", "ignore")
        low = url.lower()
        if any(mark in low for mark in (
            "/config/", "/raw/data/", "/data/",
            "gitee.com/api/v5/repos", "foxovpn", "159236", "ecsfg",
            "onmicrosoft", "jsdelivr", "shadowsharing", "v2gh",
        )):
            _take_prefix(url)
    for match in re.finditer(_APK_NAME_RE, blob):
        names.append(match.group(0).decode("ascii", "ignore"))
        window = blob[max(0, match.start() - 240): match.end() + 240]
        for umatch in re.finditer(_APK_URL_RE, window):
            _take_prefix(umatch.group(0).decode("ascii", "ignore"))
    for match in re.finditer(rb"access_token=([0-9a-f]{32})", blob):
        tokens.append(match.group(1).decode("ascii"))
    libapp = "libapp" in low_name
    for match in re.finditer(rb"\xa0([A-Za-z0-9]{16})", blob):
        item = match.group(1)
        shape = _apk_key_shape(item)
        if not shape:
            continue
        bonus = 40 + shape
        if libapp:
            bonus += 8
        after = blob[match.end(): match.end() + 12]
        if after.startswith(b"servers") or after[1:8] == b"servers":
            bonus -= 6
        scored.append((bonus, item))
    if is_dex:
        for match in re.finditer(rb"\x10([A-Za-z0-9]{16})\x00", blob):
            item = match.group(1)
            shape = _apk_key_shape(item)
            if not shape:
                continue
            bonus = 28 + shape
            window = blob[max(0, match.start() - 48): match.end() + 48].lower()
            if any(mark in window for mark in _APK_KEY_CTX):
                bonus += 3
            scored.append((bonus, item))
    else:
        for match in re.finditer(rb"(?:[A-Za-z0-9]\x00){16}", blob):
            item = match.group(0)[::2]
            shape = _apk_key_shape(item)
            if not shape:
                continue
            bonus = 12 + shape
            window = blob[max(0, match.start() - 48): match.end() + 48].lower()
            if any(mark in window for mark in _APK_KEY_CTX):
                bonus += 3
            scored.append((bonus, item))
    return prefixes, names, scored, tokens


def _apk_scan(root: Path) -> tuple[list[str], list[str], list[bytes], list[str]]:
    files: list[Path] = [
        path for path in root.rglob("*") if path.is_file() and _apk_scan_file(path)
    ]

    def _rank(path: Path) -> tuple[int, int]:
        name = path.name.lower()
        try:
            size = path.stat().st_size
        except OSError:
            size = 0
        if _apk_scan_file(path):
            return (0, size)
        if "libapp" in name:
            return (1, size)
        if path.suffix.lower() == ".so":
            return (2, size)
        return (3, size)

    files.sort(key=_rank)
    prefixes: list[str] = []
    names: list[str] = []
    tokens: list[str] = []
    scored: list[tuple[int, bytes]] = []
    if files:
        workers = min(32, max(1, _scan_worker_count(len(files))))
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for pre, nam, sco, tok in pool.map(_apk_scan_one, files):
                prefixes.extend(pre)
                names.extend(nam)
                scored.extend(sco)
                tokens.extend(tok)
    ranked: list[bytes] = []
    seen: set[bytes] = set()
    for _score, item in sorted(scored, key=lambda pair: pair[0], reverse=True):
        if item in seen:
            continue
        seen.add(item)
        ranked.append(item)
        if len(ranked) >= 12:
            break
    return unique_ordered(prefixes), unique_ordered(names), ranked, unique_ordered(tokens)[:8]


def _apk_keys_from_source(source: dict[str, Any]) -> list[bytes]:
    raw = source.get("keys")
    if raw is None:
        return []
    if isinstance(raw, (bytes, bytearray)):
        items = [bytes(raw)]
    elif isinstance(raw, str):
        items = [raw.encode("utf-8")]
    else:
        items = []
        for item in raw:
            if isinstance(item, (bytes, bytearray)):
                items.append(bytes(item))
            else:
                items.append(str(item).encode("utf-8"))
    return items


def _apk_keys_for(source: dict[str, Any], scanned: list[bytes] | None = None) -> list[bytes]:
    merged: list[bytes] = []
    seen: set[bytes] = set()
    for item in list(_apk_keys_from_source(source)) + list(scanned or []):
        if item in seen or len(item) not in {16, 24, 32}:
            continue
        seen.add(item)
        merged.append(item)
    return merged


def _apk_key_node(kind: str, key: bytes) -> dict[str, Any]:
    return {
        "name": _APK_KEY_SLOT[kind],
        "type": "ss",
        "server": "127.0.0.1",
        "port": 1,
        "cipher": "aes-128-gcm",
        "password": key.decode("ascii", "ignore"),
        "udp": False,
    }


def _apk_keys_from_raw_files() -> dict[str, bytes]:
    found: dict[str, bytes] = {}
    slots = {name: kind for kind, name in _APK_KEY_SLOT.items()}
    paths: list[Path] = []
    if RAW_PATH.is_file():
        paths.append(RAW_PATH)
    if HISTORY_DIR.is_dir():
        ranked: list[tuple[str, Path]] = []
        for path in HISTORY_DIR.glob("*raw*.yaml"):
            if "rawsrc" in path.name:
                continue
            stamp = history_file_stamp(path.name)
            if stamp:
                ranked.append((stamp, path))
        ranked.sort(reverse=True)
        paths.extend(item[1] for item in ranked[:8])
    for path in paths:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        items = data.get("proxies") if isinstance(data, dict) else None
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            kind = slots.get(str(item.get("name") or ""))
            if not kind or kind in found:
                continue
            password = str(item.get("password") or "")
            if len(password) in {16, 24, 32}:
                found[kind] = password.encode("utf-8")
        if len(found) >= len(_APK_KEY_SLOT):
            break
    return found


def _apk_build_cfg_urls(prefixes: list[str], names: list[str], tokens: list[str]) -> list[str]:
    urls: list[str] = []
    for prefix in prefixes:
        base = prefix.rstrip("/")
        last = base.rsplit("/", 1)[-1]
        if "." in last or last.lower().startswith(("ecfg", "sare", "socks")):
            urls.append(base)
        for name in names:
            piece = f"{base}/{name}"
            if "access_token=" in piece.lower():
                urls.append(piece)
            elif "gitee.com" in base.lower() and tokens:
                for token in tokens:
                    urls.append(f"{piece}?access_token={token}")
            else:
                urls.append(piece)
    return unique_ordered(urls)


def _apk_decrypt_once(
    raw: bytes,
    key: bytes,
    iv: bytes,
    skip: int,
    do_unpad: bool,
) -> str:
    plain = _aes128_cbc(key, raw, iv)
    if skip:
        plain = plain[skip:] if len(plain) > skip else plain
    if do_unpad:
        plain = _pkcs7_unpad(plain)
    text = plain.decode("utf-8", errors="replace").strip()
    if text and "://" not in text.split("\n", 1)[0]:
        text = "ss://" + text.lstrip()
    if text.count("://") < 3:
        raise RuntimeError("plain has no uri")
    return text


def _apk_decrypt_body(
    body: str,
    keys: list[bytes],
    locked: tuple[bytes, bytes, int, bool] | None = None,
) -> tuple[str, tuple[bytes, bytes, int, bool]]:
    compact = "".join(str(body).split())
    raw = base64.b64decode(compact)
    zero = b"\x00" * 16
    if locked:
        return _apk_decrypt_once(raw, *locked), locked
    last_error = "no key"
    for key in keys:
        if len(key) not in {16, 24, 32}:
            continue
        for iv, skip, do_unpad in ((key, 0, True), (zero, 16, False), (zero, 0, True)):
            try:
                text = _apk_decrypt_once(raw, key, iv, skip, do_unpad)
            except Exception as exc:
                last_error = str(exc)
                continue
            return text, (key, iv, skip, do_unpad)
    raise RuntimeError(last_error)


def _discover_toolkit_encrypted_apk(
    kind: str,
    source: dict[str, Any],
    page_url: str,
    name_order: list[str],
    prefer: str = "",
    verify_hash: bool = False,
    user_agent: str = "",
    referer: str = "",
) -> tuple[list[dict[str, Any]], str]:
    page_url = page_url.strip()
    if not page_url:
        print(f"[WARN] toolkit {kind} missing | reason=no url")
        return [], ""
    prefer = prefer or "apk"
    ua = user_agent or "v2rayNG"
    work = Path(tempfile.mkdtemp(prefix=f"{kind}-"))
    tried = 0
    last_err = ""
    try:
        opened = False
        for archive, unpack, archive_url in _toolkit_iter_packages(
            page_url,
            prefer=prefer,
            work=work,
            limit=1,
            verify_hash=verify_hash,
        ):
            opened = True
            scan_key = f"scan:{kind}:{archive.name}"
            with _FILE_CACHE_LOCK:
                cached_scan = _FILE_CACHE.get(scan_key)
            if isinstance(cached_scan, tuple) and len(cached_scan) == 4:
                prefixes, names, scanned, tokens = cached_scan
            else:
                prefixes, names, scanned, tokens = _apk_scan(unpack)
                with _FILE_CACHE_LOCK:
                    _FILE_CACHE[scan_key] = (prefixes, names, scanned, tokens)
                hard_keys = _apk_keys_for(source, scanned)
                print(
                    f"[OK] toolkit {kind} scanned | prefixes={len(prefixes)} "
                    f"| files={len(names)} | keys={len(hard_keys)} | archive={archive.name}"
                )
            hard_keys = _apk_keys_for(source, scanned)
            if not prefixes:
                continue
            wanted = [item.lower() for item in name_order]
            names = unique_ordered(names)
            names = sorted(names, key=lambda item: _apk_name_rank(item, wanted))
            urls = _apk_build_cfg_urls(prefixes, names, tokens)
            urls.sort(
                key=lambda item: _apk_name_rank(
                    item.split("?", 1)[0].rsplit("/", 1)[-1],
                    wanted,
                )
            )
            collected: list[dict[str, Any]] = []
            seen: set[str] = set()
            locked = None
            hit_names: set[str] = set()
            key_pool = list(hard_keys)
            backup_keys = [
                item for item in [_apk_keys_from_raw_files().get(kind)] if item
            ]
            used_scan = False
            used_backup = False
            last_err = ""
            tried = 0
            apk_hits: list[tuple[str, list[str], int]] = []
            def _fetch_cfg(url: str) -> tuple[str, str | None, str]:
                try:
                    body = fetch_text(
                        url,
                        retries=CFG_FETCH_RETRIES,
                        user_agent=ua,
                        referer=referer,
                        timeout=CFG_FETCH_TIMEOUT,
                    )
                    return url, body, ""
                except Exception as exc:
                    return url, None, str(exc)

            groups = _ingest_url_groups(urls)
            index = {url: gi for gi, group in enumerate(groups) for url in group}
            left = [len(group) for group in groups]
            plains_g: list[list[tuple[str, str, str, str]]] = [[] for _ in groups]
            ordered = [url for group in groups for url in group]
            workers = max(1, min(CFG_FETCH_WORKERS, len(ordered)))
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = [pool.submit(_fetch_cfg, url) for url in ordered]
                for future in as_completed(futures):
                    url, body, err = future.result()
                    gi = index.get(url)
                    if gi is None:
                        continue
                    short = url.split("?", 1)[0]
                    fname = short.rsplit("/", 1)[-1].lower()
                    tried += 1
                    plain = ""
                    if err or body is None:
                        last_err = err or "empty"
                    else:
                        try:
                            plain, locked = _apk_decrypt_body(body, key_pool, locked)
                        except Exception as exc:
                            last_err = str(exc)
                            if not used_scan and scanned:
                                used_scan = True
                                key_pool = _apk_keys_for(source, scanned)
                                try:
                                    plain, locked = _apk_decrypt_body(body, key_pool, None)
                                except Exception as exc:
                                    last_err = str(exc)
                                    plain = ""
                            else:
                                plain = ""
                            if not plain and not used_backup and backup_keys:
                                used_backup = True
                                key_pool = list(backup_keys)
                                try:
                                    plain, locked = _apk_decrypt_body(body, key_pool, None)
                                except Exception as exc:
                                    last_err = str(exc)
                                    plain = ""
                    if plain:
                        if locked:
                            _APK_VERIFIED_KEYS[kind] = locked[0]
                        plains_g[gi].append((url, short, fname, plain))
                    left[gi] -= 1
                    if left[gi] != 0:
                        continue
                    plains = list(plains_g[gi])
                    parsed = _extract_proxies_pool([item[3] for item in plains]) if plains else []
                    group_hits: list[tuple[str, list[str], int]] = []
                    for (_url, short, fname, _plain), found in zip(plains, parsed):
                        if not found:
                            continue
                        marks, kept = _dedupe_proxies(found, seen)
                        group_hits.append((short, marks, len(kept)))
                        collected.extend(kept)
                        hit_names.add(fname)
                    if group_hits:
                        _print_ingest_groups(group_hits)
            if collected:
                return collected, archive_url
        extra = f" tried={tried}"
        if last_err:
            extra += f" last={last_err[:80]}"
        if not opened:
            _note_debug("no archive", where=f"toolkit-{kind}", url=page_url)
        else:
            _note_debug(last_err or "failed", where=f"toolkit-{kind}", url=page_url)
        return [], ""
    finally:
        shutil.rmtree(work, ignore_errors=True)


_APK_FILE_ORDER = {
    "sr-apk": ["ecfg6_zh", "ecfg_zh", "ecfg6_en", "ecfg6", "ecfg5", "ecfg"],
    "ss-apk": ["sareserver6_en", "sareserver_en", "sareserver6", "sareserver", "socks5"],
}
_APK_ZH_NAME = re.compile(r"(?:^|_)zh(?:[-_a-z0-9]|$)", re.I)
_APK_EN_NAME = re.compile(r"(?:^|_)en(?:[-_a-z0-9]|$)", re.I)
_APK_LANG_NAME = re.compile(r"_[a-z]{2}(?:[-_][a-z]{2,8})?$", re.I)


def _apk_name_rank(name: str, wanted: list[str]) -> tuple:
    low = str(name or "").lower()
    other_lang = bool(_APK_LANG_NAME.search(low)) and not _APK_ZH_NAME.search(low) and not _APK_EN_NAME.search(low)
    if other_lang:
        return (1, low)
    return (0, wanted.index(low) if low in wanted else 99, low)


def _article_feed_candidates(home: str) -> list[str]:
    parsed = urlparse(str(home or "").strip())
    origin = urlunparse((parsed.scheme or "https", parsed.netloc, "", "", "", ""))
    if not origin.endswith("/"):
        origin += "/"
    suffixes = (
        "feed",
        "rss",
        "atom",
        "index.xml",
        "feed.xml",
        "rss.xml",
        "atom.xml",
        "index.rss",
        "feeds/posts/default",
    )
    cands = [urljoin(origin, suffix) for suffix in suffixes]
    given = str(home or "").strip()
    if given and given.rstrip("/") + "/" != origin:
        cands.append(given)
    return unique_ordered(cands)


def _expand_aggregate_url(url: str) -> list[str]:
    """Turn an aggregated url back into the pages it came from."""
    text = str(url or "").strip()
    if "{" not in text or "}" not in text:
        return [text] if text else []
    parts = re.split(r"(\{[^{}]+\})", text)
    options: list[list[str]] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("{") and part.endswith("}"):
            options.append([item for item in part[1:-1].split("|") if item])
        else:
            options.append([part])
    if not options:
        return [text]
    expanded = [""]
    for group in options:
        expanded = [left + right for left in expanded for right in group]
    return unique_ordered([item for item in expanded if item])


def _previous_article_pages(feed_url: str) -> list[str]:
    """Last round's successful article pages for this feed, from history logs."""
    host = urlparse(feed_url).netloc.lower()
    if not host or not HISTORY_DIR.is_dir():
        return []
    ranked: list[tuple[str, Path]] = []
    for path in HISTORY_DIR.glob("*log*.log"):
        if "debug" in path.name:
            continue
        stamp = history_file_stamp(path.name)
        if stamp:
            ranked.append((stamp, path))
    ranked.sort(reverse=True)
    for _stamp, path in ranked[:4]:
        try:
            body = path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for line in body.splitlines():
            if " source=[" not in line or host not in line:
                continue
            match = re.search(r"url=(https?://\S+)", line)
            if match and host in match.group(1):
                return _expand_aggregate_url(match.group(1).rstrip("|").strip())
    return []


def discover_article(feed_url: str, prefer: str = "", bare_link: str = "") -> list[str]:
    _discover_pages_set([])
    body = ""
    used_feed = ""
    groups: dict[str, list[str]] = {}

    def _add_page(stamp: str, page: str) -> None:
        page = str(page or "").strip()
        if not page:
            return
        key = stamp if stamp and stamp != "00000000" else "00000000"
        groups.setdefault(key, [])
        groups[key].append(page)

    def entry_stamp(entry: Any) -> str:
        title = str(getattr(entry, "title", "") or "")
        link = str(getattr(entry, "link", "") or "")
        stamp = _page_stamp(title)
        if stamp != "00000000":
            return stamp
        stamp = _page_stamp(link)
        if stamp != "00000000":
            return stamp
        parsed_time = getattr(entry, "published_parsed", None) or getattr(entry, "updated_parsed", None)
        if parsed_time:
            return f"{parsed_time.tm_year:04d}{parsed_time.tm_mon:02d}{parsed_time.tm_mday:02d}"
        return "00000000"

    feedparser = None
    try:
        import feedparser as _feedparser
        feedparser = _feedparser
    except ImportError as exc:
        print(f"[WARN] article feedparser missing | reason={format_reason(exc)}")

    feed_cands = _article_feed_candidates(feed_url)

    def _probe_feed(cand: str) -> tuple[str, str]:
        try:
            text = fetch_text(cand, retries=1, timeout=8)
        except Exception:
            return cand, ""
        return cand, text or ""

    probed: dict[str, str] = {}
    if feed_cands:
        with ThreadPoolExecutor(max_workers=len(feed_cands)) as pool:
            for cand, text in pool.map(_probe_feed, feed_cands):
                probed[cand] = text
    for cand in feed_cands:
        body = probed.get(cand) or ""
        parsed = None
        if feedparser and body:
            try:
                parsed = feedparser.parse(body)
            except Exception:
                parsed = None
        if parsed and parsed.entries:
            for entry in parsed.entries[:30]:
                _add_page(entry_stamp(entry), str(getattr(entry, "link", "") or ""))
            if groups:
                used_feed = cand
                print(f"[INFO] article try feed | url={used_feed}")
                break

    if not groups:
        try:
            body = fetch_text(feed_url)
        except Exception:
            body = ""
        if body:
            for page in _collect_article_links(body, feed_url):
                _add_page(_page_stamp(page), page)
            if groups:
                print(f"[INFO] article try page | url={feed_url}")

    stamps = sorted(groups, reverse=True)
    if stamps:
        newest = stamps[0]
        sample = groups.get(newest) or []
        if re.fullmatch(r"20\d{6}", newest) and sample:
            page = sample[0]
            day = datetime.strptime(newest, "%Y%m%d")
            for offset in range(1, 30):
                if len(groups) >= 30:
                    break
                stamp = (day - timedelta(days=offset)).strftime("%Y%m%d")
                if stamp in groups:
                    continue
                if newest not in page:
                    break
                _add_page(stamp, page.replace(newest, stamp, 1))
        stamps = sorted(groups, reverse=True)[:30]
        groups = {stamp: groups[stamp] for stamp in stamps}
    if not stamps:
        _note_debug("no article links", where="article", url=feed_url)
        return []

    def _try_page(page: str, reused: bool = False) -> list[str]:
        if reused:
            print(f"[INFO] article try reuse | url={page}")
        try:
            found = unique_ordered(
                discover_sublink(page, prefer=prefer, bare_link=bare_link)
            )
        except Exception as exc:
            _note_debug(exc, where="article", url=page)
            found = []
        file_hits = [
            item for item in found
            if re.search(r"\.(?:yaml|yml|txt|json)(?:$|[?#])", item, re.I)
        ]
        ok = bool(file_hits)
        if not ok and str(bare_link or "").strip().lower() != "none":
            ok = bool(found)
        if ok:
            _discover_pages_set([page])
            return found
        return []

    reused_pages = _previous_article_pages(feed_url)
    tried = 0
    reused_done = False
    for stamp in stamps:
        for page in unique_ordered(groups[stamp]):
            tried += 1
            if tried == 5 and reused_pages and not reused_done:
                reused_done = True
                for reused_page in reused_pages:
                    found = _try_page(reused_page, reused=True)
                    if found:
                        return found
                if page in reused_pages:
                    continue
            found = _try_page(page)
            if found:
                return found
    _note_debug("no article links", where="article", url=feed_url)
    return []


def unique_ordered(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def _export_proxy(proxy: dict[str, Any]) -> dict[str, Any]:
    out = {key: value for key, value in proxy.items() if not str(key).startswith("_")}
    name = out.get("name")
    if isinstance(name, str):
        out["name"] = _decode_name_escapes(name)
    return out



def _decode_name_escapes(name: str) -> str:
    text = str(name or "")
    if "\\U" not in text and "\\u" not in text:
        return text

    def _hex_char(match: re.Match[str]) -> str:
        try:
            return chr(int(match.group(1), 16))
        except Exception:
            return match.group(0)

    text = re.sub(r"\\U([0-9a-fA-F]{8})", _hex_char, text)
    text = re.sub(r"\\u([0-9a-fA-F]{4})", _hex_char, text)
    return text


def _unique_display_name(base: str, seen: set[str]) -> str:
    name = base.strip() or "node"
    suffix = 2
    while name in seen:
        name = f"{base.strip() or 'node'}-{suffix}"
        suffix += 1
    seen.add(name)
    return name


def sanitize_and_deduplicate(proxies: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen_fingerprints: set[str] = set()
    seen_names: set[str] = set()
    result: list[dict[str, Any]] = []

    for index, raw in enumerate(proxies, start=1):
        proxy = normalize_proxy(raw, index)
        if not proxy:
            continue

        fingerprint = proxy_fingerprint(proxy)
        if fingerprint in seen_fingerprints:
            continue
        seen_fingerprints.add(fingerprint)

        base_name = str(proxy["name"]).strip() or f"node-{index}"
        proxy["name"] = _unique_display_name(base_name, seen_names)
        result.append(proxy)
    return result


def normalize_proxy(raw: dict[str, Any], index: int) -> dict[str, Any] | None:
    proxy = {key: value for key, value in raw.items() if value is not None}
    proxy_type = str(proxy.get("type", "")).lower().strip()
    if proxy_type not in SUPPORTED_PROXY_TYPES:
        return None

    if proxy_type == "hy2":
        proxy_type = "hysteria2"
    proxy["type"] = proxy_type

    if proxy_type == "wireguard":
        if not proxy.get("server") or not proxy.get("port"):
            return None
        if not proxy.get("private-key") or not proxy.get("public-key"):
            return None
        proxy["udp"] = True

    # 修复常见无效 vless encryption 值（部分免费源会把 Reality 公钥等塞进 encryption 字段）
    if proxy_type == "vless":
        enc = str(proxy.get("encryption", "")).strip()
        if not enc or enc.lower() == "none":
            proxy["encryption"] = "none"
        elif len(enc) > 32 or "mlkem" in enc.lower() or "x25519" in enc.lower() or "." in enc:
            # 非法长字符串或包含密钥特征，强制改为 none
            proxy["encryption"] = "none"

    if proxy_type == "ss":
        plugin_opts = proxy.get("plugin-opts")
        if isinstance(plugin_opts, dict):
            mode = str(plugin_opts.get("mode", "")).strip()
            if not mode:
                proxy.pop("plugin", None)
                proxy.pop("plugin-opts", None)
        obfs = str(proxy.get("obfs", "")).strip()
        if "obfs" in proxy and not obfs:
            proxy.pop("obfs", None)
            proxy.pop("obfs-host", None)

    name = str(proxy.get("name", "")).strip() or f"node-{index}"
    name = _decode_name_escapes(name)
    proxy["_geo_name"] = name
    name = name.replace("🇨🇳", "🇹🇼").replace("中国", "")
    server = str(proxy.get("server", "")).strip()
    if not server:
        return None

    try:
        port = int(proxy.get("port"))
    except Exception:
        return None
    if port <= 0 or port > 65535:
        return None

    proxy["name"] = name
    proxy["server"] = server
    proxy["port"] = port

    # 空 flow 会让部分客户端/覆写异常，直接去掉
    if proxy.get("flow") is not None and str(proxy.get("flow")).strip() == "":
        proxy.pop("flow", None)

    # reality short-id 必须是字符串，避免 YAML 把 953e8078 读成科学计数法
    reality = proxy.get("reality-opts")
    if isinstance(reality, dict) and reality.get("short-id") is not None:
        reality = dict(reality)
        reality["short-id"] = str(reality["short-id"]).strip()
        proxy["reality-opts"] = reality

    # 截断被污染的 ws path
    ws_opts = proxy.get("ws-opts")
    if isinstance(ws_opts, dict):
        path = str(ws_opts.get("path") or "")
        path = path.split("|", 1)[0].split("?", 1)[0].strip() or "/"
        ws_opts = dict(ws_opts)
        ws_opts["path"] = path
        proxy["ws-opts"] = ws_opts

    return proxy


def proxy_core_key(proxy: dict[str, Any]) -> str:
    proxy_type = str(proxy.get("type") or "").lower()
    secret = str(
        proxy.get("uuid")
        or proxy.get("password")
        or proxy.get("auth-str")
        or proxy.get("auth_str")
        or proxy.get("private-key")
        or ""
    )
    important = {
        "type": proxy_type,
        "server": str(proxy.get("server") or "").strip().lower(),
        "port": str(proxy.get("port") or ""),
        "secret": secret,
        "cipher": str(proxy.get("cipher") or "") if proxy_type == "ss" else "",
    }
    return json.dumps(important, sort_keys=True, ensure_ascii=True)


def proxy_fingerprint(proxy: dict[str, Any]) -> str:
    return hashlib.sha256(proxy_core_key(proxy).encode("utf-8")).hexdigest()


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])



def _centroid_pair(item: Any) -> tuple[float, float] | None:
    if not isinstance(item, dict):
        return None
    pair = item.get("latlng") or item.get("latlon") or item.get("coords")
    if isinstance(pair, (list, tuple)) and len(pair) >= 2:
        try:
            return (float(pair[0]), float(pair[1]))
        except (TypeError, ValueError):
            return None
    return None


def _parse_centroid_text(text: str) -> dict[str, tuple[float, float]]:
    try:
        data = json.loads(text)
    except Exception:
        return {}
    out: dict[str, tuple[float, float]] = {}
    if isinstance(data, dict):
        items = data.items()
    elif isinstance(data, list):
        items = []
        for item in data:
            if not isinstance(item, dict):
                continue
            code = item.get("cca2") or item.get("iso2") or item.get("code") or item.get("alpha2")
            items.append((code, item))
    else:
        return out
    for code, item in items:
        iso = str(code or "").strip().upper()
        pair = _centroid_pair(item)
        if iso and pair:
            out[iso] = pair
    return out


def _toolkit_named_file(package: Path | None, dest_dir: Path, name: str) -> Path | None:
    if package is not None:
        if package.is_file() and package.name.lower() == name.lower():
            return package
        if package.is_dir():
            found = list(package.rglob(name))
            if found:
                return found[0]
        if package.is_file() and (
            _ARCHIVE_EXT_RE.search(package.name)
            or package.suffix.lower() in {".zip", ".gz", ".tgz"}
        ):
            unpacked = dest_dir / f"{package.stem}_unpacked"
            os.makedirs(str(unpacked), exist_ok=True)
            if not any(unpacked.iterdir()):
                _extract_archive(package, unpacked)
            found = list(unpacked.rglob(name))
            if found:
                rel = found[0].relative_to(unpacked).as_posix()
                print(f"[OK] toolkit selected | file={rel}")
                return found[0]
        if package.is_file() and package.suffix.lower() == Path(name).suffix.lower():
            return package
    local = dest_dir / name
    if local.exists():
        return local
    return None


def _ensure_geo_coords(json_path: Path | None = None) -> None:
    global _GEO_COORDS
    if _GEO_COORDS:
        return
    text = ""
    if json_path and json_path.is_file():
        try:
            text = json_path.read_text(encoding="utf-8")
        except Exception:
            text = ""
    if text:
        _GEO_COORDS = _parse_centroid_text(text)


def prepare_geo_score() -> None:
    global _GEOIP_READER, _GEO_READY_LOG
    if _prefetch_quiet():
        _wait_scan_idle()
    pending = _FOLLOWUP_LOGS.pop("prepare_geo_score", None) or []
    if pending and not _prefetch_quiet():
        for line in pending:
            print(line)
        if _GEOIP_READER is not None and _GEO_COORDS:
            return
    if _GEOIP_READER is not None and _GEO_COORDS:
        if not pending and _GEO_READY_LOG and not _prefetch_quiet():
            print(_GEO_READY_LOG)
        return
    if importlib.util.find_spec("maxminddb") is None:
        print("[WARN] geo score skipped | reason=maxminddb missing")
        return
    work = Path(tempfile.gettempdir()) / "free-node-autotest-geo-score"
    os.makedirs(str(work), exist_ok=True)
    files: list[str] = []
    if _GEOIP_READER is None:
        package = _toolkit_fetch_package(
            "https://github.com/MetaCubeX/meta-rules-dat",
            work,
            prefer=["country.mmdb"],
        )
        mmdb_path = _toolkit_named_file(package, work, "country.mmdb")
        if mmdb_path is not None:
            try:
                import maxminddb
                _GEOIP_READER = maxminddb.open_database(str(mmdb_path))
                files.append(mmdb_path.name)
            except Exception:
                pass
    if not _GEO_COORDS:
        package = _toolkit_fetch_package(
            "https://github.com/mledoze/countries",
            work,
            prefer=["priority:tree", "countries.json"],
        )
        json_path = _toolkit_named_file(package, work, "countries.json")
        _ensure_geo_coords(json_path)
        if json_path is not None and json_path.is_file():
            files.append(json_path.name)
    alias_n, catalog_files = _load_name_catalog(work)
    files.extend(catalog_files)
    names = ", ".join(dict.fromkeys(files)) if files else "-"
    _GEO_READY_LOG = (
        f"[OK] geo score ready | files={names} | centroids={len(_GEO_COORDS)} | aliases={alias_n}"
    )
    print(_GEO_READY_LOG)



def _mihomo_smoke_ok(binary: Path) -> bool:
    """Start with a minimal config; True if the controller answers."""
    if not binary.is_file():
        return False
    with tempfile.TemporaryDirectory(prefix="mihomo-smoke-") as tmp:
        work = Path(tmp)
        cfg = work / "smoke.yaml"
        port = find_free_port()
        cfg.write_text(
            f"mixed-port: 0\n"
            f"external-controller: 127.0.0.1:{port}\n"
            "proxies: []\n"
            "proxy-groups:\n"
            "  - name: SMOKE\n"
            "    type: select\n"
            "    proxies: [DIRECT]\n"
            "rules:\n"
            "  - MATCH,SMOKE\n",
            encoding="utf-8",
        )
        proc = subprocess.Popen(
            [str(binary), "-d", str(work), "-f", str(cfg)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        try:
            deadline = time.time() + 8
            while time.time() < deadline:
                if proc.poll() is not None:
                    return False
                try:
                    r = requests.get(f"http://127.0.0.1:{port}/version", timeout=0.5, verify=False)
                    if r.status_code == 200:
                        return True
                except Exception:
                    pass
                time.sleep(0.3)
            return False
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except Exception:
                    proc.kill()


def find_or_install_mihomo() -> Path:
    formal = not _prefetch_quiet() and threading.current_thread().name != "prefetch-mihomo"
    if formal and _MIHOMO_PREFETCH_STARTED.is_set() and not _MIHOMO_PREFETCH_FAILED:
        with _busy("wait mihomo prefetch"):
            _MIHOMO_PREFETCH_DONE.wait()
        pending = _FOLLOWUP_LOGS.pop("find_or_install_mihomo", None) or []
        _note_debug(
            f"replay | logs={len(pending)} | failed={_MIHOMO_PREFETCH_FAILED}",
            where="prefetch-mihomo",
        )
        if pending:
            sys.stdout.write("\n".join(pending) + "\n")
            sys.stdout.flush()
        cached = _FOLLOWUP_RESULT.get("find_or_install_mihomo")
        if isinstance(cached, Path) and cached.exists():
            return cached
        install_dir = Path(tempfile.gettempdir()) / "free-node-autotest-mihomo"
        binary = install_dir / ("mihomo.exe" if os.name == "nt" else "mihomo")
        if binary.exists():
            return binary
    # 优先使用已有的 Clash Verge 内核
    existing = Path(r"C:\Program Files\Clash Verge\verge-mihomo-alpha.exe")
    if existing.exists():
        print(f"[OK] proxy engine ready, starting latency test | package={existing.name}")
        return existing

    for name in ("mihomo", "clash-meta", "clash"):
        found = shutil.which(name)
        if found:
            print(
                f"[OK] proxy engine ready, starting latency test "
                f"| package={Path(found).name}-PATH"
            )
            return Path(found)

    install_dir = Path(tempfile.gettempdir()) / "free-node-autotest-mihomo"
    os.makedirs(str(install_dir), exist_ok=True)
    binary = install_dir / ("mihomo.exe" if os.name == "nt" else "mihomo")
    if binary.exists():
        packaged = sorted(
            item.name
            for item in install_dir.iterdir()
            if item.is_file()
            and item.suffix.lower() in {".gz", ".zip", ".7z"}
            and "mihomo" in item.name.lower()
        )
        extra = packaged[-1] if packaged else "cached"
        print(f"[OK] proxy engine ready, starting latency test | package={extra}")
        return binary

    system = platform.system().lower()
    machine = platform.machine().lower()
    if system == "darwin":
        os_token = "darwin"
    elif system == "android":
        os_token = "android"
    elif system == "linux":
        os_token = "linux"
    elif system == "windows":
        os_token = "windows"
    else:
        raise RuntimeError(f"unsupported OS for Mihomo download: {system}")
    if machine in {"x86_64", "amd64"}:
        arch_tokens = ["amd64"]
    elif machine in {"arm64", "aarch64", "armv8l", "armv8"}:
        arch_tokens = ["arm64-v8", "arm64"]
    elif machine in {"armv7l", "armv7", "arm"}:
        arch_tokens = ["armv7", "armv6"]
    else:
        raise RuntimeError(f"unsupported architecture for Mihomo download: {machine}")
    package = None
    for _attempt in range(4):
        package = _toolkit_fetch_package(
            "https://github.com/MetaCubeX/mihomo",
            install_dir,
            prefer=[os_token, *arch_tokens, "mihomo", r"v\d+\.", "gz", "zip", "7z"],
            verify_hash=True,
        )
        if package is not None:
            break
        time.sleep(2)
    if package is None:
        bundled = Path(__file__).resolve().parent / "vendor" / "mihomo-linux-amd64-compatible.gz"
        if bundled.is_file():
            print(f"[WARN] mihomo download failed, using bundled | file={bundled.name}")
            package = install_dir / bundled.name
            shutil.copy2(bundled, package)
        else:
            raise RuntimeError("no matching Mihomo release asset found")
    extracted = extract_mihomo_binary(package, install_dir)
    extracted.chmod(extracted.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    if extracted != binary:
        shutil.copy2(extracted, binary)
        binary.chmod(binary.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    def _smoke_bg() -> None:
        global _MIHOMO_SMOKE_OK
        try:
            _MIHOMO_SMOKE_OK = _mihomo_smoke_ok(binary)
        except Exception:
            _MIHOMO_SMOKE_OK = False
        finally:
            _MIHOMO_SMOKE_DONE.set()
    _MIHOMO_SMOKE_DONE.clear()
    threading.Thread(target=_smoke_bg, name="mihomo-smoke", daemon=True).start()
    print(f"[OK] proxy engine ready, starting latency test | package={package.name}")
    return binary


_CHECKSUM_TEXT: dict[str, str | None] = {}
_MIHOMO_PREFETCH_DONE = threading.Event()
_MIHOMO_PREFETCH_STARTED = threading.Event()
_MIHOMO_PREFETCH_FAILED = False
_MIHOMO_SMOKE_DONE = threading.Event()
_MIHOMO_SMOKE_OK = True


def _wait_scan_idle(limit: float = 180.0) -> None:
    deadline = time.time() + limit
    while time.time() < deadline:
        with _SCAN_BUSY_LOCK:
            busy = _SCAN_BUSY > 0
        if not busy:
            return
        time.sleep(0.4)


def _prefetch_checksum_pages(urls: list[str]) -> None:
    _wait_scan_idle()
    for url in urls:
        try:
            _fetch_checksum_text(url)
        except Exception:
            continue


def _fetch_checksum_text(url: str) -> str:
    if url in _CHECKSUM_TEXT:
        cached = _CHECKSUM_TEXT[url]
        if cached is None:
            raise RuntimeError("checksum missing")
        return cached
    try:
        response = requests.get(
            url,
            headers={"User-Agent": resolve_ua("ClashMeta")},
            timeout=min(8, SOURCE_TIMEOUT),
            verify=False,
            proxies=PROXIES,
        )
        response.raise_for_status()
        text = response.text
    except Exception:
        _CHECKSUM_TEXT[url] = None
        raise
    _CHECKSUM_TEXT[url] = text
    return text


_HASH_LEN = {32: "md5", 40: "sha1", 64: "sha256", 96: "sha384", 128: "sha512"}


def _hash_type(digest: str) -> str:
    item = str(digest or "").strip().lower()
    return _HASH_LEN.get(len(item), "")


def _hash_pair(digest: str) -> tuple[str, str] | None:
    item = str(digest or "").strip().lower()
    htype = _hash_type(item)
    if not htype or not re.fullmatch(r"[0-9a-f]+", item):
        return None
    return htype, item


def _merge_hash_pairs(rows: list[tuple[str, str]]) -> list[tuple[str, str]]:
    seen: set[tuple[str, str]] = set()
    out: list[tuple[str, str]] = []
    for htype, digest in rows:
        key = (htype, digest)
        if key in seen:
            continue
        seen.add(key)
        out.append(key)
    return out


def _checksums_from_text(text: str, filename: str) -> list[tuple[str, str]]:
    needle = filename.lower()
    found: list[tuple[str, str]] = []
    labeled = re.findall(
        r"(md5|sha-?1|sha-?256|sha-?384|sha-?512)\s*[:=]\s*([0-9a-f]{32,128})",
        text or "",
        re.I,
    )
    for raw_type, digest in labeled:
        pair = _hash_pair(digest)
        if pair:
            found.append(pair)
    for line in (text or "").splitlines():
        parts = line.strip().split()
        if len(parts) >= 2:
            left = _hash_pair(parts[0])
            right = _hash_pair(parts[-1])
            name_hit = needle in line.lower() or parts[-1].lstrip("*").lower().endswith(needle)
            if left and name_hit:
                found.append(left)
            elif right and name_hit:
                found.append(right)
        elif len(parts) == 1:
            pair = _hash_pair(parts[0])
            if pair and (not needle or needle in line.lower()):
                found.append(pair)
    compact = (text or "").strip()
    pair = _hash_pair(compact)
    if pair:
        found.append(pair)
    return _merge_hash_pairs(found)


def _parse_page_hashes(page_html: str) -> dict[str, list[tuple[str, str]]]:
    found: dict[str, list[tuple[str, str]]] = {}

    def _add(name: str, digest: str) -> None:
        pair = _hash_pair(digest)
        key = html.unescape(unquote(name)).strip().lower()
        if not pair or not key:
            return
        found.setdefault(key, [])
        if pair not in found[key]:
            found[key].append(pair)
        _HASH_BY_NAME.setdefault(key, [])
        if pair not in _HASH_BY_NAME[key]:
            _HASH_BY_NAME[key].append(pair)

    blob = page_html or ""
    for name, digest in re.findall(
        r'text-bold">([^<]+)</span>[\s\S]{0,2500}?(?:md5|sha-?1|sha-?256|sha-?384|sha-?512)\s*:?\s*([0-9a-f]{32,128})',
        blob,
        re.I,
    ):
        _add(name, digest)
    for name, digest in re.findall(
        r'releases/download/[^"\']+/([^"\'>?]+)["\'][\s\S]{0,2500}?(?:md5|sha-?1|sha-?256|sha-?384|sha-?512)\s*:?\s*([0-9a-f]{32,128})',
        blob,
        re.I,
    ):
        _add(name, digest)
    return found


def _lookup_hashes(url: str, extra_checksum_urls: list[str] | None = None) -> list[tuple[str, str]]:
    cached = _HASH_BY_URL.get(url) or _HASH_BY_URL.get(url.split("?", 1)[0])
    collected: list[tuple[str, str]] = list(cached or [])
    name = unquote(url.rstrip("/").rsplit("/", 1)[-1])
    if not name:
        return _merge_hash_pairs(collected)
    named = _HASH_BY_NAME.get(name.lower()) or []
    if named:
        return _merge_hash_pairs(list(collected) + list(named))
    if "://" not in url:
        extras = list(extra_checksum_urls or [])
        collected_rows = list(collected)
        seen: set[str] = set()
        for checksum_url in extras:
            if checksum_url in seen:
                continue
            seen.add(checksum_url)
            try:
                rows = _checksums_from_text(_fetch_checksum_text(checksum_url), name)
            except Exception:
                rows = []
            if rows:
                collected_rows.extend(rows)
                break
        merged = _merge_hash_pairs(collected_rows)
        if merged:
            _HASH_BY_NAME[name.lower()] = merged
        return merged
    folder = url.rsplit("/", 1)[0]
    extras = list(extra_checksum_urls or [])
    siblings = [
        url + suffix
        for suffix in (".md5", ".sha1", ".sha256", ".sha256sum", ".sha512", ".sha512sum")
    ]
    folder_sums = [
        f"{folder}/{item}"
        for item in (
            "checksums.txt",
            "checksums",
            "MD5SUMS",
            "SHA1SUMS",
            "SHA256SUMS",
            "SHA512SUMS",
            "sha256sums.txt",
            "sha256sums",
            "md5sums.txt",
        )
    ]
    # 发布页已给出的校验文件优先，命中后不再盲探 sidecar
    candidates = extras + folder_sums + siblings
    seen: set[str] = set()
    for checksum_url in candidates:
        if checksum_url in seen:
            continue
        seen.add(checksum_url)
        try:
            rows = _checksums_from_text(_fetch_checksum_text(checksum_url), name)
        except Exception:
            rows = []
        if rows:
            collected.extend(rows)
            break
    merged = _merge_hash_pairs(collected)
    if merged:
        _HASH_BY_URL[url] = merged
    return merged



def _confirm_downloaded_hash(path: Path) -> bool:
    name = path.name
    expected = list(_HASH_BY_NAME.get(name.lower()) or [])
    if not expected:
        for _wait in range(8):
            expected = _lookup_hashes(name, _LAST_CHECKSUM_LINKS)
            if expected:
                break
            time.sleep(1)
    expected = _merge_hash_pairs(expected)
    if not expected:
        print(f"[WARN] toolkit skip | reason=no hash | file={name}")
        return False
    data = path.read_bytes()
    for htype, want in expected:
        try:
            actual = hashlib.new(htype, data).hexdigest().lower()
        except Exception as exc:
            print(
                f"[WARN] toolkit hash mismatch | file={name} | type={htype} "
                f"| provided={want} | local= | reason={format_reason(exc)}"
            )
            continue
        if actual == want:
            print(f"[OK] toolkit hash verified | file={name} | {htype}={actual}")
            return True
        print(
            f"[WARN] toolkit hash mismatch | file={name} | type={htype} "
            f"| provided={want} | local={actual}"
        )
    return False


def verify_file_hashes(
    path: Path,
    expected: list[tuple[str, str]] | None,
    label: str = "",
) -> None:
    rows = _merge_hash_pairs(list(expected or []))
    if not rows:
        raise RuntimeError("no hash")
    data = path.read_bytes()
    mark = label or path.name
    last = "hash failed"
    for htype, want in rows:
        try:
            actual = hashlib.new(htype, data).hexdigest().lower()
        except Exception as exc:
            last = str(exc)
            print(
                f"[WARN] toolkit hash mismatch | file={mark} | type={htype} "
                f"| provided={want} | local= | reason={format_reason(exc)}"
            )
            continue
        if actual == want:
            print(f"[OK] toolkit hash verified | file={mark} | {htype}={actual}")
            return
        last = f"{htype} mismatch"
        print(
            f"[WARN] toolkit hash mismatch | file={mark} | type={htype} "
            f"| provided={want} | local={actual}"
        )
    path.unlink(missing_ok=True)
    print(f"[WARN] toolkit hash failed | file={mark}")
    raise RuntimeError(last)


def download_file(url: str, directory: Path) -> Path:
    target = directory / Path(url.split("?")[0]).name
    # 增加 verify=False
    with requests.get(url, stream=True, timeout=SOURCE_TIMEOUT, verify=False, proxies=PROXIES) as response:
        response.raise_for_status()
        with target.open("wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 512):
                if chunk:
                    file.write(chunk)
    return target


def extract_mihomo_binary(archive: Path, directory: Path) -> Path:
    if archive.suffix == ".gz" and not archive.name.endswith(".tar.gz"):
        target = directory / archive.name[:-3]
        data = archive.read_bytes()
        if len(data) < 32:
            raise RuntimeError("Compressed file ended before the end-of-stream marker was reached")
        raw = gzip.decompress(data)
        os.makedirs(str(directory), exist_ok=True)
        tmp = target.with_name(target.name + ".part")
        tmp.write_bytes(raw)
        if target.exists():
            target.unlink()
        tmp.replace(target)
        return target

    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as zipped:
            zipped.extractall(directory)
        for path in directory.rglob("*"):
            if path.is_file() and "mihomo" in path.name.lower():
                return path

    raise RuntimeError(f"unsupported Mihomo archive: {archive}")


class QuotedDumper(getattr(yaml, "CSafeDumper", yaml.SafeDumper)):
    pass


_QUOTE_BOOLS = {
    "true", "false", "yes", "no", "on", "off", "y", "n", "null", "~",
}
_RISKY_SCALAR = re.compile(
    r"^(?:"
    r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)"
    r"|[-+]?\d+:\d+(?::\d+(?:\.\d*)?)?"
    r"|[-+]?0[0-9]+"
    r")$"
)


def _needs_quote(text: str) -> bool:
    if text == "" or text.strip() != text:
        return True
    if text[0] in "-?:{}[]&*!#|>%@`'\",":
        return True
    if any(ch in text for ch in ":#[]{},"):
        return True
    if text.lower() in _QUOTE_BOOLS:
        return True
    if _RISKY_SCALAR.match(text):
        return True
    return False


def _represent_str(dumper: yaml.Dumper, data: str):
    style = "'" if _needs_quote(data) else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


QuotedDumper.add_representer(str, _represent_str)


_SEP_JUST_PRINTED = False


def dump_yaml(data: Any) -> str:
    text = yaml.dump(
        data,
        Dumper=QuotedDumper,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=10**9,
    )
    return _decode_name_escapes(text)


_RAW_FILE_INDEX: dict[str, dict[str, list[dict[str, Any]]]] = {}
_LAST_RAW_NODES: list[dict[str, Any]] = []
_RAW_WARM: dict[str, list[dict[str, Any]]] = {}
_RAW_WARM_META: tuple[str, str] = ("", "")
_RAW_WARM_DONE = threading.Event()
_CLASH_WARM: list[dict[str, Any]] = []
_RAW_WRITE_DONE = threading.Event()
_RAW_WRITE_DONE.set()
_RAW_WRITE_LOG = ""
_CLASH_WRITE_LOG = ""
_DEBUG_WRITE_LOG = ""


def _index_raw_nodes(items: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    buckets: dict[str, list[dict[str, Any]]] = {}
    for item in items:
        if not isinstance(item, dict):
            continue
        name = str(item.get("name") or "")
        if name.startswith("[") and "]" in name:
            key = name.split("]", 1)[0] + "] "
        else:
            continue
        buckets.setdefault(key, []).append(dict(item))
    return buckets


def write_raw_backup(proxies: list[dict[str, Any]]) -> None:
    os.makedirs(str(RAW_PATH.parent), exist_ok=True)
    reserved = set(_APK_KEY_SLOT.values())
    nodes = [
        dict(item)
        for item in proxies
        if isinstance(item, dict) and str(item.get("name") or "") not in reserved
    ]
    stored = _apk_keys_from_raw_files()
    stored.update(_APK_VERIFIED_KEYS)
    for kind, key in stored.items():
        if kind in _APK_KEY_SLOT and key:
            nodes.append(_apk_key_node(kind, key))
    names = [str(item.get("name") or "") for item in nodes]
    payload = {
        "mixed-port": 7890,
        "allow-lan": True,
        "mode": "rule",
        "log-level": "info",
        "ipv6": True,
        "unified-delay": True,
        "tcp-concurrent": True,
        "global-client-fingerprint": "chrome",
        "generated-by": "free-node-autotest-raw",
        "generated-at": datetime.now(timezone.utc).isoformat(),
        "proxies": [_export_proxy(item) if isinstance(item, dict) else item for item in nodes],
        "proxy-groups": [
            {
                "name": "URL-TEST",
                "type": "url-test",
                "proxies": names or ["DIRECT"],
                "url": TEST_URL,
                "interval": 120,
            }
        ],
        "rules": [
            "MATCH,URL-TEST",
        ],
    }
    rendered = dump_yaml(payload)
    raw_hist = history_named("raw")
    RAW_PATH.write_text(rendered, encoding="utf-8")
    raw_hist.write_text(rendered, encoding="utf-8")
    _record_yaml_debug("raw", RAW_PATH, rendered, len(nodes))
    grouped = _index_raw_nodes(nodes)
    _RAW_FILE_INDEX[str(RAW_PATH.resolve())] = grouped
    _RAW_FILE_INDEX[str(raw_hist.resolve())] = grouped
    global _LAST_RAW_NODES, _RAW_WARM, _RAW_WARM_META
    _LAST_RAW_NODES = [dict(item) for item in nodes]
    _RAW_WARM = {key: [dict(item) for item in group] for key, group in grouped.items()}
    _RAW_WARM_META = (raw_hist.name, history_file_stamp(raw_hist.name))
    global _RAW_WRITE_LOG
    _RAW_WRITE_LOG = (
        f"[WRITTEN] file=raw | path={RAW_PATH} | file=history/{raw_hist.name} | proxies={len(nodes)}"
    )



def _scored_line_from_row(row: tuple[dict[str, Any], str, int]) -> tuple[float, str]:
    item, name, delay = row
    _group, coords, code, via, hits = detect_geo(item)
    parts = health_score_parts(
        name, delay, coords, iso=code,
        server=str(item.get("server") or ""),
        port=str(item.get("port") or ""),
    )
    line = (
        f"score={parts['score']:.4f} "
        f"| latency={parts['latency']:.4f} "
        f"| time={delay}ms "
        f"| geo={parts['geo']:.4f} "
        f"| adj={parts['adj']:+.4f} "
        f"| stab={parts['stab']:.4f} "
        f"| hits={hits or via} | pick={via}:{code} "
        f"| km={parts['km']:.0f} | w={parts['w']:.4f} "
        f"| {name}"
    )
    return float(parts["score"]), line


def write_scored_history(
    proxies: list[dict[str, Any]],
    latencies: dict[str, int],
    metrics: list[ProxyMetric] | None = None,
) -> None:
    ranked: list[tuple[float, str]] = []
    leftover: list[tuple[dict[str, Any], str, int]] = []
    seen_names: set[str] = set()
    for proxy in proxies:
        if not isinstance(proxy, dict):
            continue
        item = dict(proxy)
        base = str(item.get("name") or "").strip() or "node"
        name = _unique_display_name(base, seen_names)
        item["name"] = name
        delay = int(latencies.get(name, 0) or latencies.get(base, 0) or 0)
        leftover.append((item, name, delay))
    if leftover:
        workers = _scan_worker_count(len(leftover))
        if workers <= 1 or len(leftover) < 80:
            ranked.extend(_scored_line_from_row(row) for row in leftover)
        else:
            with ThreadPoolExecutor(max_workers=min(8, workers)) as pool:
                ranked.extend(pool.map(_scored_line_from_row, leftover))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    global _SCORED_LINES

    def _visual_width(text: str) -> int:
        return len(text)

    tagged: list[tuple[str, str]] = []
    for _score, line in ranked:
        if not line:
            continue
        match = re.search(r"\| \[([^\]]+)\]", line)
        if match:
            key = match.group(1).strip() or "-"
        else:
            name = line.rsplit(" | ", 1)[-1] if " | " in line else line
            key = source_prefix_of(name)
            if key.startswith("[") and key.endswith("]"):
                key = key[1:-1]
            key = key.strip() or "-"
        tagged.append((key, line))
    target = 0
    for key, _line in tagged:
        target = max(target, _visual_width(f"[SCORED-{key}]"))
    target += 1
    rows: list[str] = []
    for key, line in tagged:
        dash_n = 1
        tag = f"[SCORED{'-' * dash_n}{key}]"
        while _visual_width(tag) < target:
            dash_n += 1
            tag = f"[SCORED{'-' * dash_n}{key}]"
        if any(ord(ch) > 127 for ch in key):
            dash_n = max(1, dash_n - 3)
            tag = f"[SCORED{'-' * dash_n}{key}]"
        rows.append(f"{tag} {line}")
    global _SCORED_PATH
    _SCORED_LINES = rows
    try:
        scored_path = Path(tempfile.gettempdir()) / "free-node-autotest-scored.log"
        scored_path.write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
        _SCORED_PATH = scored_path
        _SCORED_LINES = []
        rows.clear()
        tagged.clear()
        ranked.clear()
    except Exception:
        _SCORED_PATH = None


def write_debug_history() -> None:
    path = history_named("debug", "log")
    scored_n = len(_SCORED_LINES)
    scored_text = ""
    if _SCORED_PATH is not None and _SCORED_PATH.is_file():
        scored_text = _SCORED_PATH.read_text(encoding="utf-8")
        scored_n = scored_text.count("\n")
    elif _SCORED_LINES:
        scored_text = "\n".join(_SCORED_LINES) + "\n"
        scored_n = len(_SCORED_LINES)
    global _DEBUG_WRITE_LOG
    _DEBUG_WRITE_LOG = f"[WRITTEN] file=debug | path={path} | proxies={scored_n}"
    sys.stdout.flush()
    sys.stderr.flush()
    stamps = [f"{index}={ts}" for index, ts in enumerate(_RUN_STAMPS, start=1)]
    usages = [f"{index}={row}" for index, row in enumerate(_RUN_USAGE, start=1)]
    procs = [f"{index}={row}" for index, row in enumerate(_RUN_PROC, start=1)]
    queues = [f"{index}={row}" for index, row in enumerate(_RUN_QUEUE, start=1)]
    chunks = [
        "[STAMP] " + " | ".join(stamps),
        "[HOST] " + " | ".join(usages),
        "[PROC] " + " | ".join(procs),
        "[QUEUE] " + " | ".join(queues),
        "============================================================",
    ]
    if _SOURCE_SPANS:
        chunks.append("\n".join(_SOURCE_SPANS))
        chunks.append("============================================================")
    if _DEBUG_FILES:
        chunks.append("\n".join(_DEBUG_FILES))
        chunks.append("============================================================")
    if _DEBUG_NOTES:
        chunks.append("\n".join(_DEBUG_NOTES))
        chunks.append("============================================================")
    if scored_text:
        chunks.append(scored_text.rstrip("\n"))
    path.write_text("\n".join(chunks) + "\n", encoding="utf-8")
    _SCORED_LINES.clear()


def history_file_stamp(name: str) -> str:
    match = re.search(r"(\d{4})-(20\d{6})", name)
    if match:
       return match.group(2) + match.group(1)
    match = re.search(r"(20\d{6})-(\d{4})", name)
    if match:
        return match.group(1) + match.group(2)
    return ""


def _load_raw_index(path: Path) -> dict[str, list[dict[str, Any]]]:
    key = str(path.resolve())
    cached = _RAW_FILE_INDEX.get(key)
    if cached is not None:
        return cached
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception:
        _RAW_FILE_INDEX[key] = {}
        return {}
    items = data.get("proxies") if isinstance(data, dict) else None
    if not isinstance(items, list):
        _RAW_FILE_INDEX[key] = {}
        return {}
    index = _index_raw_nodes([item for item in items if isinstance(item, dict)])
    _RAW_FILE_INDEX[key] = index
    return index


def _latest_raw_path() -> tuple[str, Path] | None:
    ranked: list[tuple[str, Path]] = []
    if RAW_PATH.is_file():
        ranked.append((history_file_stamp(RAW_PATH.name) or "0", RAW_PATH))
    if HISTORY_DIR.is_dir():
        for path in HISTORY_DIR.glob("*raw*.yaml"):
            if "rawsrc" in path.name:
                continue
            stamp = history_file_stamp(path.name)
            if stamp:
                ranked.append((stamp, path))
    if not ranked:
        return None
    ranked.sort(reverse=True)
    return ranked[0]


def _load_clash_names() -> None:
    global _CLASH_WARM
    ranked: list[tuple[str, Path]] = []
    if HISTORY_DIR.is_dir():
        for path in HISTORY_DIR.glob("*clash*.yaml"):
            stamp = history_file_stamp(path.name)
            if stamp:
                ranked.append((stamp, path))
    if not ranked:
        return
    ranked.sort(reverse=True)
    try:
        data = yaml.safe_load(ranked[0][1].read_text(encoding="utf-8"))
    except Exception:
        return
    items = data.get("proxies") if isinstance(data, dict) else None
    if not isinstance(items, list):
        return
    _CLASH_WARM = [item for item in items if isinstance(item, dict)]


def _warmup_raw_index() -> None:
    global _RAW_WARM, _RAW_WARM_META
    try:
        latest = _latest_raw_path()
        if latest:
            stamp, path = latest
            index = _load_raw_index(path)
            _RAW_WARM = {key: [dict(item) for item in group] for key, group in index.items()}
            _RAW_WARM_META = (path.name, stamp)
    except Exception as exc:
        _note_debug(exc, where="raw-warm")
        _RAW_WARM = {}
        _RAW_WARM_META = ("", "")
    finally:
        _RAW_WARM_DONE.set()


def start_raw_warmup() -> None:
    _RAW_WARM_DONE.clear()
    worker = threading.Thread(target=_warmup_raw_index, name="raw-warm", daemon=True)
    worker.start()


def _source_is_toolkit(source: dict[str, Any]) -> bool:
    for item in _source_queue(source):
        spec = _item_spec(item, source)
        if str(spec.get("url") or "").startswith("discover:toolkit:"):
            return True
    return False


def _prefetch_pull(url: str, user_agent: str = "", referer: str = "", source: str = "") -> None:
    try:
        fetch_text(
            url,
            user_agent=user_agent,
            referer=referer,
            timeout=CFG_FETCH_TIMEOUT,
            retries=CFG_FETCH_RETRIES,
            count_fail=False,
        )
    except Exception as exc:
        _note_debug(exc, where="prefetch", url=url, source=source)
        return


def _prefetch_one_source(source: dict[str, Any]) -> None:
    _PREFETCH_QUIET.on = True
    try:
        main_count = len(_primary_items(source))
        for item_index, item in enumerate(_source_queue(source)):
            if item_index >= main_count + 8:
                break
            spec = _item_spec(item, source)
            url = spec["url"]
            if url.startswith("discover:toolkit:"):
                continue
            ua = spec.get("user_agent") or ""
            ref = spec.get("referer") or ""
            prefer = spec.get("prefer") or ""
            exclude = spec.get("exclude") or ""
            bare_link = spec.get("bare_link") or ""
            try:
                if url.startswith("discover:article:"):
                    links = discover_article(url[len("discover:article:"):], prefer=prefer, bare_link=bare_link)
                elif url.startswith("discover:sublink:"):
                    links = discover_sublink(
                        url[len("discover:sublink:"):],
                        prefer=prefer,
                        exclude=exclude,
                        bare_link=bare_link,
                    )
                else:
                    links = [url]
            except Exception as exc:
                _note_debug(
                    exc,
                    where="prefetch",
                    url=url,
                    source=source_bracket(source),
                )
                continue
            pending = unique_ordered(links)
            if not pending:
                continue
            pool = _PREFETCH_PULL_POOL
            label = source_bracket(source)
            if pool is None:
                for link in pending:
                    _prefetch_pull(link, ua, ref, source=label)
                continue
            futs = [pool.submit(_prefetch_pull, link, ua, ref, label) for link in pending]
            for fut in futs:
                try:
                    fut.result()
                except Exception as exc:
                    _note_debug(exc, where="prefetch", source=label)
                    continue
    finally:
        _PREFETCH_QUIET.on = False


def _prefetch_sources() -> None:
    jobs = [source for source in SOURCE_GROUPS if not _source_is_toolkit(source)]
    if not jobs:
        return
    workers = _adapt_workers("io", min(max(8, len(jobs)), CFG_FETCH_WORKERS))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(_prefetch_one_source, source) for source in jobs]
        for fut in futs:
            try:
                fut.result()
            except Exception:
                continue


def _prefetch_toolkit_assets() -> None:
    _PREFETCH_QUIET.on = True
    try:
        os.makedirs(str(_PREFETCH_DIR), exist_ok=True)
        jobs = []
        for source in SOURCE_GROUPS:
            if source.get("prefetch") is False:
                continue
            if not source.get("prefetch") and not _source_is_toolkit(source):
                continue
            jobs.append(source)
        def _run_mihomo() -> None:
            global _MIHOMO_PREFETCH_FAILED
            started = time.time()
            _MIHOMO_PREFETCH_STARTED.set()
            _note_debug("started", where="prefetch-mihomo")
            chunks: list[str] = []
            _LOG_CAPTURE.buf = chunks
            token = _CAPTURE_BUF.set(chunks)
            try:
                result = find_or_install_mihomo()
                if not isinstance(result, Path) or not result.exists():
                    time.sleep(3)
                    result = find_or_install_mihomo()
                _FOLLOWUP_RESULT["find_or_install_mihomo"] = result
                if not isinstance(result, Path) or not result.exists():
                    _MIHOMO_PREFETCH_FAILED = True
            except Exception as exc:
                _note_debug(exc, where="prefetch-mihomo")
                result = None
                for _retry in range(2):
                    try:
                        time.sleep(4)
                        result = find_or_install_mihomo()
                        break
                    except Exception as retry_exc:
                        _note_debug(retry_exc, where="prefetch-mihomo")
                        result = None
                _FOLLOWUP_RESULT["find_or_install_mihomo"] = result
                if not isinstance(result, Path) or not result.exists():
                    _MIHOMO_PREFETCH_FAILED = True
            finally:
                _LOG_CAPTURE.buf = None
                _CAPTURE_BUF.reset(token)
            lines = _capture_chunks_to_lines(chunks)
            _FOLLOWUP_LOGS["find_or_install_mihomo"] = lines
            _note_debug(
                f"done | failed={_MIHOMO_PREFETCH_FAILED} | logs={len(lines)} | elapsed={time.time()-started:.1f}s",
                where="prefetch-mihomo",
            )
            _MIHOMO_PREFETCH_DONE.set()

        mihomo = threading.Thread(target=_run_mihomo, name="prefetch-mihomo", daemon=True)
        mihomo.start()

        def _run_followups() -> None:
            ordered = _toolkit_followup_steps()
            have = {getattr(step, "__name__", "") for step in ordered}
            for extra in (prepare_geo_score,):
                if extra.__name__ not in have:
                    ordered.append(extra)
            ordered = [step for step in ordered if step is not find_or_install_mihomo]
            for step in ordered:
                chunks: list[str] = []
                _LOG_CAPTURE.buf = chunks
                try:
                    result = step()
                    _FOLLOWUP_RESULT[getattr(step, "__name__", str(step))] = result
                except Exception:
                    result = None
                finally:
                    _LOG_CAPTURE.buf = None
                lines = _capture_chunks_to_lines(chunks)
                name = getattr(step, "__name__", str(step))
                _FOLLOWUP_LOGS[name] = lines
                _note_debug(f"done | logs={len(lines)}", where=f"prefetch-{name}")

        follow = threading.Thread(target=_run_followups, name="prefetch-followup", daemon=True)
        follow.start()
        workers = max(1, len(jobs))
        if jobs:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futs = [pool.submit(_prefetch_toolkit_source, source) for source in jobs]
                for fut in futs:
                    try:
                        fut.result()
                    except Exception:
                        continue
        follow.join(timeout=180)
        mihomo.join(timeout=180)
    finally:
        _PREFETCH_QUIET.on = False


def _toolkit_followup_steps() -> list:
    try:
        text = Path(__file__).read_text(encoding="utf-8")
    except Exception:
        text = ""
    skip = {
        "collect_proxies",
        "benchmark_proxies",
        "main",
        "start_prefetch",
        "_prefetch_toolkit_assets",
        "_prefetch_toolkit_source",
        "_run_toolkit_item",
        "_toolkit_followup_steps",
        "_toolkit_fetch_package",
        "_toolkit_iter_packages",
    }
    found: list[tuple[int, Any]] = []
    seen: set[str] = set()
    for name, obj in list(globals().items()):
        if name in skip or not callable(obj):
            continue
        try:
            body = inspect.getsource(obj)
        except Exception:
            continue
        if "_toolkit_fetch_package" not in body and "_toolkit_iter_packages" not in body:
            continue
        match = re.search(rf"(?<!def )\b{re.escape(name)}\(", text)
        if not match:
            continue
        if name in seen:
            continue
        seen.add(name)
        found.append((match.start(), obj))
    found.sort(key=lambda item: item[0])
    return [item[1] for item in found]


def _capture_chunks_to_lines(chunks: list[str]) -> list[str]:
    text = "".join(chunks)
    if text.endswith("\n"):
        parts = text.split("\n")[:-1]
    else:
        parts = text.split("\n")
    return [line for line in parts if line]


def _flush_toolkit_job_logs(job: dict[str, Any], printed: list[int]) -> None:
    chunks = job.get("chunks")
    if chunks is not None:
        lines = _capture_chunks_to_lines(list(chunks))
    else:
        lines = list(job.get("logs") or [])
    if printed[0] < len(lines):
        for line in lines[printed[0]:]:
            print(line)
        printed[0] = len(lines)
        if not job.get("done"):
            _arm_download_front()


def _take_toolkit_job(source: dict[str, Any]) -> dict[str, Any] | None:
    key = source_label(source)
    printed = [0]
    started = time.time()
    while time.time() - started < 120:
        with _TOOLKIT_JOB_LOCK:
            job = _TOOLKIT_JOBS.get(key)
        if job:
            break
        time.sleep(0.1)
    else:
        return None
    while True:
        with _TOOLKIT_JOB_LOCK:
            job = _TOOLKIT_JOBS.get(key) or job
        _flush_toolkit_job_logs(job, printed)
        if job.get("done"):
            if job.get("failed"):
                return None
            return job
        event = job.get("event")
        with _busy(f"wait toolkit prefetch | source={key}"):
            if event is not None:
                event.wait(timeout=1)
            else:
                time.sleep(0.15)


def _prefetch_toolkit_source(source: dict[str, Any]) -> None:
    key = source_label(source)
    event = threading.Event()
    chunks: list[str] = []
    packed: dict[str, Any] = {}
    failed = False
    with _TOOLKIT_JOB_LOCK:
        _TOOLKIT_JOBS[key] = {
            "event": event,
            "done": False,
            "chunks": chunks,
            "logs": [],
            "packed": {},
        }
    _LOG_CAPTURE.buf = chunks
    token = _CAPTURE_BUF.set(chunks)
    _PREFETCH_QUIET.on = True
    try:
        for item in _source_queue(source):
            spec = _item_spec(item, source)
            if not str(spec.get("url") or "").startswith("discover:toolkit:"):
                continue
            packed = _run_toolkit_item(source, spec, set())
            break
    except Exception:
        packed = packed or {}
        failed = True
    else:
        failed = not bool(packed.get("ok") or packed.get("direct") or packed.get("candidates"))
    finally:
        _LOG_CAPTURE.buf = None
        _CAPTURE_BUF.reset(token)
        _PREFETCH_QUIET.on = False
        with _TOOLKIT_JOB_LOCK:
            logs = _capture_chunks_to_lines(chunks)
            _TOOLKIT_JOBS[key] = {
                "event": event,
                "done": True,
                "failed": failed,
                "logs": logs,
                "packed": packed,
            }
        event.set()
        _note_debug(
            f"done | failed={failed} | logs={len(logs)} | ok={bool(packed.get('ok'))}",
            where="prefetch-toolkit",
            source=key,
        )


def start_prefetch() -> None:
    if not getattr(start_prefetch, "_watch", False):
        start_prefetch._watch = True
        threading.Thread(target=_busy_watch, name="busy-watch", daemon=True).start()
    global _PREFETCH_PULL_POOL
    if _PREFETCH_PULL_POOL is None:
        _PREFETCH_PULL_POOL = ThreadPoolExecutor(
            max_workers=CFG_FETCH_WORKERS,
            thread_name_prefix="pref-pull",
        )
    threading.Thread(target=_prefetch_toolkit_assets, name="prefetch-toolkit", daemon=True).start()
    threading.Thread(target=_prefetch_sources, name="prefetch-sources", daemon=True).start()


def load_previous_source_proxies(
    source: dict[str, Any],
) -> tuple[list[dict[str, Any]], str, str]:
    prefix = source_tag(source)
    if not prefix:
        return [], "", ""
    _RAW_WARM_DONE.wait(timeout=90)
    found = _RAW_WARM.get(prefix) or []
    if found:
        name, stamp = _RAW_WARM_META
        return [dict(item) for item in found], f"history/{name}", stamp
    # latest raw may lack this source after a failed run; walk back
    ranked: list[tuple[str, Path]] = []
    if RAW_PATH.is_file():
        ranked.append((history_file_stamp(RAW_PATH.name) or "0", RAW_PATH))
    if HISTORY_DIR.is_dir():
        for path in HISTORY_DIR.glob("*raw*.yaml"):
            if "rawsrc" in path.name:
                continue
            stamp = history_file_stamp(path.name)
            if stamp:
                ranked.append((stamp, path))
    ranked.sort(reverse=True)
    for stamp, path in ranked[:12]:
        index = _load_raw_index(path)
        found = [dict(item) for item in index.get(prefix, [])]
        if found:
            return found, f"history/{path.name}", stamp
    # history miss: try vendor backups in name order
    vendor = Path(__file__).resolve().parent / "vendor"
    if vendor.is_dir():
        for path in sorted(vendor.glob("*raw*.yaml")):
            index = _load_raw_index(path)
            found = [dict(item) for item in index.get(prefix, [])]
            if found:
                stamp = history_file_stamp(path.name) or ""
                return found, f"vendor/{path.name}", stamp
    return [], "", ""


def write_benchmark_config(path: Path, proxies: list[dict[str, Any]], controller_port: int) -> None:
    names = [str(proxy["name"]) for proxy in proxies]
    config = {
        "mixed-port": find_free_port(),
        "allow-lan": False,
        "mode": "rule",
        "log-level": "warning",
        "external-controller": f"127.0.0.1:{controller_port}",
        "proxies": proxies,
        "proxy-groups": [
            {
                "name": "BENCHMARK",
                "type": "select",
                "proxies": names or ["DIRECT"],
            }
        ],
        "rules": ["MATCH,BENCHMARK"],
    }
    path.write_text(dump_yaml(config), encoding="utf-8")


def wait_for_controller(
    controller_url: str,
    process: subprocess.Popen[str],
    logs: list[str] | None = None,
) -> None:
    deadline = time.time() + CONTROLLER_READY_SEC
    while time.time() < deadline:
        blob = "".join(logs or [])
        if "Parse config error" in blob or "level=fatal" in blob:
            raise RuntimeError("Mihomo exited before controller became ready")
        if process.poll() is not None:
            raise RuntimeError("Mihomo exited before controller became ready")
        try:
            response = requests.get(
                f"{controller_url}/version",
                timeout=min(1.0, CONTROLLER_READY_STEP + 0.4),
                verify=False,
            )
            if response.status_code == 200:
                return
        except Exception:
            pass
        time.sleep(CONTROLLER_READY_STEP)
    blob = "".join(logs or [])
    if process.poll() is not None or "Parse config error" in blob or "level=fatal" in blob:
        raise RuntimeError("Mihomo exited before controller became ready")
    raise RuntimeError("Mihomo controller did not become ready")


def _stop_process(process: subprocess.Popen[str] | None = None) -> None:
    if process is None:
        return
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()


def _start_mihomo_for_batch(
    engine: Path,
    temp_dir: Path,
    config_path: Path,
    controller_url: str,
    controller_port: int,
    proxies: list[dict[str, Any]],
    branch: str = "1",
) -> tuple[subprocess.Popen[str] | None, str]:
    write_benchmark_config(config_path, proxies, controller_port)
    process = subprocess.Popen(
        [str(engine), "-d", str(temp_dir), "-f", str(config_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    logs: list[str] = []

    def _pump() -> None:
        handle = process.stdout
        if handle is None:
            return
        try:
            for line in handle:
                logs.append(line)
                if "Parse config error" in line or "level=fatal" in line:
                    break
        except Exception:
            return

    reader = threading.Thread(target=_pump, daemon=True)
    reader.start()
    try:
        wait_for_controller(controller_url, process, logs)
        return process, ""
    except Exception as exc:
        rc = process.poll()
        _stop_process(process)
        reader.join(timeout=1)
        message = f"{exc}\n{''.join(logs)}"
        return None, message


def _mihomo_reason(error: str) -> str:
    blob = re.sub(r"\s+", " ", str(error or "")).strip()
    fatals = re.findall(r'level=(?:fatal|error)\s+msg="([^"]+)"', blob, re.I)
    if fatals:
        reason = fatals[-1]
    else:
        msgs = [
            item
            for item in re.findall(r'msg="([^"]+)"', blob)
            if "Start initial configuration" not in item
        ]
        reason = msgs[-1] if msgs else blob
    if "invalid REALITY" in reason:
        reason = "invalid REALITY public key"
    elif len(reason) > 180:
        reason = reason[:177] + "..."
    return reason


def _repair_proxy_from_reason(
    proxy: dict[str, Any], reason: str
) -> tuple[dict[str, Any] | None, list[str]]:
    item = dict(proxy)
    changed: list[str] = []
    text = str(reason or "")
    low = text.lower()
    if "unset fields: down, up" in low or "unset fields: up, down" in low:
        if not item.get("up"):
            item["up"] = "50 Mbps"
            changed.append("up")
        if not item.get("down"):
            item["down"] = "100 Mbps"
            changed.append("down")
    if "chacha20-poly1305" in low and "ietf" not in str(item.get("cipher") or "").lower():
        cipher = str(item.get("cipher") or "")
        if cipher.replace("_", "-").lower() == "chacha20-poly1305":
            item["cipher"] = "chacha20-ietf-poly1305"
            changed.append("cipher")
    if "dialer-proxy" in low and "not found" in low and "dialer-proxy" in item:
        item.pop("dialer-proxy", None)
        changed.append("dialer-proxy")
    if not changed:
        return None, []
    return item, changed


def _flatten_metrics(items: Any) -> list[ProxyMetric]:
    flat: list[ProxyMetric] = []
    stack = list(items) if isinstance(items, (list, tuple)) else [items]
    while stack:
        cur = stack.pop(0)
        if isinstance(cur, ProxyMetric):
            flat.append(cur)
        elif isinstance(cur, (list, tuple)):
            stack[0:0] = list(cur)
    return flat


def _benchmark_batch(
    engine: Path,
    temp_dir: Path,
    config_path: Path,
    controller_url: str,
    controller_port: int,
    proxies: list[dict[str, Any]],
    branch: str = "1",
) -> list[ProxyMetric]:
    global _TEST_DONE
    if not proxies:
        return []
    work = Path(tempfile.mkdtemp(prefix="batch-", dir=str(temp_dir)))
    local_config = work / "benchmark.yaml"
    local_port = find_free_port()
    local_url = f"http://127.0.0.1:{local_port}"
    process = None
    error = ""
    leftover: list[dict[str, Any]] = []
    kept: list[ProxyMetric] = []
    started = False
    global _BENCH_INUSE
    with _BENCH_SLOTS:
        with _BENCH_INUSE_LOCK:
            _BENCH_INUSE += 1
        _busy_token = time.time()
        with _BUSY_LOCK:
            _BUSY[threading.get_ident()] = (_busy_token, f"bench | branch={{{branch}}} | size={len(proxies)}")
        try:
            process, error = _start_mihomo_for_batch(
                engine, work, local_config, local_url, local_port, proxies, branch=branch
            )
            if process is not None:
                started = True
                try:
                    kept, leftover = run_delay_tests(local_url, proxies, branch=branch)
                finally:
                    _stop_process(process)
        finally:
            with _BENCH_INUSE_LOCK:
                _BENCH_INUSE = max(0, _BENCH_INUSE - 1)
            with _BUSY_LOCK:
                current = _BUSY.get(threading.get_ident())
                if current and current[0] == _busy_token:
                    _BUSY.pop(threading.get_ident(), None)
    if started:
        if leftover:
            return kept + _benchmark_reshard(
                engine, temp_dir, config_path, controller_url, controller_port, leftover, branch
            )
        return kept

    if len(proxies) == 1:
        bad = proxies[0]
        reason = _mihomo_reason(error)
        fixed, fields = _repair_proxy_from_reason(bad, reason)
        if fixed:
            _bench_log(
                f"[REPAIR] name={bad.get('name')} {{{branch}}} "
                f"| fields={','.join(fields)}"
            )
            process2, error2 = _start_mihomo_for_batch(
                engine, work, local_config, local_url, local_port, [fixed], branch=branch
            )
            if process2 is not None:
                try:
                    repaired, extra = run_delay_tests(local_url, [fixed], branch=branch)
                    if extra:
                        return repaired + _benchmark_reshard(
                            engine, temp_dir, config_path, controller_url, controller_port, extra, branch
                        )
                    return repaired
                finally:
                    _stop_process(process2)
            reason = _mihomo_reason(error2) or reason
        _bench_log(
            f"[DROP] name={bad.get('name')} {{{branch}}} "
            f"| server={bad.get('server')}:{bad.get('port')} | reason={reason or 'mihomo start failed'}"
        )
        with _TEST_LOCK:
            _DROP_NAMES.append(str(bad.get("name") or ""))
            _TEST_DONE += 1
        return []

    parts_n = _engine_parts(len(proxies))
    size = (len(proxies) + parts_n - 1) // parts_n
    chunks = [proxies[i:i + size] for i in range(0, len(proxies), size)]
    ids = [_alloc_branch() for _ in chunks]
    bits = " + ".join(f"{len(chunk)} {{{child}}}" for chunk, child in zip(chunks, ids))
    _bench_log(
        f"[WARN] batch start failed | size={len(proxies)} {{{branch}}} | split={bits}"
    )
    parts: list[list[ProxyMetric]] = [[] for _ in chunks]

    def _run(index: int, chunk: list[dict[str, Any]], child: str) -> None:
        parts[index] = _benchmark_batch(
            engine, temp_dir, config_path, controller_url, controller_port, chunk, branch=child
        )

    workers = [
        threading.Thread(target=_run, args=(index, chunk, child))
        for index, (chunk, child) in enumerate(zip(chunks, ids))
    ]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    return _flatten_metrics(parts)


def _engine_parts(n: int) -> int:
    if n <= 1:
        return 1
    if n <= _BENCH_LIMIT:
        return n
    return _BENCH_LIMIT


def _benchmark_reshard(
    engine: Path,
    temp_dir: Path,
    config_path: Path,
    controller_url: str,
    controller_port: int,
    proxies: list[dict[str, Any]],
    branch: str,
) -> list[ProxyMetric]:
    if branch != "1":
        _FIRST_HUNDRED.wait(timeout=90)
    if len(proxies) <= _BENCH_SPLIT_AT:
        return _benchmark_batch(
            engine, temp_dir, config_path, controller_url, controller_port, proxies, branch=branch
        )
    parts_n = _engine_parts(len(proxies))
    size = (len(proxies) + parts_n - 1) // parts_n
    chunks = [proxies[i:i + size] for i in range(0, len(proxies), size)]
    ids = [_alloc_branch() for _ in chunks]
    bits = " + ".join(f"{len(chunk)} {{{child}}}" for chunk, child in zip(chunks, ids))
    _bench_log(
        f"[WARN] batch reshard | size={len(proxies)} {{{branch}}} | split={bits}"
    )
    out: list[list[ProxyMetric]] = [[] for _ in chunks]

    def _run(index: int, chunk: list[dict[str, Any]], child: str) -> None:
        out[index] = _benchmark_batch(
            engine, temp_dir, config_path, controller_url, controller_port, chunk, branch=child
        )

    workers = [
        threading.Thread(target=_run, args=(index, chunk, child))
        for index, (chunk, child) in enumerate(zip(chunks, ids))
    ]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    return _flatten_metrics(out)



def _resolve_mihomo_engine(engine: Path) -> Path:
    """Wait for the background smoke test; swap to bundled if it failed."""
    if not _MIHOMO_SMOKE_DONE.is_set():
        _MIHOMO_SMOKE_DONE.wait(timeout=30)
    if _MIHOMO_SMOKE_OK:
        return engine
    bundled = Path(__file__).resolve().parent / "vendor" / "mihomo-linux-amd64-compatible.gz"
    if not bundled.is_file():
        raise RuntimeError("Mihomo failed to start and no bundled fallback")
    print(f"[WARN] mihomo start failed, using bundled | file={bundled.name}")
    install_dir = engine.parent
    fallback = install_dir / bundled.name
    shutil.copy2(bundled, fallback)
    extracted = extract_mihomo_binary(fallback, install_dir)
    extracted.chmod(extracted.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    if extracted != engine:
        shutil.copy2(extracted, engine)
        engine.chmod(engine.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    if not _mihomo_smoke_ok(engine):
        raise RuntimeError("bundled Mihomo also failed to start")
    return engine


def benchmark_proxies(proxies: list[dict[str, Any]]) -> list[ProxyMetric]:
    global _SEP_JUST_PRINTED
    if not proxies:
        return []

    engine = _resolve_mihomo_engine(find_or_install_mihomo())
    _SEP_JUST_PRINTED = False
    print_sep()
    with tempfile.TemporaryDirectory(prefix="free-node-autotest-") as temp_name:
        temp_dir = Path(temp_name)
        config_path = temp_dir / "benchmark.yaml"
        controller_port = find_free_port()
        controller_url = f"http://127.0.0.1:{controller_port}"
        global _DROP_NAMES, _TEST_TOTAL, _TEST_DONE, _BRANCH_NEXT
        _DROP_NAMES = []
        _TEST_TOTAL = len(proxies)
        _TEST_DONE = 0
        _BRANCH_NEXT = 2
        batch = list(proxies)
        if len(batch) > _BENCH_SPLIT_AT:
            metrics = _flatten_metrics(
                _benchmark_reshard(
                    engine, temp_dir, config_path, controller_url, controller_port, batch, branch="1"
                )
            )
        else:
            metrics = _flatten_metrics(
                _benchmark_batch(
                    engine, temp_dir, config_path, controller_url, controller_port, batch, branch="1"
                )
            )
        if _DROP_NAMES:
            tallies: dict[str, int] = {}
            order: list[str] = []
            for item in _DROP_NAMES:
                key = source_prefix_of(item)
                if key not in tallies:
                    tallies[key] = 0
                    order.append(key)
                tallies[key] += 1
            bits = [f"{key} × {tallies[key]}" for key in order]
            text = " | ".join(bits)
            if len(text) > 400:
                text = text[:397] + "..."
            print(f"[DROP] dropped={len(_DROP_NAMES)} | {text}")
        _DROP_NAMES = []
        _SEP_JUST_PRINTED = False
        print_sep()
        if not metrics:
            raise RuntimeError("Mihomo benchmark produced no live proxies")
        return metrics


def run_delay_tests(controller_url: str, proxies: list[dict[str, Any]], branch: str = "1") -> tuple[list[ProxyMetric], list[dict[str, Any]]]:
    workers = max(1, min(MAX_WORKERS, len(proxies)))
    metrics: list[ProxyMetric] = []
    leftover: list[dict[str, Any]] = []
    pending = dict.fromkeys(id(proxy) for proxy in proxies)
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(test_single_proxy, controller_url, proxy): proxy
            for proxy in proxies
        }
        global _TEST_DONE
        for completed, future in enumerate(as_completed(futures), start=1):
            proxy = futures[future]
            pending.pop(id(proxy), None)
            metric = None
            try:
                metric = future.result()
            except Exception:
                _DROP_NAMES.append(str(proxy.get("name") or ""))
            if metric:
                metrics.append(metric)
            with _TEST_LOCK:
                _TEST_DONE += 1
                rest = max(0, _TEST_TOTAL - _TEST_DONE)
                size = len(futures)
                should_print = completed % 100 == 0 or (size < 100 and completed == size)
            if should_print:
                _bench_log(
                    f"[TEST] {{{branch}}} tested={completed}/{len(futures)} "
                    f"| kept={len(metrics)} | rest={rest}"
                )
                if completed >= 100 and len(futures) > 500:
                    _FIRST_HUNDRED.set()
            with _BENCH_INUSE_LOCK:
                alone = _BENCH_INUSE <= 1
            if (
                alone
                and rest > _BENCH_SPLIT_AT
                and len(pending) > _BENCH_SPLIT_AT
                and completed != len(futures)
            ):
                leftover = [item for item in proxies if id(item) in pending]
                for item in leftover:
                    pending.pop(id(item), None)
                with _TEST_LOCK:
                    _TEST_DONE = max(0, _TEST_DONE - len(leftover))
                executor.shutdown(wait=False, cancel_futures=True)
                break
    return metrics, leftover


def test_single_proxy(controller_url: str, proxy: dict[str, Any]) -> ProxyMetric | None:
    name = str(proxy["name"])
    url = (
        f"{controller_url}/proxies/{quote(name, safe='')}/delay"
        f"?timeout={LATENCY_TIMEOUT_MS}&url={quote(TEST_URL, safe='')}"
    )
    response = requests.get(url, timeout=(LATENCY_TIMEOUT_MS / 1000) + 3, verify=False)
    if response.status_code != 200:
        return None
    data = response.json()
    latency = int(data.get("delay", 0))
    if latency <= 0 or latency > LATENCY_TIMEOUT_MS:
        return None
    with _TEST_LOCK:
        _LAT_TABLE[name] = latency
    return build_proxy_metric(proxy, latency)



_GEO_ANCHOR = (28.99775, 126.90985)  # midpoint of Hong Kong and Tokyo
_GEOIP_READER = None
_GEO_DECAY_KM = 1500.0
_GEO_WEIGHT = 160.0
_GEO_BLOCK = {"CN", "RU", "IR"}
_GEO_BLOCK_PENALTY = -5.0
_GEO_ISO_MUL = {"KR": 0.5, "US": 0.2}
_GEO_ISO_ADD = {"HK": 40.0, "JP": 35.0}
_SCORE_LAT_NUM = 2500.0
_GEO_ANYCAST = (
    "cloudflare", "1.1.1.1", "1.0.0.1", "8.8.8.8", "8.8.4.4",
    "google.com", "gstatic", "googleapis", "fastly", "akamai",
    "cloudfront.net", "edgekey.net", "workers.dev", "pages.dev",
    "azureedge.net", "trafficmanager.net",
)
_GEO_COORDS: dict[str, tuple[float, float]] = {}
_GEO_HOST_MARKS = (
    ("HK", ("hkg", "hongkong", "hong-kong", ".hk")),
    ("JP", ("nrt", "hnd", "kix", "fuk", "tyo", "tokyo", "osaka", "japan", ".jp")),
    ("SG", ("sin", "singapore", ".sg")),
    ("KR", ("icn", "sel", "seoul", "korea", ".kr")),
    ("TW", ("tpe", "taiwan", ".tw")),
    ("CN", ("szx", "can", "sha", "pek", "shenzhen", "guangzhou", ".cn")),
    ("US", ("sfo", "lax", "sjc", "sea", "iad", "ewr", "nyc", "dfw", "ord", "usa", ".us")),
    ("DE", ("fra", "frankfurt", ".de")),
    ("GB", ("lhr", "lon", "london", ".uk", ".gb")),
    ("NL", ("ams", "amsterdam", ".nl")),
    ("FR", ("cdg", "paris", ".fr")),
    ("AU", ("syd", "sydney", ".au")),
)
_GEO_GROUP = {"HK", "JP", "US", "SG"}


def _proxy_hosts(proxy: dict[str, Any]) -> list[str]:
    hosts: list[str] = []
    for key in ("server", "servername", "sni", "host"):
        value = str(proxy.get(key) or "").strip().lower()
        if value:
            hosts.append(value)
    for opt_key in ("ws-opts", "ws_opts", "reality-opts", "reality_opts", "grpc-opts", "http-opts"):
        opts = proxy.get(opt_key)
        if not isinstance(opts, dict):
            continue
        for key in ("servername", "host", "sni"):
            value = str(opts.get(key) or "").strip().lower()
            if value:
                hosts.append(value)
        headers = opts.get("headers")
        if isinstance(headers, dict):
            value = str(headers.get("Host") or headers.get("host") or "").strip().lower()
            if value:
                hosts.append(value)
    out: list[str] = []
    seen: set[str] = set()
    for item in hosts:
        item = item.split("/")[0].split(":")[0].strip(".")
        if item and item not in seen:
            seen.add(item)
            out.append(item)
    return out


def _geo_is_anycast(host: str) -> bool:
    return any(mark in host for mark in _GEO_ANYCAST)


def _iso_geo(iso: str) -> tuple[str, tuple[float, float] | None, str]:
    if not _GEO_COORDS:
        _ensure_geo_coords()
    code = str(iso or "").strip().upper()
    if code in {"UK"}:
        code = "GB"
    if code in _GEO_BLOCK:
        return "OTHER", None, code
    coords = _GEO_COORDS.get(code)
    group = code if code in _GEO_GROUP else "OTHER"
    return group, coords, code


def _lookup_ip_geo(addr: str) -> tuple[str, tuple[float, float] | None, str] | None:
    reader = _GEOIP_READER
    if reader is None:
        return None
    try:
        rec = reader.get(addr)
    except Exception:
        return None
    if not rec:
        return None
    country = rec.get("country") if isinstance(rec, dict) else None
    iso = ""
    if isinstance(country, dict):
        iso = str(country.get("iso_code") or "")
    if not iso and isinstance(rec, dict):
        iso = str(rec.get("iso_code") or rec.get("code") or "")
    if not iso:
        return None
    group, coords, code = _iso_geo(iso)
    return group, coords, code


_NAME_EXTRA: list[tuple[str, re.Pattern[str]]] = []


def _flag_chars(code: str) -> str:
    code = str(code or "").upper()
    if len(code) != 2 or not code.isalpha():
        return ""
    return "".join(chr(0x1F1E6 + ord(ch) - 65) for ch in code)


def _remember_alias(bucket: dict[str, set[str]], code: str, alias: str) -> None:
    code = str(code or "").upper()
    alias = str(alias or "").strip()
    if len(code) != 2 or not code.isalpha() or len(alias) < 2:
        return
    if alias.upper() in {"CN", "US", "HK", "JP", "SG", "KR", "TW", "DE", "GB", "UK", "NL", "FR", "CA", "AU", "RU", "IN", "TR", "SE", "FI", "IR"}:
        return
    bucket.setdefault(code, set()).add(alias)


def _load_name_catalog(work: Path) -> tuple[int, list[str]]:
    global _NAME_EXTRA
    if _NAME_EXTRA:
        return sum(1 for _code, _pat in _NAME_EXTRA), []
    aliases: dict[str, set[str]] = {}
    catalog_files: list[str] = []
    package = _toolkit_fetch_package(
        "https://github.com/pycountry/pycountry",
        work,
        prefer=["priority:tree", "iso3166-1.json"],
    )
    iso_path = _toolkit_named_file(package, work, "iso3166-1.json")
    if iso_path is not None and iso_path.is_file():
        try:
            payload = json.loads(iso_path.read_text(encoding="utf-8"))
            rows = payload.get("3166-1") if isinstance(payload, dict) else payload
            for row in rows or []:
                if not isinstance(row, dict):
                    continue
                code = str(row.get("alpha_2") or "")
                _remember_alias(aliases, code, str(row.get("name") or ""))
                _remember_alias(aliases, code, str(row.get("official_name") or ""))
                _remember_alias(aliases, code, str(row.get("common_name") or ""))
            catalog_files.append(iso_path.name)
        except Exception as exc:
            _note_debug(exc, where="name-catalog", url="https://github.com/pycountry/pycountry")
    country_prefer = ["priority:tree", "country.json", "zh"]
    package = _toolkit_fetch_package(
        "https://github.com/umpirsky/country-list",
        work,
        prefer=country_prefer,
    )
    zh_path = None
    if package is not None and package.is_file() and package.name.lower() == "country.json":
        zh_path = package
    elif package is not None and package.is_file():
        unpacked = work / f"{package.stem}_zh"
        os.makedirs(str(unpacked), exist_ok=True)
        if not any(unpacked.iterdir()):
            _extract_archive(package, unpacked)
        found = list(unpacked.rglob("country.json"))
        found.sort(key=lambda item: -_prefer_path_score(item.as_posix(), _prefer_match_tokens(country_prefer)))
        zh_path = found[0] if found else None
        if zh_path is not None:
            rel = zh_path.relative_to(unpacked).as_posix()
            print(f"[OK] toolkit selected | file={rel}")
    if zh_path is not None and zh_path.is_file():
        try:
            payload = json.loads(zh_path.read_text(encoding="utf-8"))
            for code, alias in (payload or {}).items():
                _remember_alias(aliases, str(code), str(alias))
            catalog_files.append(zh_path.name)
        except Exception as exc:
            _note_debug(exc, where="name-catalog", url="https://github.com/umpirsky/country-list")
    compiled: list[tuple[str, re.Pattern[str]]] = []
    for code, words in aliases.items():
        flag = _flag_chars(code)
        parts = []
        if flag:
            parts.append(re.escape(flag))
        for word in sorted(words, key=len, reverse=True):
            if re.search(r"[A-Za-z]", word) and len(word) < 4:
                continue
            parts.append(re.escape(word))
        if not parts:
            continue
        compiled.append((code, re.compile("|".join(parts), re.I)))
    _NAME_EXTRA = compiled
    return sum(len(words) for words in aliases.values()), catalog_files


def _match_kind(token: str) -> str:
    text = str(token or "")
    if re.search(r"[\U0001F1E6-\U0001F1FF]", text):
        return "flag"
    if re.search(r"[\u4e00-\u9fff]", text):
        return "zh"
    if re.fullmatch(r"[A-Za-z]{2,3}", text):
        return "code"
    return "en"


def _name_iso_hits(name: str) -> list[tuple[int, str, str]]:
    text = str(name or "")
    patterns = (
        ("HK", r"香港|九龙|九龍|港澳|Hong[\s+_\-]*Kong|Kowloon"),
        ("JP", r"日本|东京|東京|大阪|京都|横滨|橫濱|名古屋|札幌|福冈|福岡|神户|神戶|亚太|亞太|Japan|Tokyo|Osaka|Kyoto|Yokohama|Nagoya|Sapporo|Fukuoka|Kobe"),
        ("SG", r"新加坡|东南亚|東南亞|Singapore"),
        ("KR", r"韩国|韓國|首尔|首爾|釜山|仁川|Korea|Seoul|Busan|Incheon"),
        ("TW", r"台湾|台灣|台北|臺北|高雄|台中|臺中|台南|臺南|Taiwan|Taipei|Kaohsiung|Taichung|Tainan"),
        ("US", r"美国|美國|洛杉矶|洛杉磯|纽约|紐約|旧金山|舊金山|西雅图|西雅圖|芝加哥|华盛顿|華盛頓|波士顿|波士頓|达拉斯|達拉斯|迈阿密|邁阿密|拉斯维加斯|拉斯維加斯|休斯顿|休斯頓|亚特兰大|亞特蘭大|北美|北美洲|(?<![A-Za-z])USA(?![A-Za-z])|(?<![A-Za-z])US(?![A-Za-z])|United[\s+_\-]*States|Los[\s+_\-]*Angeles|New[\s+_\-]*York|San[\s+_\-]*Francisco|Seattle|Chicago|Washington|Boston|Dallas|Miami|Las[\s+_\-]*Vegas|Houston|Atlanta|America"),
        ("DE", r"德国|德國|欧洲|歐洲|法兰克福|法蘭克福|柏林|慕尼黑|汉堡|漢堡|Germany|Frankfurt|Berlin|Munich|Hamburg"),
        ("GB", r"英国|英國|伦敦|倫敦|曼彻斯特|曼徹斯特|伯明翰|爱丁堡|愛丁堡|利物浦|United[\s+_\-]*Kingdom|London|Manchester|Birmingham|Edinburgh|Liverpool"),
        ("NL", r"荷兰|荷蘭|阿姆斯特丹|鹿特丹|海牙|Netherlands|Amsterdam|Rotterdam|Hague"),
        ("FR", r"法国|法國|巴黎|马赛|馬賽|里昂|France|Paris|Marseille|Lyon"),
        ("CA", r"加拿大|多伦多|多倫多|温哥华|溫哥華|蒙特利尔|蒙特利爾|渥太华|渥太華|Canada|Toronto|Vancouver|Montreal|Ottawa"),
        ("AU", r"澳洲|澳大利亚|澳大利亞|大洋洲|悉尼|墨尔本|墨爾本|布里斯班|Australia|Sydney|Melbourne|Brisbane"),
        ("RU", r"俄罗斯|俄羅斯|莫斯科|圣彼得堡|聖彼得堡|Russia|Moscow|Petersburg"),
        ("IN", r"印度|孟买|孟買|新德里|德里|班加罗尔|班加羅爾|India|Mumbai|Delhi|Bangalore|Bengaluru"),
        ("TR", r"土耳其|伊斯坦布尔|伊斯坦布爾|安卡拉|Turkey|Istanbul|Ankara"),
        ("SE", r"瑞典|斯德哥尔摩|斯德哥爾摩|Sweden|Stockholm"),
        ("FI", r"芬兰|芬蘭|赫尔辛基|赫爾辛基|Finland|Helsinki"),
        ("IR", r"伊朗|德黑兰|德黑蘭|Iran|Tehran"),
        ("CN", r"中国|中國|北京|上海|广州|廣州|广东|廣東|江门|江門|深圳|杭州|成都|重庆|重慶|武汉|武漢|西安|China|Beijing|Shanghai|Guangzhou|Shenzhen|Hangzhou|Chengdu|Chongqing|Wuhan|Xian|Xi'an"),
        ("CZ", r"捷克|布拉格|Czechia|Czech|Prague"),
        ("BR", r"巴西|南美|南美洲|Brazil|Sao[\\s+_\\-]*Paulo"),
    )
    hits: list[tuple[int, str, str]] = []
    for code, pat in patterns:
        for m in re.finditer(pat, text, re.I):
            hits.append((m.start(), code, _match_kind(m.group(0))))
    for code, pat in _NAME_EXTRA:
        for m in pat.finditer(text):
            kind = _match_kind(m.group(0))
            hits.append((m.start(), code, "alias" if kind == "en" else kind))
    # one ISO pass: bare XX, _XX_, XX 123. flags and names come from the catalog.
    for m in re.finditer(r"(?<![A-Za-z])([A-Z]{2})(?![A-Za-z])", text):
        code = m.group(1)
        if code in _GEO_COORDS or code in {"UK"}:
            hits.append((m.start(1), "GB" if code == "UK" else code, "code"))
    hits.sort()
    return hits


def _pick_name_hit(name: str) -> tuple[str, str]:
    text = str(name or "")
    hits = _name_iso_hits(text)
    if not hits:
        return "", ""
    hop = list(re.finditer(r"→|->|=>|➔|➡|➜|/\s*to\s*|中转|中轉", text, re.I))
    chosen = hits
    if hop:
        cut = hop[-1].end()
        after = [item for item in hits if item[0] >= cut]
        after = [item for item in after if item[1] != "CN"] or after
        if after:
            chosen = after
    else:
        dest = [item for item in hits if item[1] != "CN"]
        chosen = dest or hits
    _pos, code, kind = chosen[-1]
    return code, kind


def _name_iso(name: str) -> str:
    return _pick_name_hit(name)[0]


def _detect_geo_addr(proxy: dict[str, Any]) -> tuple[str, tuple[float, float] | None, str, str]:
    server = str(proxy.get("server") or "").strip()
    if server and not _geo_is_anycast(server.lower()):
        try:
            import ipaddress
            ipaddress.ip_address(server)
            hit = _lookup_ip_geo(server)
            if hit:
                group, coords, code = hit
                return group, coords, code, "mmdb"
        except ValueError:
            pass
    for host in _proxy_hosts(proxy):
        if _geo_is_anycast(host):
            continue
        for code, marks in _GEO_HOST_MARKS:
            hit = False
            for mark in marks:
                if mark.startswith("."):
                    if host == mark[1:] or host.endswith(mark):
                        hit = True
                        break
                elif re.search(rf"(?:^|[.-]){re.escape(mark)}(?:$|[.-])", host):
                    hit = True
                    break
            if hit:
                group, coords, code = _iso_geo(code)
                return group, coords, code, "host"
    return "OTHER", None, "-", "none"


def detect_geo(proxy: dict[str, Any]) -> tuple[str, tuple[float, float] | None, str, str, str]:
    cands: list[tuple[float, str, tuple[float, float] | None, str, str]] = []
    seen: set[tuple[str, str]] = set()
    for _pos, code, kind in _name_iso_hits(str(proxy.get("_geo_name") or proxy.get("name") or "")):
        group, coords, iso = _iso_geo(code)
        key = (kind or "name", iso)
        if key in seen:
            continue
        seen.add(key)
        cands.append((geo_distance_weight(coords), group, coords, iso, key[0]))
    addr_group, addr_coords, addr_code, addr_via = _detect_geo_addr(proxy)
    if addr_code and addr_code not in {"", "-"}:
        key = (addr_via or "addr", addr_code)
        if key not in seen:
            cands.append((geo_distance_weight(addr_coords), addr_group, addr_coords, addr_code, key[0]))
    if not cands:
        return "OTHER", None, "-", "none", ""
    non_country = {"CLOUDFLARE", "FASTLY", "PRIVATE", "AKAMAI", "CLOUDFRONT"}
    real = [item for item in cands if item[3] not in non_country and len(item[3]) == 2 and item[3].isalpha()]
    ranked = sorted(real or cands, key=lambda item: item[0], reverse=True)
    _w, group, coords, code, pick = ranked[0]
    hits = ",".join(f"{kind}:{iso}" for _w, _group, _coords, iso, kind in cands)
    return group, coords, code, pick, hits


def _haversine_km(src: tuple[float, float], dst: tuple[float, float]) -> float:
    radius = 6371.0
    lat1, lon1 = math.radians(src[0]), math.radians(src[1])
    lat2, lon2 = math.radians(dst[0]), math.radians(dst[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * radius * math.asin(min(1.0, math.sqrt(h)))


def geo_distance_weight(coords: tuple[float, float] | None) -> float:
    if not coords:
        return 0.0
    dist = _haversine_km(_GEO_ANCHOR, coords)
    return math.exp(-dist / _GEO_DECAY_KM)


def build_proxy_metric(proxy: dict[str, Any], latency: int) -> ProxyMetric:
    name = str(proxy.get("name") or "")
    region = detect_region(str(proxy.get("_geo_name") or name))
    geo_region, coords, geo_code, via, hits = detect_geo(proxy)
    parts = health_score_parts(
        name, latency, coords, iso=geo_code,
        server=str(proxy.get("server") or ""),
        port=str(proxy.get("port") or ""),
    )
    return ProxyMetric(
        proxy=proxy,
        latency=latency,
        region=region,
        geo_region=geo_region,
        health_score=float(parts["score"]),
        score_parts=parts,
        geo_iso=geo_code,
        geo_via=via,
        geo_hits=hits,
    )


def detect_region(name: str) -> str:
    group, _coords, _code = _iso_geo(_name_iso(name))
    return group



def health_score_parts(
    name: str,
    latency: int,
    coords: tuple[float, float] | None = None,
    iso: str = "",
    salt: str = "",
    server: str = "",
    port: str = "",
) -> dict[str, float]:
    seed_src = f"{name}|{server}|{port}{salt}"
    stability_seed = int(hashlib.sha256(seed_src.encode("utf-8")).hexdigest()[:12], 16)
    stability = random.Random(stability_seed).random()
    if int(latency) <= 0:
        latency_term = 0.0
    else:
        latency_term = _SCORE_LAT_NUM / int(latency)
    code = str(iso or "").strip().upper()
    if code == "UK":
        code = "GB"
    adj = 0.0
    if code in _GEO_BLOCK:
        weight = 0.0
        geo_term = 0.0
        dist = 0.0
    else:
        weight = geo_distance_weight(coords)
        geo_term = _GEO_WEIGHT * weight
        adjusted = geo_term * float(_GEO_ISO_MUL.get(code, 1.0))
        adjusted += float(_GEO_ISO_ADD.get(code, 0.0))
        adj = adjusted - geo_term
        dist = _haversine_km(_GEO_ANCHOR, coords) if coords else 0.0
    stab_term = stability * 0.1
    total = latency_term + geo_term + adj + stab_term
    if int(latency) <= 0:
        total -= 100.0
    if code in _GEO_BLOCK:
        total -= 5.0
        adj -= 5.0
    return {
        "score": total,
        "latency": latency_term,
        "geo": geo_term,
        "adj": adj,
        "stab": stab_term,
        "km": dist,
        "w": weight,
    }


def health_score(name: str, latency: int, coords: tuple[float, float] | None = None, iso: str = "", salt: str = "") -> float:
    return health_score_parts(name, latency, coords, iso=iso, salt=salt)["score"]


def low_latency_pool(metrics: list[ProxyMetric]) -> list[str]:
    if not metrics:
        return ["DIRECT"]
    ordered = sorted(metrics, key=lambda item: (item.latency, -item.health_score))
    size = min(max(3, len(ordered) // 5), 30, len(ordered))
    return [item.proxy["name"] for item in ordered[:size]]


def names_for_region(metrics: list[ProxyMetric], region: str) -> list[str]:
    names = [
        item.proxy["name"]
        for item in metrics
        if item.region == region or item.geo_region == region
    ]
    if names:
        return names
    if metrics:
        ranked = sorted(metrics, key=lambda item: item.health_score, reverse=True)
        return [item.proxy["name"] for item in ranked[: min(5, len(ranked))]]
    return ["DIRECT"]


def build_direct_fallback_metric() -> ProxyMetric:
    proxy = {"name": "DIRECT-FALLBACK", "type": "direct", "udp": True}
    return ProxyMetric(proxy=proxy, latency=LATENCY_TIMEOUT_MS, region="OTHER", geo_region="OTHER", health_score=0.0)


def load_existing_metrics() -> list[ProxyMetric]:
    if not _CLASH_WARM:
        _load_clash_names()
    if _CLASH_WARM:
        metrics = []
        for proxy in _CLASH_WARM:
            name = str(proxy.get("name", ""))
            metrics.append(build_proxy_metric(dict(proxy), LATENCY_TIMEOUT_MS))
        if metrics:
            print(f"[REUSE] clash | proxies={len(metrics)} | file=warmup")
            return metrics
    if not HISTORY_DIR.is_dir():
        print("[WARN] clash fallback dir missing, skip reuse")
        return []
    ranked: list[tuple[str, Path]] = []
    for path in HISTORY_DIR.glob("*clash*.yaml"):
        stamp = history_file_stamp(path.name)
        if stamp:
            ranked.append((stamp, path))
    ranked.sort(reverse=True)
    if not ranked:
        print("[WARN] no clash backup file in history, skip reuse")
        return []
    for stamp, path in ranked:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[WARN] clash backup unreadable | reason={format_reason(exc)} | file=history/{path.name}")
            continue
        items = data.get("proxies") if isinstance(data, dict) else None
        if not isinstance(items, list) or not items:
            continue
        metrics: list[ProxyMetric] = []
        for proxy in items:
            if not isinstance(proxy, dict):
                continue
            name = str(proxy.get("name", ""))
            metrics.append(build_proxy_metric(dict(proxy), LATENCY_TIMEOUT_MS))
        if metrics:
            print(
                f"[REUSE] clash | proxies={len(metrics)} "
                f"| file=history/{path.name} | stamp={stamp}"
            )
            return metrics
    print("[WARN] clash backups have no proxies, skip reuse")
    return []


def build_config(metrics: list[ProxyMetric]) -> dict[str, Any]:
    if not metrics:
        metrics = [build_direct_fallback_metric()]

    proxies = [_export_proxy(item.proxy) if isinstance(item.proxy, dict) else item.proxy for item in metrics]
    all_names = [item.proxy["name"] for item in metrics]
    scored_names = [
        item.proxy["name"]
        for item in sorted(metrics, key=lambda item: item.health_score, reverse=True)
    ]
    hk_names = names_for_region(metrics, "HK")
    jp_names = names_for_region(metrics, "JP")
    us_names = names_for_region(metrics, "US")
    fast_names = low_latency_pool(metrics)
    strategy_names = [
        "URL-TEST",
        "MANUAL-SELECT",
        "HK-POOL",
        "JP-POOL",
        "US-POOL",
        "FAST-POOL",
    ]

    return {
        "mixed-port": 7890,
        "allow-lan": True,
        "mode": "rule",
        "log-level": "info",
        "ipv6": True,
        "unified-delay": True,
        "tcp-concurrent": True,
        "global-client-fingerprint": "chrome",
        "generated-by": "free-node-autotest",
        "generated-at": datetime.now(timezone.utc).isoformat(),
        "proxies": proxies,
        "proxy-groups": [
            {
                "name": "PROXY",
                "type": "select",
                "proxies": list(strategy_names),
            },
            {
                "name": "CN-SITE",
                "type": "select",
                "proxies": ["PROXY", "DIRECT"],
            },
            {
                "name": "URL-TEST",
                "type": "url-test",
                "proxies": all_names,
                "url": TEST_URL,
                "interval": 120,
            },
            {
                "name": "MANUAL-SELECT",
                "type": "select",
                "proxies": scored_names,
            },
            {
                "name": "HK-POOL",
                "type": "url-test",
                "proxies": hk_names,
                "url": TEST_URL,
                "interval": 120,
            },
            {
                "name": "JP-POOL",
                "type": "url-test",
                "proxies": jp_names,
                "url": TEST_URL,
                "interval": 120,
            },
            {
                "name": "US-POOL",
                "type": "url-test",
                "proxies": us_names,
                "url": TEST_URL,
                "interval": 120,
            },
            {
                "name": "FAST-POOL",
                "type": "url-test",
                "proxies": fast_names,
                "url": TEST_URL,
                "interval": 120,
            },
        ],
        "rules": [
            "GEOIP,CN,CN-SITE",
            "MATCH,PROXY",
        ],
    }


def write_config(config: dict[str, Any]) -> None:
    os.makedirs(str(OUTPUT_PATH.parent), exist_ok=True)
    text = dump_yaml(config)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    clash_hist = history_named("clash")
    clash_hist.write_text(text, encoding="utf-8")
    _record_yaml_debug("clash", OUTPUT_PATH, text, len(config.get("proxies") or []))
    global _CLASH_WRITE_LOG
    _CLASH_WRITE_LOG = (
        f"[WRITTEN] file=clash | path={OUTPUT_PATH} | file=history/{clash_hist.name} "
        f"| proxies={len(config.get('proxies') or [])}"
    )


def validate_config(config: dict[str, Any]) -> None:
    if not isinstance(config.get("proxies"), list) or not config["proxies"]:
        raise RuntimeError("generated config has no proxies")
    groups = config.get("proxy-groups", [])
    group_names = {group.get("name") for group in groups if isinstance(group, dict)}
    missing = [name for name in REQUIRED_GROUPS if name not in group_names]
    if missing:
        raise RuntimeError(f"generated config missing groups: {missing}")
    rules = config.get("rules", [])
    for rule in (
        "GEOIP,CN,CN-SITE",
        "MATCH,PROXY",
    ):
        if rule not in rules:
            raise RuntimeError(f"generated config missing rule: {rule}")


def source_prefix_of(name: str) -> str:
    text = str(name or "")
    if text.startswith("[") and "]" in text:
        return text.split("]", 1)[0] + "]"
    return text.strip() or "-"


def count_live_by_prefix(metrics: list[ProxyMetric]) -> dict[str, int]:
    tallies: dict[str, int] = {}
    for item in metrics:
        key = source_prefix_of(str(item.proxy.get("name") or ""))
        tallies[key] = tallies.get(key, 0) + 1
    return tallies


def _live_cell(text: str, width: int, align: str = "<") -> str:
    raw = str(text)
    visual = 0
    for ch in raw:
        visual += 2 if ord(ch) > 127 else 1
    pad = max(0, width - visual)
    if align == ">":
        return " " * pad + raw
    return raw + " " * pad


def print_source_live_stats(
    collected: dict[str, int],
    unique: dict[str, int],
    raw_live: dict[str, int],
    capped: dict[str, int],
) -> None:
    global _SEP_JUST_PRINTED
    prefixes: list[str] = []
    seen: set[str] = set()
    for source in SOURCE_GROUPS:
        key = f"[{source_label(source)}]"
        if key not in seen:
            prefixes.append(key)
            seen.add(key)
    for key in list(collected) + list(unique) + list(raw_live) + list(capped):
        if key not in seen:
            prefixes.append(key)
            seen.add(key)
    rows = []
    for key in prefixes:
        a = collected.get(key, 0)
        b = unique.get(key, 0)
        c = raw_live.get(key, 0)
        d = capped.get(key, 0)
        rows.append((key, a, b, c, d))
    if not rows:
        return
    _SEP_JUST_PRINTED = False
    print_sep()
    rule = "+------------------------------+--------+--------+------+--------+"
    print(rule)
    print(
        "| "
        + _live_cell("source", 28)
        + " | "
        + _live_cell("raw", 6, ">")
        + " | "
        + _live_cell("unique", 6, ">")
        + " | "
        + _live_cell("live", 4, ">")
        + " | "
        + _live_cell("capped", 6, ">")
        + " |"
    )
    print(rule)
    for key, a, b, c, d in rows:
        print(
            "| "
            + _live_cell(key, 28)
            + " | "
            + _live_cell(a, 6, ">")
            + " | "
            + _live_cell(b, 6, ">")
            + " | "
            + _live_cell(c, 4, ">")
            + " | "
            + _live_cell(d, 6, ">")
            + " |"
        )
        print(rule)
    _SEP_JUST_PRINTED = False
    print_sep()


def limit_metrics_per_source(metrics: list[ProxyMetric]) -> list[ProxyMetric]:
    grouped: dict[str, list[ProxyMetric]] = {}
    order: list[str] = []
    for item in metrics:
        key = source_prefix_of(str(item.proxy.get("name") or ""))
        if key not in grouped:
            grouped[key] = []
            order.append(key)
        grouped[key].append(item)

    limited: list[ProxyMetric] = []
    for key in order:
        group = grouped[key]
        if len(group) > MAX_LIVE_PER_SOURCE:
            print(
                f"[CAP] source={key} | from={len(group)} | to={MAX_LIVE_PER_SOURCE}"
            )
            global _SEP_JUST_PRINTED
            _SEP_JUST_PRINTED = False
            group = sorted(group, key=lambda item: item.health_score, reverse=True)[:MAX_LIVE_PER_SOURCE]
        limited.extend(group)
    return limited


def limit_metrics_total(metrics: list[ProxyMetric]) -> list[ProxyMetric]:
    if len(metrics) <= MAX_LIVE_TOTAL:
        return metrics
    print(
        f"[CAP] total | from={len(metrics)} | to={MAX_LIVE_TOTAL} "
        f"| floor=5 | by=health_score"
    )
    global _SEP_JUST_PRINTED
    _SEP_JUST_PRINTED = False
    grouped: dict[str, list[ProxyMetric]] = {}
    order: list[str] = []
    for item in metrics:
        key = source_prefix_of(str(item.proxy.get("name") or ""))
        if key not in grouped:
            grouped[key] = []
            order.append(key)
        grouped[key].append(item)
    reserved: list[ProxyMetric] = []
    pool: list[ProxyMetric] = []
    floor = 5
    for key in order:
        group = sorted(grouped[key], key=lambda item: item.health_score, reverse=True)
        take = min(floor, len(group))
        reserved.extend(group[:take])
        pool.extend(group[take:])
    pool.sort(key=lambda item: item.health_score, reverse=True)
    remain = max(0, MAX_LIVE_TOTAL - len(reserved))
    kept = reserved + pool[:remain]
    print(
        f"[CAP] reserved={len(reserved)} | pool={len(pool)} "
        f"| taken={min(remain, len(pool))}"
    )
    after: dict[str, int] = {}
    for item in kept:
        key = source_prefix_of(str(item.proxy.get("name") or ""))
        after[key] = after.get(key, 0) + 1
    for key in order:
        before_n = len(grouped[key])
        after_n = after.get(key, 0)
        if after_n < before_n:
            print(f"[CAP] source={key} | from={before_n} | to={after_n}")
    return kept


_SEP_JUST_PRINTED = False


def print_sep() -> None:
    global _SEP_JUST_PRINTED
    if _SEP_JUST_PRINTED:
        return
    print("============================================================")
    _SEP_JUST_PRINTED = True



def geo_score_lines(metrics: list[ProxyMetric]) -> list[str]:
    if not metrics:
        return []
    tallies: dict[str, int] = {}
    scores: list[float] = []
    geos: list[float] = []
    adjs: list[float] = []
    for item in metrics:
        _group, coords, code, _via = (item.geo_region, None, item.geo_iso, item.geo_via)
        if item.score_parts:
            parts = item.score_parts
            coords = None
        else:
            _group, coords, code, _via, _hits = detect_geo(item.proxy)
            parts = health_score_parts(
                str(item.proxy.get("name") or ""), int(item.latency), coords, iso=code,
                server=str(item.proxy.get("server") or ""),
                port=str(item.proxy.get("port") or ""),
            )
        code = str(code or "-").upper() or "-"
        tallies[code] = tallies.get(code, 0) + 1
        scores.append(float(item.health_score))
        geos.append(float(parts["geo"]))
        adjs.append(float(parts["adj"]))
    featured = ["HK", "JP", "KR", "TW", "SG", "US", "GB", "FR", "DE", "NL", "CA"]
    bits = []
    used = 0
    for code in featured:
        n = tallies.get(code, 0)
        if n:
            bits.append(f"{code}={n}")
            used += n
    other = len(metrics) - used
    if other:
        bits.append(f"other={other}")
    lines = ["[SUMMARY] geo | " + " | ".join(bits)]
    scores.sort()
    def _pct(p: float) -> float:
        if not scores:
            return 0.0
        idx = min(len(scores) - 1, max(0, int(round((len(scores) - 1) * p))))
        return scores[idx]
    lines.append(
        f"[SUMMARY] score | max={scores[-1]:.4f} | p90={_pct(0.9):.4f} | p50={_pct(0.5):.4f} "
        f"| avg={sum(scores)/len(scores):.4f} | min={scores[0]:.4f} "
        f"| geo_avg={sum(geos)/len(geos):.4f} | adj_avg={sum(adjs)/len(adjs):+.4f}"
    )
    return lines


def print_summary(total_nodes: int, candidates: int, metrics: list[ProxyMetric]) -> None:
    print_sep()
    avg_latency = round(sum(item.latency for item in metrics) / len(metrics), 2) if metrics else 0
    print(
        f"[SUMMARY] collected={total_nodes} | candidates={candidates} "
        f"| kept={len(metrics)} | avg={avg_latency}ms"
    )
    for line in geo_score_lines(metrics):
        print(line)


def main() -> None:
    _bind_dirs()
    start_parse_pool()
    start_raw_warmup()
    start_prefetch()
    total_nodes, candidates, collected_counts = collect_proxies()
    with _BODY_CACHE_LOCK:
        _BODY_CACHE.clear()
    metrics: list[ProxyMetric] = []
    tested_metrics: list[ProxyMetric] = []

    if candidates:
        try:
            metrics = benchmark_proxies(candidates)
            tested_metrics = list(metrics)
        except Exception as exc:
            print(f"[WARN] real latency benchmark unavailable | reason={format_reason(exc)}")

    if not metrics:
        metrics = load_existing_metrics()
        if metrics:
            print("[WARN] no live nodes passed; reusing previous history clash as degraded fallback")

    if not metrics:
        metrics = [build_direct_fallback_metric()]
        print("[WARN] no live or previous nodes; using DIRECT-FALLBACK degraded config")

    unique_counts: dict[str, int] = {}
    for proxy in candidates:
        key = source_prefix_of(str(proxy.get("name") or ""))
        unique_counts[key] = unique_counts.get(key, 0) + 1
    _RAW_WRITE_DONE.wait(timeout=180)
    raw_nodes: list[dict[str, Any]] = [dict(item) for item in _LAST_RAW_NODES if isinstance(item, dict)]
    if not raw_nodes and RAW_PATH.is_file():
        try:
            raw_doc = yaml.safe_load(RAW_PATH.read_text(encoding="utf-8"))
            if isinstance(raw_doc, dict) and isinstance(raw_doc.get("proxies"), list):
                raw_nodes = [item for item in raw_doc["proxies"] if isinstance(item, dict)]
        except Exception:
            raw_nodes = []
    lat_map = dict(_LAT_TABLE)
    lat_map.update({
        str(item.proxy.get("name") or ""): int(item.latency)
        for item in tested_metrics
        if isinstance(item.proxy, dict)
    })
    scored_thread: threading.Thread | None = None
    if raw_nodes:
        scored_thread = threading.Thread(
            target=write_scored_history,
            args=(raw_nodes, lat_map, tested_metrics),
            name="scored-write",
            daemon=True,
        )
        scored_thread.start()
    raw_live = count_live_by_prefix(metrics)
    metrics = limit_metrics_per_source(metrics)
    metrics = limit_metrics_total(metrics)
    capped_live = count_live_by_prefix(metrics)
    print_source_live_stats(collected_counts, unique_counts, raw_live, capped_live)
    order = {str(proxy["name"]): index for index, proxy in enumerate(candidates)}
    metrics.sort(key=lambda item: order.get(str(item.proxy["name"]), 10**9))
    config = build_config(metrics)
    validate_config(config)
    write_config(config)
    if scored_thread is not None:
        scored_thread.join()
    print_summary(total_nodes, len(candidates), metrics)


if __name__ == "__main__":
    print_sep()
    try:
        main()
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        raise
    finally:
        _SEP_JUST_PRINTED = False
        print_sep()
        _RAW_WRITE_DONE.wait(timeout=180)
        write_debug_history()
        for line in (_CLASH_WRITE_LOG, _RAW_WRITE_LOG, _DEBUG_WRITE_LOG):
            if line:
                print(line)
        shutdown_parse_pool()