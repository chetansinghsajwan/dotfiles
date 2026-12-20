---
name: writing-skills
description: Writes, reviews and improves agent skills (SKILL.md) to the Agent Skills standard and current authoring best practices. Use when creating a skill, editing a skill, reviewing or auditing skills, testing a skill, writing a skill description, or splitting a long skill into files.
---

# Writing Skills

## Naming the skill

- Use only `a-z`, `0-9` and `-`, at most 64 characters.
- Match the directory name.
- Start and end with a letter or digit, and never use `--`.
- Name it as a verb ending in -ing plus the object: `writing-skills`, `processing-pdfs`, `analyzing-spreadsheets`.

## Writing the description

```text
<Verb>s <object>[, <object>]. Use when <trigger>, <trigger> or <trigger>.
```

- Write 1 to 1024 characters using only letters, digits, spaces and these characters: `. , ( ) ' / - _ [ ]`. Other characters can break the frontmatter or read as tags, for example `:` and `<`.
- Sentence 1 states what the skill does, in third person and present tense. Never use "I" or "you".
- Sentence 2 starts with `Use when` and lists the triggers a user would actually say: tasks, file types or words.
- If another skill overlaps, name the boundary in both descriptions.

## Writing the skill body

- Keep the body under 500 lines and 5000 tokens. Past that, move detail to `references/`.
- Write imperatives: "Run the tests after every edit", never "tests should be run".
- Make every heading say what its section covers, by naming the subject: `## Naming the skill`, never `## Naming`. A heading that could fit many skills is too vague. If a short heading is unavoidable, put one supporting sentence under it.
- Never start a point with a bold label such as `**Length:**`. The label costs tokens, repeats what the sentence already says, and the opening verb of an imperative sentence already names the rule. Bold only a word that must not be missed.
- State exact values, names and commands. Never write "appropriate", "as needed" or "if necessary": they leave the choice to the model, so the output varies between runs.
- Pick one term for each concept and use it everywhere in the skill, for example always "field", never "box" or "control". A second word for the same concept reads as a second concept.
- Use forward slashes in paths, because backslash paths fail on Unix.
- Write only what is true now. Never write date conditions such as "before 2027, use the old API", because they go stale unnoticed. Put outdated behavior in its own section, named for what it covers, such as "Legacy v1 API".
- Match how much room an instruction leaves to how fragile the step is. Give an exact command ("Run `x` with no other flags") when a mistake is destructive or the order is fixed. Give a template when the output format is fixed. Give a plain rule when several approaches work and context decides. The more room an instruction leaves, the more the output varies.

## Splitting a skill into files

Split when the body nears 500 lines, or when part of it is needed only for some tasks. A bundled file costs tokens only when the agent reads it.

Use the following directories to store the skill's content:

- `references/` holds text the agent reads when a task needs it, such as guides, schemas and lookup tables. Write one file per task or topic, such as `references/finance.md`, and name it after its content, never `doc2.md`. Start a file over 100 lines with a contents list, so a partial read still shows the full scope.
- `scripts/` holds code the agent runs. A script that runs costs only its output. Make it report errors with what went wrong and how to fix it, and comment the reason for every constant.
- `assets/` holds files used in the output, such as templates, images and data files. The agent copies or fills them and does not read them as instructions.

Link the files from `SKILL.md`:

- Link every file directly from `SKILL.md`. Never link from one file to another, because the agent may read a nested file only in part.
- Say when to read each file: "To do X, read `references/x.md`." A link with no condition is often skipped.
- Say "Run `scripts/x.py`" or "Read `scripts/x.py` for the algorithm" for each script.

## Testing the skill

- Write three realistic test prompts before finishing, one for each main task the skill covers.
- Run each prompt in a fresh session with and without the skill. Fix the skill where the result does not improve.
- Check the description: a prompt that fits the skill must trigger it, and a prompt for a neighbouring skill must not. Fix a miss in the description, not the body.

## Reviewing and auditing skills

Check each skill against every rule in this file. Report one finding per line, then ask before fixing:

```text
1. <line or field>: <problem>. Fix: <change>.
```

To audit several skills, review each one in turn.
