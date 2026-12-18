# Context for Claude sessions (Ihsan's draft)

Read this first in every new session.

## Project
- Uni project: RAG assistant for InteractOA (https://interactoa.zbmed.de/).
- Domain: which bacterial small RNAs (sRNAs) regulate which genes. The data is in Wikidata, with links to papers in PubMed Central.
- Full plan: https://claude.ai/artifact/SHNxboHGTtJDVPfhskPhr8#pipeline
- First draft goal: User -> LLM -> tool call (query the knowledge graph) -> LLM answer.

## Team setup
- Ihsan and Neele each build their own simple draft. Later they compare both and merge the good parts.
- One branch (`main`). Ihsan works only in `ihsan-bölüm/`. Never touch `neele-mundt/`.

## How we work
- Everything Claude creates goes in `ihsan-bölüm/claude/`.
- Ihsan studies each line and writes the real files himself, outside `claude/`.
- We go step by step. Ihsan explains the next step, then we build it.
- Keep the code as simple as possible: plain Python, no niche libraries or tricks.
- Ihsan has no biology background, so point out anything that doesn't make sense biologically.
- `PROMPTS.md`: log of every prompt Ihsan sends (exact text, no Claude output). Append each new prompt.
