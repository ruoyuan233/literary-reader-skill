#!/usr/bin/env python3
"""Build an AI handoff prompt from one literary article and its context log."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def norm(s: str) -> str:
    return re.sub(r"[\s_，,。·・\-—:：《》<>（）()\[\]【】]+", "", s).lower()


def extract_docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as zf:
        xml = zf.read("word/document.xml")
    root = ET.fromstring(xml)
    paragraphs: list[str] = []
    for p in root.findall(".//w:body/w:p", NS):
        parts: list[str] = []
        for node in p.iter():
            tag = node.tag.rsplit("}", 1)[-1]
            if tag == "t" and node.text:
                parts.append(node.text)
            elif tag == "tab":
                parts.append("\t")
            elif tag == "br":
                parts.append("\n")
        paragraphs.append("".join(parts))
    return "\n".join(paragraphs).strip()


def find_articles(project_root: Path, query: str) -> list[Path]:
    works = project_root / "作品集"
    if not works.exists():
        works = project_root
    qn = norm(query)
    matches: list[tuple[int, Path]] = []
    for p in works.rglob("*.docx"):
        if p.name.startswith("~$") or p.name == "作品集.docx":
            continue
        stem = p.stem
        plain_stem = re.sub(r"^\d+_", "", stem)
        candidates = [stem, plain_stem, str(p.relative_to(project_root))]
        score = 0
        if any(c == query for c in candidates):
            score = 100
        elif any(norm(c) == qn for c in candidates):
            score = 90
        elif any(qn and qn in norm(c) for c in candidates):
            score = 70
        elif any(norm(c) and norm(c) in qn for c in candidates):
            score = 60
        if score:
            matches.append((score, p))
    matches.sort(key=lambda item: (-item[0], len(str(item[1]))))
    return [p for _, p in matches]


def context_path_for(project_root: Path, article: Path) -> Path:
    works = project_root / "作品集"
    try:
        rel = article.relative_to(works)
    except ValueError:
        rel = article.relative_to(project_root)
    return (project_root / "文章上下文" / rel).with_suffix(".md")


def build_prompt(project_root: Path, article: Path, context: Path) -> str:
    article_text = extract_docx_text(article)
    context_text = context.read_text(encoding="utf-8") if context.exists() else ""
    title = re.sub(r"^\d+_", "", article.stem)
    context_status = "已读取；当前为空" if context.exists() and not context_text.strip() else ("已读取" if context.exists() else "未找到")

    return f"""你现在要作为文学写作修改助手，帮助我深入理解并修改一篇文章。请先完整阅读文章原文和上下文日志，再给出细致、具体、尊重原文气质的回应。

工作方式要求：
- 不要把文章当成普通待优化文本；先判断它自身的情绪逻辑、叙述姿态、意象系统和节奏。
- 不要为了显得专业而泛泛建议“更简洁”“更克制”“更顺滑”。
- 如果提出修改建议，必须说明每处修改的收益和可能损失。
- 对关键句子要逐句细读：看它说了什么、没说什么、词语选择造成什么压力、它如何改变前后句的情绪。
- 如果上下文日志里记录了作者意图、旧版本、相关篇目或修改禁忌，必须优先遵守。
- 在我没有明确要求重写前，不要直接大段重写；先分析、诊断、提出可选方案。

文章标题：{title}
文章文件：{article}
上下文文件：{context}
上下文状态：{context_status}

【文章上下文日志】
{context_text.strip() if context_text.strip() else "（当前上下文文件为空。）"}

【文章原文】
{article_text if article_text else "（未能提取到正文。）"}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract one article and its context log into an AI prompt.")
    parser.add_argument("article", help="Article title, numbered filename stem, or partial path to match.")
    parser.add_argument("--project-root", default=".", help="Workspace root containing 作品集/, 文章上下文/, and 备份/.")
    parser.add_argument("--output", help="Optional path to write the prompt as UTF-8 text.")
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    matches = find_articles(project_root, args.article)
    if not matches:
        print(f"No matching article found for: {args.article}", file=sys.stderr)
        return 2
    if len(matches) > 1:
        print("Multiple matching articles found; please be more specific:", file=sys.stderr)
        for p in matches[:20]:
            print(f"- {p}", file=sys.stderr)
        return 3

    article = matches[0]
    context = context_path_for(project_root, article)
    prompt = build_prompt(project_root, article, context)

    if args.output:
        out = Path(args.output).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(prompt, encoding="utf-8")
        print(out)
    else:
        print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())