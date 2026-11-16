---
name: professor-pitch-section
description: Use when a student needs a short spoken pitch ("Что рассказать преподу?") appended to a work summary for showing the work to a professor
license: MIT
user-invocable: true
metadata:
  deprecated: no
---

# Professor pitch — «Что рассказать преподу?»

Append a spoken-pitch section to a work-summary note (any course/project `SUMMARY.md`) so the
student can verbally present the work while demonstrating it.

## Procedure

1. Read the target `SUMMARY.md` first. Append exactly ONE new section at the very END of the
   file, after the final summary heading (e.g. `## Итог`). Do not modify anything else; no git
   commits.
2. Section heading: `## Что рассказать преподу?`
3. Write 2–5 sentences the student says out loud while showing the work.

## Style (strict)

- Разговорный русский, первое лицо («Я сделал X», «Получилось Y»).
- ОЧЕНЬ простая грамматика: короткие предложения, простое прошедшее/настоящее время, минимум
  придаточных. Должно выучиться наизусть за минуту и не запнуться.
- Без терминов там, где можно без них; если термин нужен — ОДИН на весь текст (например «PCA»
  или «кросс-валидация», но не пять терминов).
- Никакого мета-текста.

## Content rules

- Every claim must be grounded in the actual work: use real numbers from the
  notebook/results/summary (e.g. «200 признаков сжались до 24», «точность упала меньше чем на
  3 пункта», «V-мера 0.33»). Read the summary/notebook for these; never invent metrics.
- Shape: что сделал → одна ключевая идея метода простыми словами → главный результат с
  числом → (опционально) одно честное ограничение.
- Example shape (PCA): «Я сжал признаки методом PCA. Сначала привёл данные к одному масштабу,
  потом взял столько компонент, чтобы сохранить 90% разброса. Например, 200 признаков сжались
  до 24 — в восемь раз меньше. Качество почти не упало.»

## Verification

- Report back by pasting the final section text for each modified file.
