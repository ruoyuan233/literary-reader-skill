# Formatting Requirements For Local Literary Works

Use this reference before editing, formatting, splitting, merging, or replacing content in the user's local literary Word documents and portfolio files.

## Scope

Apply these rules to the user's literary `.docx` files, especially `作品集.docx`, split article files, and folders containing the user's portfolio pieces. Use the document skill and preserve images, headings, article order, and user-made manual corrections unless the user explicitly asks otherwise.

## Backups

Place every Codex-generated backup for this literary workspace in the workspace's `备份` folder. Do not scatter backup files in the root folder or article folders. If the `备份` folder does not exist, create it before making a backup.

Every backup filename must include a timestamp, preferably `YYYYMMDD_HHMMSS`, plus a short reason and the original filename or relative path. Example: `20260817_154500_修示例篇目段距前_作品集.docx`.

Do not treat user-authored originals or manually corrected files as disposable intermediates.

## Synchronize Main And Split Files

When整理, formatting, replacing, or correcting an article that exists both in the full portfolio document and as an independent split file, update both versions in the same task unless the user explicitly says to update only one.

For this workspace, assume `作品集.docx` is the full portfolio document and the numbered `.docx` files inside the section folders are independent article files. Before editing, identify the matching independent file by article title and order/prefix when needed. After editing, verify that the relevant article content and required format match in both places.

If one version is locked or unavailable, complete the available version only if safe, then tell the user exactly which version still needs updating. Do not imply synchronization is complete until both versions have been updated and checked.

## Required Article Format

For each article, keep or create this opening structure:

1. Line 1: article title, using the article title style/heading used by the document.
2. Line 2: the same article title again, but in normal正文字号/body style.
3. Line 3: timestamp, for example `2026.8.15 0510`.
4. Line 4: blank line.
5. Line 5 onward: article body.

If the source article has no reliable timestamp, leave the timestamp line blank rather than inventing one.

When a large portfolio document contains major sections, preserve the major section headings separately from the article format. Do not delete or reclassify user-made manual section/article boundary corrections unless the user asks.

## Body Paragraphs

Every textual body paragraph must begin with one tab character for first-line indentation.

When replacing article body text, replace only the body unless the user explicitly asks to change the title or timestamp. Preserve the required title/title/timestamp/blank-line structure.

## Word Spacing Preference

Always enable Word's option equivalent to **"Do not add space between paragraphs of the same style"** / **"不要在格式相同的段之间增加间距"** for整理 and formatting tasks.

Operationally, when creating or replacing body paragraphs in OOXML or python-docx, ensure same-style body paragraphs do not acquire extra paragraph spacing. Prefer explicitly setting body paragraph spacing before/after to `0` when needed, and set compatible style-level spacing/no-contextual-spacing where possible.

Do this in all cases for the user's literary formatting work. Do not rely on Word defaults.

## Replacement And Manual Correction Safety

Before changing an article that may already contain user manual corrections, inspect the local context and preserve those corrections. If a discovered structure looks intentional but irregular, do not "repair" it solely to satisfy an inferred global structure.

When the user says a manual correction should remain, immediately restore it and avoid further global cleanup that would affect it.


## Article Context Files

When adding a new independent article file, also create the corresponding article context file under the workspace root's `文章上下文` folder. Mirror the article folder structure when possible: `文章上下文/<section>/<numbered_article_name>.md` should correspond to `作品集/<section>/<numbered_article_name>.docx`.

Do not overwrite an existing context file. A newly created context file may be empty. Treat it like a project log for that article: durable notes, user preferences, reading history, revision background, relationships to other works, and future reminders can be added there when the user asks or when a task explicitly requires recording context.
## Validation

After editing:

- Confirm the target article still has the required opening structure.
- Confirm textual body paragraphs begin with a tab.
- Confirm same-style body paragraphs do not have added spacing.
- Confirm synchronized changes were applied to both `作品集.docx` and the matching independent article file when both exist.
- When adding a new article, confirm its corresponding context file was created under `文章上下文`.
- Confirm backups are inside `备份` and their filenames include timestamps.
- Confirm images and embedded media relationships are preserved when present.
- If LibreOffice/rendering is unavailable, report that visual render QA could not be completed and rely on structural checks.
