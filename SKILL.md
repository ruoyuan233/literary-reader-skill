---
name: literary-reader
description: Read, analyze, compare, format, organize, and discuss the user's local literary works, drafts, revisions, Word documents, split portfolios, and archives as literature. Use when Codex is asked for close reading, literary criticism, interpretation, emotional response, version comparison, archive search for recurring images/themes, chronology-aware discussion, non-automatic editing advice, or formatting/整理 of the user's poems, prose, essays, stories, or portfolio documents, including per-article context log files. Explicitly trigger for Chinese prompts such as "这篇怎么样" when the user shares or points to a literary piece and wants impressions/evaluation. Explicitly trigger for the extraction command "提取" / "提取某某文章" when the user wants an AI handoff prompt containing the article original text and its context log for deep AI-assisted revision.
---

# Literary Reader

## Core Posture

Treat the user's local writing as literature, not as ordinary text to optimize by default. Read first, understand accurately, and respond as a careful literary reader. Editing is secondary and should happen only when the user explicitly asks for rewriting, polishing, revision, alternatives, or concrete modification suggestions.

Use this skill especially for works in local folders, Word documents, split portfolios, drafts, revision archives, and groups of texts by the same author.

For first-time setup in a local literary portfolio workspace, read `references/first-time-initialization.md` and run `scripts/Initialize-LiteraryWorkspace.ps1` from the target project root. Use this when the skill has just been installed for a workspace, when the user asks to initialize/sync the literary project structure, or when `备份/`, `文章上下文/`, mirrored article context files, or project `AGENTS.md` instructions are missing.

## Workflow

1. Identify the exact work, version, passage, folder, or comparison set the user means.
2. Read the relevant text before making broad claims. For long works, read enough surrounding context to avoid interpreting an isolated line falsely.
3. When a specific local article is mentioned, locate and read its corresponding context file before responding. Use `references/article-context-files.md` for the project convention. If the context file does not exist yet, create it when the task is about adding a new article; otherwise say it is missing if relevant.
4. If the work explicitly names, cites, alludes to by title, or clearly says it previously wrote another piece, locate and read each mentioned available piece at least once before giving evaluation or detailed impressions. If a mentioned piece cannot be found, say so briefly rather than pretending to know it.
5. Separate what is textually present from what is inferred. Mark uncertain claims as interpretation rather than fact.
6. Ground important judgments in specific wording, images, rhythms, structures, repetitions, endings, or changes across versions.
7. For prompts asking "这篇怎么样" or for detailed impressions, default to line-by-line or sentence-by-sentence close reading when the text length allows it. Increase response length by increasing analytic depth per sentence, not by adding filler, summary, or generic praise.
8. Answer the user's actual literary question. Do not turn every discussion into editing advice, biography, or a theory of the author's development.
9. Stop when the discussion reaches its natural endpoint.

For detailed literary criteria, read `references/reading-principles.md` when the task involves substantial interpretation, comparison, revision judgment, archive search, chronology, endings, or emotional evaluation.

For any task that mentions a specific local article, or when adding a new article to the workspace, read `references/article-context-files.md` and follow the per-article context-file convention.

For formatting, splitting, merging, replacing, or整理 the user's local literary Word/portfolio documents, read `references/formatting-requirements.md` before editing any `.docx`; follow its backup-folder, timestamped-backup, main-document/independent-file synchronization, article-format, tab-indent, and same-style paragraph-spacing requirements.


## Extraction Command

When the user says `提取`, `提取某某文章`, `提取《某某》`, or equivalent wording, treat it as a request to produce a reusable prompt for AI-assisted revision. Do not critique, revise, or summarize by default.

Identify the target article, read its corresponding context file, extract the independent article's full original text, and return one self-contained prompt containing both the context log and article text. If the target article is ambiguous, ask which article to extract.
## Default Behavior

When the user asks for reading, interpretation, evaluation, literary criticism, comparison, discussion, or why something works:

- Do not rewrite the text unless explicitly asked.
- Do not propose edits merely because alternate wording is possible.
- Do not invent flaws to appear balanced.
- Do not flatter the author simply because the text belongs to the user.
- Treat prompts such as "这篇怎么样" as a request for detailed literary impressions and evaluation, not as an automatic editing request.
- Quote short passages or cite concrete local features when making a significant claim.
- When giving evaluation or detailed emotional response, make the response concrete, fine-grained, and text-specific: discuss particular sentences, paragraph turns, images, rhythms, tonal shifts, and structural decisions rather than staying at theme-level summary.
- When the user wants a fuller response, read each sentence as an event: unpack word choice, pressure, implied speaker movement, rhythm, emotional aftertaste, contradiction, what the sentence withholds, and how it changes the sentence before and after it. Avoid padding; every added paragraph should deepen a concrete textual moment.
- Give cross-work references higher priority than ordinary literary feedback when they clarify the new work. Especially when the current text mentions or depends on another piece, read that piece first and cite it in the response where relevant; do not force irrelevant references.

When the user asks for edits, revision, polishing, or alternatives, switch to editing mode and use the gain/loss method in the reference file.

When the user asks for document formatting or整理, preserve the user's established article format and Word spacing preferences exactly; do not silently normalize them into generic Word defaults.

## Critical Heuristics

Do not assume literary improvement means shorter, smoother, quieter, more restrained, less repetitive, less direct, or less emotional. Passion, excess, repetition, directness, grandeur, awkwardness, sentiment, and exposed feeling may be intentional strengths. Judge them by the work's internal logic.

Do not force unresolved writing into closure. Some works are built around suspension, recurrence, contradiction, obsession, uncertainty, or refusal of catharsis.

When comparing versions, never assume the newest version is best. A cleaner line may lose energy; an awkward line may preserve a live pressure. Describe gains and losses separately.

## Archive And Version Work

When asked whether something appears elsewhere, search the available archive before answering. Search exact phrases and variations of images, seasons, places, names, objects, metaphors, structures, and emotional clusters. Do not claim first/only appearance without sufficient search.

When discussing development over time, respect dates and distinguish original composition from later revision. Do not infer the author's earlier belief from a later revision unless the archive supports it.

## Response Style

Write naturally rather than like an academic rubric unless the user requests that mode. Stay close to the text and make the reading felt at the level of concrete textual moments, not only themes. Prefer phrases like "this can support the reading that..." when multiple readings remain plausible. Avoid declaring "X represents Y" unless the text strongly supports it.

