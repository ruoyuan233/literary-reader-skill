# Extraction Command

Use this reference when the user gives the explicit command `提取`, `提取某某文章`, `提取《某某》`, or similar wording while working with the local literary portfolio.

## Purpose

`提取` means: prepare a self-contained AI handoff prompt for one article so another AI can quickly understand the current article before assisting with deep revision. It is not a request to critique, revise, summarize, or reformat the article unless the user also asks for that.

The extracted prompt must include:

- the article title and local file path;
- the corresponding per-article context log path and contents;
- the article's full original text as extracted from the independent `.docx` file;
- instructions telling the receiving AI how to read and assist: preserve the article's temperament, perform close reading, avoid generic optimization, and explain gains/losses before revisions.

## Required Inputs

If the user says only `提取` and the target article is clear from the current conversation, use that article. If no article is clear, ask which article to extract.

If the user says `提取某某文章`, find the independent article file by title, numbered filename stem, or partial path under the workspace's `作品集/` folder.

Before extracting, locate and read the corresponding context file under `文章上下文/`. If it is empty, include an explicit empty-context note. If it is missing, say so and proceed with the article text; when the task is part of adding a new article, create the missing context file first.

## Script

Prefer the bundled script for deterministic extraction:

```powershell
python "<CODEX_HOME>/skills/literary-reader/scripts/extract_article_prompt.py" "<article-title-or-stem>" --project-root "<project-root>"
```

Use the bundled Python runtime if plain `python` is unavailable.

Optional output file:

```powershell
python "<CODEX_HOME>/skills/literary-reader/scripts/extract_article_prompt.py" "<article-title-or-stem>" --project-root "<project-root>" --output "<prompt-file>.txt"
```

## Output Style

Return the resulting handoff prompt as a reusable artifact. Do not add literary commentary before or after it unless needed to explain a missing article/context file.

Keep the prompt faithful to the current article text and context log. Do not silently clean up, rewrite, reorder, or summarize the article during extraction.