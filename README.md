# interactoa-assistant

A chat assistant for [InteractOA](https://interactoa.zbmed.de/). You ask which small RNAs (sRNAs) control a bacterial gene, and it looks up the answer in Wikidata instead of guessing.

![RAG pipeline](assets/interactoa_pipeline.gif)

## The plan

1. You ask a question, like "Who controls csgF?"
2. The LLM figures out which gene you mean.
3. Python code checks the name and gets the links from Wikidata.
4. The LLM writes the answer, with sources.

Later: read the linked papers when Wikidata isn't enough, and test how well it all works.

Full plan with diagrams: [RAG for InteractOA](https://claude.ai/artifact/SHNxboHGTtJDVPfhskPhr8#pipeline)

## How we work

We will each build a simple first draft on their own:

- `ihsan-bölüm/`: Ihsan's draft
- `neele-mundt/`: Neele's draft

Then we compare both, keep the good parts and merge them into one pipeline (we also get AI assistens about which parts to keep). We all work on `main`, and each person only touches their own folder.
