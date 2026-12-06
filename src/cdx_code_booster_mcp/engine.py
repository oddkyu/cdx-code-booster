"""
CDX Code Booster — Stateless Open-Core Community Engine (MIT License).

Pure Python standard-library, read-only implementations of the two stateless
MCP developer tools:
  1. smart_file_read: AST symbol map & targeted line/symbol/query slicing
  2. slim_log: Repetitive CI/terminal log deduplication with causal frame retention

By design, this open-core engine is 100% stateless and performs zero disk writes.
Persistent cross-IDE `cdx_agent_memory` (auto-compacting vault & dead-end
quarantine) and cross-file `[CDX CoT Anchor]` call graphs are exclusively
provided by the sealed native accelerator (`pip install cdx-code-booster`).
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


_GENERIC_SYMBOL_RE = re.compile(
    r"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?"
    r"(?:class|interface|type|enum|function|func|fn|struct|trait|def)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)"
)
_TS_CONST_FN_RE = re.compile(
    r"^\s*(?:export\s+)?const\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(?:async\s*)?\("
)
_CAUSAL_LOG_RE = re.compile(
    r"(traceback|error|exception|failed|failure|fatal|panic|assertionerror|"
    r"syntaxerror|typeerror|valueerror|keyerror|attributeerror|importerror|"
    r"file\s+\"[^\"]+\",\s+line\s+\d+|:\d+:\d+:|\berr!\b|\bwarn\b)",
    re.IGNORECASE,
)
_PROGRESS_NOISE_RE = re.compile(
    r"^\s*(\d+%|\[\s*\d+/\d+\s*\]|downloading|fetching|resolving|building wheel|"
    r"collecting|using cached|running\s+test|passed\s+\[\s*\d+%\s*\])",
    re.IGNORECASE,
)


def _estimate_tokens(text: str) -> int:
    if not text:
        return 0
    return max(1, len(text) // 4)


def _extract_python_symbols(source: str) -> List[Dict[str, Any]]:
    symbols: List[Dict[str, Any]] = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return symbols

    for node in ast.walk(tree):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            kind = "class" if isinstance(node, ast.ClassDef) else "def"
            start = getattr(node, "lineno", 1)
            end = getattr(node, "end_lineno", start)
            symbols.append(
                {
                    "kind": kind,
                    "name": node.name,
                    "start_line": start,
                    "end_line": end,
                }
            )
    symbols.sort(key=lambda s: (s["start_line"], s["end_line"]))
    return symbols


def _extract_generic_symbols(lines: List[str]) -> List[Dict[str, Any]]:
    symbols: List[Dict[str, Any]] = []
    for idx, line in enumerate(lines, start=1):
        m = _GENERIC_SYMBOL_RE.match(line) or _TS_CONST_FN_RE.match(line)
        if m:
            symbols.append(
                {
                    "kind": "symbol",
                    "name": m.group(1),
                    "start_line": idx,
                    "end_line": min(len(lines), idx + 40),
                }
            )
    return symbols


def _format_numbered_slice(lines: List[str], start_line: int, end_line: int) -> str:
    s = max(1, start_line)
    e = min(len(lines), end_line)
    if s > e:
        return ""
    return "\n".join(f"{i}: {lines[i - 1]}" for i in range(s, e + 1))


def smart_file_read(
    file_path: str,
    symbol: Optional[str] = None,
    query: Optional[str] = None,
    start_line: Optional[int] = None,
    end_line: Optional[int] = None,
) -> Dict[str, Any]:
    """Read a source file's structural symbol map and targeted slices."""
    path = Path(file_path).expanduser()
    if not path.is_file():
        return {
            "status": "ERROR",
            "engine_mode": "community_open_core",
            "error": f"File not found: {file_path}",
        }

    try:
        raw_text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return {
            "status": "ERROR",
            "engine_mode": "community_open_core",
            "error": f"Failed to read file: {exc}",
        }

    lines = raw_text.splitlines()
    total_lines = len(lines)
    is_python = path.suffix.lower() in {".py", ".pyi"}
    symbols = _extract_python_symbols(raw_text) if is_python else _extract_generic_symbols(lines)

    sections: List[str] = []

    if start_line is not None or end_line is not None:
        s = start_line or 1
        e = end_line or min(total_lines, s + 120)
        sections.append(f"--- [Slice L{s}-L{e}] ---\n{_format_numbered_slice(lines, s, e)}")
    elif symbol:
        matches = [sym for sym in symbols if sym["name"] == symbol or symbol in sym["name"]]
        if matches:
            for sym in matches[:5]:
                body = _format_numbered_slice(lines, sym["start_line"], sym["end_line"])
                sections.append(
                    f"--- [Symbol {sym['kind']} {sym['name']} L{sym['start_line']}-L{sym['end_line']}] ---\n{body}"
                )
        else:
            sections.append(f"--- [Symbol '{symbol}' not found; showing header L1-L40] ---\n{_format_numbered_slice(lines, 1, 40)}")
    elif query:
        q_lower = query.lower()
        hit_windows: List[Tuple[int, int]] = []
        for idx, line in enumerate(lines, start=1):
            if q_lower in line.lower():
                w_start = max(1, idx - 3)
                w_end = min(total_lines, idx + 5)
                if hit_windows and w_start <= hit_windows[-1][1] + 1:
                    hit_windows[-1] = (hit_windows[-1][0], max(hit_windows[-1][1], w_end))
                else:
                    hit_windows.append((w_start, w_end))
            if len(hit_windows) >= 8:
                break
        if hit_windows:
            for w_start, w_end in hit_windows:
                sections.append(f"--- [Query Match L{w_start}-L{w_end}] ---\n{_format_numbered_slice(lines, w_start, w_end)}")
        else:
            sections.append(f"--- [No matches for '{query}'; showing header L1-L30] ---\n{_format_numbered_slice(lines, 1, 30)}")
    else:
        header_end = min(total_lines, 25)
        sections.append(f"--- [Header L1-L{header_end}] ---\n{_format_numbered_slice(lines, 1, header_end)}")
        if symbols:
            map_lines = [
                f"  - [{sym['kind']}] {sym['name']} (L{sym['start_line']}-L{sym['end_line']})"
                for sym in symbols[:80]
            ]
            sections.append(f"# File: {path.name} ({total_lines} lines) — Symbol Map:\n" + "\n".join(map_lines))
        else:
            sections.append(f"# File: {path.name} ({total_lines} lines) — No structured symbols detected.")

    content = "\n\n".join(sections)
    raw_tokens = _estimate_tokens(raw_text)
    ret_tokens = _estimate_tokens(content)
    saved = max(0, raw_tokens - ret_tokens)
    pct = round((saved / raw_tokens) * 100.0, 2) if raw_tokens > 0 else 0.0

    return {
        "status": "OK",
        "engine_mode": "community_open_core",
        "file": str(path),
        "total_lines": total_lines,
        "symbol_count": len(symbols),
        "content": content,
        "metrics": {
            "raw_tokens_est": raw_tokens,
            "returned_tokens_est": ret_tokens,
            "tokens_saved_est": saved,
            "reduction_pct": pct,
        },
    }


def slim_log(log_text: str, max_lines: int = 80) -> Dict[str, Any]:
    """Deduplicate repetitive CI/terminal log lines while preserving causal error frames."""
    if not log_text:
        return {
            "status": "OK",
            "engine_mode": "community_open_core",
            "slimmed_log": "",
            "metrics": {"raw_lines": 0, "returned_lines": 0, "reduction_pct": 0.0},
        }

    raw_lines = log_text.splitlines()
    max_keep = max(10, min(int(max_lines), 400))

    causal_lines: List[str] = []
    deduped_body: List[str] = []
    seen_counts: Dict[str, int] = {}
    last_norm: Optional[str] = None
    repeat_streak = 0

    for idx, line in enumerate(raw_lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if _CAUSAL_LOG_RE.search(line):
            causal_lines.append(f"[L{idx}] {line}")

        norm = re.sub(r"\d+", "<N>", stripped)
        if norm == last_norm:
            repeat_streak += 1
            continue

        if repeat_streak > 0:
            deduped_body.append(f"  ... [repeated {repeat_streak} similar line(s) collapsed] ...")
            repeat_streak = 0

        seen_counts[norm] = seen_counts.get(norm, 0) + 1
        if _PROGRESS_NOISE_RE.match(stripped) and seen_counts[norm] > 1:
            last_norm = norm
            continue

        if seen_counts[norm] <= 2 or _CAUSAL_LOG_RE.search(line):
            deduped_body.append(line)
        last_norm = norm

    if repeat_streak > 0:
        deduped_body.append(f"  ... [repeated {repeat_streak} similar line(s) collapsed] ...")

    output_parts: List[str] = []
    if causal_lines:
        output_parts.append("=== Causal Error / Traceback Frames ===")
        output_parts.extend(causal_lines[: max_keep // 2])
        output_parts.append("")
    output_parts.append("=== Deduplicated Log Context ===")
    remaining = max(10, max_keep - len(output_parts))
    if len(deduped_body) > remaining:
        head_n = remaining // 2
        tail_n = remaining - head_n - 1
        output_parts.extend(deduped_body[:head_n])
        output_parts.append(f"... [{len(deduped_body) - head_n - tail_n} middle line(s) omitted] ...")
        output_parts.extend(deduped_body[-tail_n:])
    else:
        output_parts.extend(deduped_body)

    slimmed = "\n".join(output_parts)
    raw_tokens = _estimate_tokens(log_text)
    ret_tokens = _estimate_tokens(slimmed)
    saved = max(0, raw_tokens - ret_tokens)
    pct = round((saved / raw_tokens) * 100.0, 2) if raw_tokens > 0 else 0.0

    return {
        "status": "OK",
        "engine_mode": "community_open_core",
        "slimmed_log": slimmed,
        "metrics": {
            "raw_lines": len(raw_lines),
            "returned_lines": len(output_parts),
            "causal_frames": len(causal_lines),
            "raw_tokens_est": raw_tokens,
            "returned_tokens_est": ret_tokens,
            "tokens_saved_est": saved,
            "reduction_pct": pct,
        },
    }
