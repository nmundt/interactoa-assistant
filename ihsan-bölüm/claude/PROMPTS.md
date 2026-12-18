# My prompts to Claude

An exact copy of the prompts I (Ihsan) sent to Claude Code while building my draft, so it's clear how I used AI. Claude's answers are left out. Typos are kept as I wrote them.

---

## Session 1 (2026-12-17)

### 1
First, This is a uni project, and I will be working with a student. Our idea is to create the first draft on our own. And once we both have a pipeline that does similar things, we will evaluate together both and also help with the AI. We will take the good parts of both drafts and merge the two together. That's why you have two folders, one Ich-Sen and another one. And you work only in Ich-Sen. So if you create something, put those under the Ich-Sen folder. I will share you what the project is and what we planned and what we're gonna do as a draft, and how I'm gonna work with you. So your function, but first of all, I'll send you the project and our first plan.

> 5. Agentic access / RAG for InteractOA
>
> Potential project members: Neele Mundt, Ihsan Bölüm
> Objective:
> https://interactoa.zbmed.de/
> https://journals.sagepub.com/doi/full/10.3233/SW-243685
> Deliverables: - https://claude.ai/artifact/SHNxboHGTtJDVPfhskPhr8#pipeline

with the link: Deliverables: - https://claude.ai/artifact/SHNxboHGTtJDVPfhskPhr8#pipeline
you can check the broad plan. For now, we ll create a simple RAG Pipline, where a LLM uses a funtion to retrive someting by using Knowladegraph. My idea was to simply such a think: User -> LLM -> Relations of the gene / rna / dna ect. -> LMM Answer.

Keep in mind, i dont have Domain knowlade about Bilogy/ Dna, and RNA. So, dont expect me to have strong understanding and keep eye on, wether the thinks, that i do makes sense from the domain knwoladge.

as mentioned you will only work Under Ihsan bölüm folder for now. And you put every document / code you create in a folder called "claude". And ill we write, rewieve, study/ understand every line of code create the actual files outside of the "claude" folder. Also this information should pass to other sessions, so i dont need to explain it every session. But only for agents that works for Ihsan. My co worker might also use agents, so we dont get confused.

I want you to pay attention, that you use simple code as possible and prevent complex technices or really niche methods. As i know, we have now 2 branches, one for mine draft and second for neele. At the end we will merge the drafts. Everyting clear so far ?

### 2
what would you recommand ? Should we have two brances ? Or simply go with one ?

### 3
okay, lets stay with one branch. then create first a folder "claude" and frame what we talked for future session but only broadly. Ill explain, what i plan to do, and we gonna do step by step, while i study the code. als, in the main read me add this gif. which visulisez the RAG pipeline. '/Users/ihsanbolum/Downloads/interactoa_pipeline-2.gif'

Also whats the plan is (braodly) you can use the grafics on the artifact using the link. and how we work togather (neele and I) that we do a siple draft and merge by picking good parts of both drafts. Keep the read me short and simple as possible also write in a daily language without overexplaining

### 4
okay, commit it

### 5
is the commit trough ? dont see it online on Github

### 6
yes, i should push it, so nele also works on the new version

### 7
and also note, when you push, dont add your self as autor, i dont want claude to show up as contributer.

### 8
yes

### 9
I'm not sure where we should start. I was planning to first set up the LLM. I'm gonna I'm going use qwen3.5:4b Olama. Maybe we can do the part where we set up the LLM, where we force LLM to give the simple parts from the query. For example, this is a gene, this is a RNA, DNA, etc. Maybe as a bucket, so it doesn't need to decide whether it's a gene or something. And then afterwards, a small script, Python script, that retrieves the relations of what we found from LLM and get the relationships from Wikidata. But I think let's, for this session, do only until setting up the LLM. And LLM extracts the, let's say, words that we need and that we run the scripts with. And in the future, we will also add a guardrail, a double check if those are existing, or is a made up thing or misspelled. But it's a future thing, so just setting up LLM and forcing LLM to give us a bag of words that we need to, let's say, label and understand whether it's a gene or something. Afterwards, simply check the exact true labels to a script instead of relying on the LLM. But as I said, just do until the creating a word back step and not further.

### 10
or lets skip the checking part,. Rather caking part, it might be a better idea to follow those steps -> Setting up the local llm -> bag of words (without label) -> Pyhton script to correctly label those. We can do those for now and later in the future we can move to step, where we move on to retriving relations from wiki data.

### 11
perfect, you can create those and once you are done, i will study and reimplement thsoe outside of the claude folder. And dont forget to keep the code fairly simple. No need to over engeenier and heavy error handeling (for now, we can increase it when we start to face unsteady pipeline afterwards)

### 12
and maybe create also a exact copy of my own promtps, also in claude. maybe as a md folder. So, i can be transparent about, how i use AI. But only my promts, we exlude your output to not overcrow the md file. You can create it now and put my promots so far. and keep updating.

### 13
i didnt like, how you name the files. Just leave the "stepN" part and only use label.py, extract ect.

### 14
now its confusing, since this time the original files needs to be named different, lets keep the old namings. sorry

### 15
i dont get, why you have created the llm.py, eventho you have "

> ```python
> def extract_names(question):
>     response = ollama.chat(
>         model=MODEL,
>         messages=[
>             {"role": "system", "content": SYSTEM_PROMPT},
>             {"role": "user", "content": question},
>         ],
>         format=SCHEMA,
>         think=False,
>         options={"temperature": 0},  # 0 = same question gives the same answer
>     )
>     data = json.loads(response.message.content)
>     return data["names"]
> ```

" and "[{"role": "user", "content": "Say hello in one short sentence."}]" in the step1_llm.py dosnt mmuch sense ? Did you do that just because i said "lets set the llm first " ?

### 16
yes, this step would be unnesessery for the whole pipeline. With "lets set up the llm" i didint mentioned that.

### 17
lets try it in the test_ground notebook
