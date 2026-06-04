---
name: teaching-plan-generator
description: Generate professional Chinese one-on-one tutoring lesson plans and export them as Word documents. Use when the user asks for AI家教备课教案生成器, Teaching Plan Generator, 家教教案, 备课教案, or a .docx lesson plan based on subject, grade, course topic, student level, and lesson duration, especially when the output must be 5000+ Chinese characters/words, structured for direct tutoring use, and adapted by subject and learner level.
---

# AI家教备课教案生成器

## Core Workflow

Use this skill to generate a complete Chinese tutoring lesson plan and optionally export it to `.docx`.

1. Collect or infer five inputs: `subject`, `grade`, `topic`, `student_level`, `duration`.
2. Normalize `student_level` to one of: `基础版`, `提高版`, `培优版`, `竞赛版`.
3. Read only the needed reference:
   - `references/subject-rules.md` for subject-specific content requirements.
   - `references/document-design-rules.md` for modular, table-first, teacher-scannable lesson-plan output.
   - `references/quality-checklist.md` before finalizing.
   - `references/user-manual.md` when the user asks how to use this skill or needs a beginner-friendly guide.
4. Produce JSON with exactly these top-level keys:

```json
{
  "title": "",
  "subject": "",
  "grade": "",
  "duration": "",
  "student_level": "",
  "word_document_content": ""
}
```

5. If the user asks for `.docx`, save the JSON to a temporary or requested path and run:

```powershell
& "<python>" ".codex/skills/teaching-plan-generator/scripts/export_teaching_plan_docx.py" --input "<plan.json>" --output "<plan.docx>"
```

Use the bundled Codex Python runtime when available.

## Required Lesson Structure

Write `word_document_content` as clean Markdown-like text using `#` for the title, `##` for first-level sections, and `###` for second-level subsections. Include all sections in this order:

1. `一、学情分析`
2. `二、教学目标`
   - `1.知识目标`
   - `2.能力目标`
   - `3.情感目标`
3. `三、教学重点`
4. `四、教学难点`
5. `五、教学准备`
6. `六、课堂教学流程`
   - `1.导入`
   - `2.知识讲解`
   - `3.例题讲解`
   - `4.课堂互动`
   - `5.变式训练`
   - `6.易错点总结`
   - `7.课堂检测`
   - `8.课堂总结`
7. `七、板书设计`
8. `八、课后作业`
9. `九、教师备课备注`
10. `十、家长反馈模板`

## Document Design Rules

Follow `references/document-design-rules.md` for every generated lesson plan.

Hard requirements:

- Do not generate any continuous body paragraph longer than 150 Chinese characters.
- Make the lesson plan modular and scannable; it should feel like a training product manual, not an education essay.
- Prefer Markdown tables, cards, flowcharts, board diagrams, two-column structures, and step-by-step blocks over long prose.
- The classroom flow section must include a five-column table: `环节 | 时间 | 目标 | 教师行为 | 学生行为`.
- Every example question must use this exact block format:
  - `【题目】`
  - `【模型判断】`
  - `【解题步骤】`
  - `【秒杀技巧】`
  - `【易错点】`
  - `【变式训练】`
- Keep each example question within 300 Chinese characters.
- Always generate: `板书设计图`, `课堂时间轴`, `教师讲稿`, `课堂提问库`, `学生易错预警`, and `家长反馈模板`.

## Length And Depth

Generate at least 5000 Chinese characters/words in `word_document_content`; prefer 5500-7000 Chinese characters when time allows. Do not count JSON syntax toward the lesson length.

Avoid generic filler. Every paragraph must connect to the given topic, grade, subject, student level, or tutoring context. Include teacher actions, student likely responses, diagnostic cues, and correction strategies.

## Student Level Adaptation

- `基础版`: build prerequisite knowledge, use short steps, include more guided questions, avoid heavy abstraction, emphasize accuracy and confidence.
- `提高版`: add typical exam patterns, comparison questions, medium transfer tasks, and common traps.
- `培优版`: add multi-step reasoning, synthesis questions, open-ended explanations, and method generalization.
- `竞赛版`: add non-routine models, elegant methods, proof/derivation, boundary cases, and challenge extensions.

## Subject Adaptation

Follow `references/subject-rules.md`. For mathematics, include at least 10 concrete example questions with solutions or teaching notes. For all subjects, examples must be specific to the requested topic rather than placeholders.

## Word Export Requirements

The export script creates:

- First-level headings: 黑体 三号.
- Second-level headings: 黑体 四号.
- Body text: 宋体 小四.
- Line spacing: 1.5.
- Paragraph spacing before/after: 0.5 line.
- A Word TOC field near the beginning. In Microsoft Word, the user can right-click and update the table of contents if it does not auto-populate on open.

## Final Response Pattern

When generation completes, report:

- The JSON object, or the saved JSON path if a large file was produced.
- The `.docx` absolute path when exported.
- Any validation caveat, such as if Word must refresh the TOC field.
