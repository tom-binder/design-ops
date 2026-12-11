// design-ops · figma-save-version.js – DEPRECATED since 1.2.0 (FB-015)
// figma.saveVersionHistoryAsync is a no-op inside use_figma. Use the Figma MCP tool save_file_version
// (fileKey, title, description) instead. Kept only so old prompts fail loudly instead of silently.
// Former purpose: create a named version in the Figma version history (FB-010)
// Run via the Figma MCP tool use_figma (pass the code as `code`). Changes no content, only adds a history entry.
// When: at the end of every session that changed Figma, and as a "before" version ahead of large rebuilds
//       (review implementation, build stage 2, rebuilding many screens).
// Title and description are human-facing: write them in docs_language (dops-config.py show), date in its format.
// Title:       "<phase/round> · <short>"           e.g. "R4 · Implementation", "R4 · before", "3b · Wireframes S01–S03", "Build stage 2 · before"
// Description: skill, scope, log file in the repo, last Git commit (git log -1 --format=%h) or "not committed".
// Then copy the title into the log line of STATUS.md ("Figma version: …").

const TITLE = "R<n> · Implementation";
const DESCRIPTION = "dops-review · scope S01 · reviews/R<n>.md · Git: <hash | not committed> · DD.MM.YYYY";

if (/<|TT\.MM|DD\.MM|MM\/DD|YYYY|JJJJ/.test(TITLE + DESCRIPTION)) throw new Error("Fill in TITLE/DESCRIPTION – replace the placeholders <…> and DD.MM.YYYY");
throw new Error("figma.saveVersionHistoryAsync does nothing inside use_figma – call the Figma MCP tool save_file_version (fileKey, title: " + JSON.stringify(TITLE) + ", description) instead");
