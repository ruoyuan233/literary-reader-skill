# First-Time Literary Workspace Initialization

Use this reference when installing `literary-reader` for a local literary portfolio workspace, when the user asks to initialize a workspace, or when the expected project structure is missing.

## Purpose

The initialization process creates the structural conventions this skill expects:

- `备份/` for all Codex-generated backups;
- `文章上下文/` for per-article context logs;
- mirrored context files for existing independent `.docx` articles;
- project-level `AGENTS.md` instructions that remind future Codex sessions to use `literary-reader` and read context logs.

## When To Run

Run the initializer once after installing the skill into a literary project, or on first use if the project does not already contain `文章上下文/` and the expected project instructions.

Pure skills do not have a guaranteed automatic install-time execution hook. Treat this as the required first-run initializer bundled with the skill. If an outer plugin or installer supports post-install commands, configure it to invoke this script.

## Command

From the project root:

```powershell
powershell -ExecutionPolicy Bypass -File "<CODEX_HOME>/skills/literary-reader/scripts/Initialize-LiteraryWorkspace.ps1" -ProjectRoot "<project-root>"
```

For the user's `作品集` workspace, `<project-root>` is the folder containing `作品集/`, `备份/`, and `AGENTS.md`.

## Safety

The initializer is idempotent:

- it creates missing folders and context files;
- it does not overwrite existing context files;
- it appends a marked project-instruction block only if that block is absent;
- it does not edit `.docx` content;
- it does not delete or move user files.

After running, verify that `文章上下文/<section>/<numbered_article_name>.md` corresponds to `作品集/<section>/<numbered_article_name>.docx`.