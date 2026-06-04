# Document Design Rules

Use this file for every teaching plan. The goal is: a teacher can locate the needed content in 3 seconds.

## Core Principle

Write the lesson plan like a practical training manual used by tutoring institutions or master-teacher studios. Do not write it like an education essay.

## Mandatory Layout Rules

- No continuous body paragraph may exceed 150 Chinese characters.
- Break all content into modules, tables, cards, checklists, flow blocks, scripts, or diagrams.
- Prefer:
  - Markdown tables.
  - Card blocks with labels such as `【诊断】`, `【动作】`, `【提醒】`.
  - Step-by-step procedures.
  - ASCII flowcharts.
  - Board-design diagrams.
  - Two-column comparison structures.
- Avoid long narrative paragraphs, broad theoretical commentary, and repeated transitions.

## Classroom Flow Table

The classroom flow section must contain a Markdown table with exactly these five columns:

| 环节 | 时间 | 目标 | 教师行为 | 学生行为 |
|---|---:|---|---|---|

Each row should be concrete enough to teach from directly.

## Example Question Format

Every example question must use this exact structure:

```text
【题目】
...

【模型判断】
...

【解题步骤】
1. ...
2. ...

【秒杀技巧】
...

【易错点】
...

【变式训练】
...
```

Each example question must stay under 300 Chinese characters. If an example needs a longer explanation, split it into `教师讲解卡` and `学生练习卡`.

## Required Practical Modules

Every lesson plan must include these modules somewhere in the required ten-section structure:

1. `板书设计图`: Use ASCII layout, table, or structured board map.
2. `课堂时间轴`: Use a time-allocation table or timeline.
3. `教师讲稿`: Give teacher-ready speaking lines, preferably in short numbered blocks.
4. `课堂提问库`: Include diagnostic questions, guiding questions, extension questions, and correction questions.
5. `学生易错预警`: List likely errors, triggers, causes, and correction actions.
6. `家长反馈模板`: Keep it editable and realistic.

## Scannability Checklist

Before finalizing:

- Can a teacher find examples, exercises, mistakes, and homework within 3 seconds?
- Are all paragraphs short enough to scan?
- Does every table row contain usable teaching actions?
- Are examples consistently formatted?
- Are board design and classroom timeline visible as standalone modules?
- Is the teacher script ready to read aloud or adapt immediately?
