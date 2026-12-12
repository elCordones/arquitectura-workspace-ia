#!/usr/bin/env python3
"""
Cercador local de transcripcions de converses (transcript.jsonl).
Permet localitzar decisions antigues o fragments concrets sense carregar
converses senceres a la finestra de context de l'agent.
Sense dependències externes (Python 3 pur).
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


def default_logs_root() -> Path:
    """Retorna el directori per defecte de logs d'Antigravity CLI o el directori actual."""
    candidate = Path.home() / ".gemini" / "antigravity-cli" / "brain"
    return candidate if candidate.is_dir() else Path.cwd()


def extract_text(obj: Any) -> str:
    """Extreu text pla de qualsevol estructura JSONL de transcripció."""
    if isinstance(obj, str):
        return obj
    if isinstance(obj, list):
        return " ".join(part for item in obj if (part := extract_text(item)))
    if isinstance(obj, dict):
        preferred = []
        for key in ("text", "content", "message", "parts", "summary", "prompt", "response"):
            if key in obj and obj[key] is not None:
                val = extract_text(obj[key])
                if val:
                    preferred.append(val)
        if preferred:
            return " ".join(preferred)
        return " ".join(part for v in obj.values() if (part := extract_text(v)))
    return ""


def extract_role(obj: Any) -> str:
    """Intenta detectar el rol (user, assistant, model, tool...) si consta al registre."""
    if isinstance(obj, dict):
        for key in ("role", "author", "sender", "type"):
            val = obj.get(key)
            if isinstance(val, str) and val.strip():
                return val.strip().lower()
    return ""


def iter_transcript_files(root: Path, include_full: bool) -> Iterable[Path]:
    """Localitza fitxers transcript.jsonl (i opcionalment transcript_full.jsonl) dins root."""
    if root.is_file():
        yield root
        return
    names = ["transcript.jsonl"]
    if include_full:
        names.append("transcript_full.jsonl")
    seen = set()
    for name in names:
        for path in sorted(root.rglob(name)):
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                yield path


def make_snippet(text: str, match: re.Match[str], context_chars: int) -> str:
    """Retalla un fragment llegible al voltant de la coincidència."""
    clean = " ".join(text.split())
    m = re.search(match.re.pattern, clean, match.re.flags)
    if not m:
        return clean[: context_chars * 2]
    start = max(0, m.start() - context_chars)
    end = min(len(clean), m.end() + context_chars)
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(clean) else ""
    return f"{prefix}{clean[start:end]}{suffix}"


def search_transcripts(
    root: Path,
    pattern: re.Pattern[str],
    include_full: bool = False,
    role_filter: Optional[str] = None,
    limit: int = 20,
    context_chars: int = 120,
) -> List[Dict[str, Any]]:
    """Cerca coincidències als fitxers JSONL trobats i retorna els resultats estructurats."""
    results: List[Dict[str, Any]] = []
    role_target = role_filter.lower().strip() if role_filter else None

    for file_path in iter_transcript_files(root, include_full=include_full):
        conv_id = (
            file_path.parent.parent.parent.name
            if file_path.parent.name == "logs" and file_path.parent.parent.name == ".system_generated"
            else file_path.parent.name
        )
        try:
            with file_path.open("r", encoding="utf-8", errors="replace") as fh:
                for line_no, raw_line in enumerate(fh, start=1):
                    raw_line = raw_line.strip()
                    if not raw_line:
                        continue
                    role = ""
                    text = raw_line
                    try:
                        parsed = json.loads(raw_line)
                        role = extract_role(parsed)
                        extracted = extract_text(parsed)
                        if extracted:
                            text = extracted
                    except json.JSONDecodeError:
                        pass

                    if role_target and role != role_target:
                        continue

                    m = pattern.search(text)
                    if not m:
                        continue

                    results.append(
                        {
                            "conversation": conv_id,
                            "file": str(file_path),
                            "line": line_no,
                            "role": role or "unknown",
                            "snippet": make_snippet(text, m, context_chars),
                        }
                    )
                    if len(results) >= limit:
                        return results
        except OSError:
            continue
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cerca local sobre transcripcions de converses (transcript.jsonl)."
    )
    parser.add_argument("query", help="Paraula clau o expressió regular (amb --regex) a cercar.")
    parser.add_argument(
        "--root",
        type=Path,
        default=default_logs_root(),
        help="Directori arrel on cercar fitxers transcript.jsonl.",
    )
    parser.add_argument(
        "--regex",
        action="store_true",
        help="Interpreta la consulta com una expressió regular Python.",
    )
    parser.add_argument(
        "--case-sensitive",
        action="store_true",
        help="Distingeix entre majúscules i minúscules.",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Inclou també fitxers transcript_full.jsonl.",
    )
    parser.add_argument(
        "--role",
        help="Filtra per rol (ex. user, assistant, model, tool).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Nombre màxim de coincidències a mostrar (per defecte: 20).",
    )
    parser.add_argument(
        "--context",
        type=int,
        default=120,
        help="Caràcters de context abans i després de la coincidència (per defecte: 120).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Retorna la sortida en format JSON estructurat.",
    )
    args = parser.parse_args()

    flags = 0 if args.case_sensitive else re.IGNORECASE
    raw_pat = args.query if args.regex else re.escape(args.query)
    try:
        pattern = re.compile(raw_pat, flags)
    except re.error as exc:
        print(f"Error en l'expressió regular: {exc}", file=sys.stderr)
        return 2

    matches = search_transcripts(
        root=args.root,
        pattern=pattern,
        include_full=args.full,
        role_filter=args.role,
        limit=max(1, args.limit),
        context_chars=max(20, args.context),
    )

    if args.json:
        print(json.dumps(matches, ensure_ascii=False, indent=2))
        return 0

    if not matches:
        print("Cap coincidència trobada.")
        return 0

    for idx, item in enumerate(matches, start=1):
        print(f"[{idx}] {item['conversation']} (línia {item['line']}, rol: {item['role']})")
        print(f"    {item['file']}")
        print(f"    {item['snippet']}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
