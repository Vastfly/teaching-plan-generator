# Quality Checklist

Use this checklist before returning the final lesson plan.

## Completeness

- All ten required sections are present and in order.
- Teaching objectives include knowledge, ability, and emotional goals.
- Classroom flow includes导入、知识讲解、例题讲解、课堂互动、变式训练、易错点总结、课堂检测、课堂总结.
- Homework, board design, teacher notes, and parent feedback template are usable without extra prompting.
- Classroom flow includes the five-column table: 环节、时间、目标、教师行为、学生行为.
- The lesson includes 板书设计图、课堂时间轴、教师讲稿、课堂提问库、学生易错预警、家长反馈模板.

## Depth

- The plan is specific to the topic rather than a reusable shell.
- The student level visibly changes difficulty, scaffolding, questioning, and homework.
- Examples include concrete content, not "例题1：略".
- Corrections explain why the student is wrong and how to rebuild the idea.
- No continuous body paragraph exceeds 150 Chinese characters.
- Content is modular and scan-friendly, using tables, cards, steps, diagrams, or split blocks.
- Every example follows: 【题目】、【模型判断】、【解题步骤】、【秒杀技巧】、【易错点】、【变式训练】.
- Each example stays under 300 Chinese characters.

## Output

- JSON contains exactly: `title`, `subject`, `grade`, `duration`, `student_level`, `word_document_content`.
- `word_document_content` is at least 5000 Chinese characters/words.
- If exporting, the `.docx` opens and includes a TOC field, styled headings, body font, 1.5 spacing, and 0.5-line paragraph spacing.
- Markdown tables are used for classroom flow, timelines, question banks, mistake warnings, and other dense modules when useful.

## Tone

- Write like an experienced Chinese frontline tutor preparing for a real student.
- Prefer direct, concrete teaching language.
- Avoid AI markers: "首先其次最后" overuse, slogan paragraphs, repeated generic transitions, and empty praise.
- Write like a practical teaching product manual, not an education paper.
