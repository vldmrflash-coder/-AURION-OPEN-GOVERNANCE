# AURION GUARDIAN 001 — Read-only Integrity Agent
# AURION GUARDIAN 001 — агент проверки целостности только для чтения

**Status / Статус:** implementation pilot / пилотная реализация  
**Execution / Запуск:** GitHub Actions on pull requests, pushes to main, and manual dispatch  
**Authority / Полномочия:** read-only; no write token, no deployment, no merge, no external outreach

## 1. Purpose / Назначение

GUARDIAN 001 is the first bounded automation in the AURION repository. It checks HTML files for broken local references and missing in-page or cross-page anchors. It produces a CI result only. It does not edit files or make decisions about people.

GUARDIAN 001 — первая ограниченная автоматизация репозитория AURION. Она проверяет HTML-файлы на неработающие локальные ссылки и отсутствующие якоря на текущих и других страницах. Результат — только отчёт CI. Агент не редактирует файлы и не принимает решений о людях.

## 2. Explicit authority boundary / Граница полномочий

Allowed:
- Read the checked-out repository content.
- Parse HTML using Python's standard library.
- Report broken local paths and missing HTML anchors.
- Fail the workflow when a deterministic integrity error is found.

Not allowed:
- Write, delete, commit, push, merge, deploy, or change repository settings.
- Access secrets, personal accounts, private messages, or personal files.
- Contact people, publish statements, or represent Julia777 or any contributor.
- Execute downloaded scripts, install dependencies, or call external APIs.
- Treat a green check as proof of overall security, truth, safety, or human approval.

Разрешено только читать файлы репозитория, выполнять локальную проверку HTML и сообщать о найденных ошибках. Запрещены любые изменения, публикации, слияния, доступ к секретам, внешние контакты и представительство людей.

## 3. Trigger and permissions / Запуск и разрешения

The workflow runs on pull requests targeting `main`, pushes to `main`, and manual dispatch. The workflow token is restricted to `contents: read`. Checkout does not persist credentials. The script uses no third-party Python packages.

Workflow uses GitHub-hosted runners. Availability and usage limits are governed by the repository's GitHub plan and Actions settings; this is not an always-on server or a continuously running agent process.

## 4. Checks / Проверки

- Enumerates repository HTML files while excluding dependency and metadata directories.
- Parses `href` and `src` references.
- Verifies local file targets exist and remain inside the repository.
- Verifies same-page and cross-page HTML fragments where target pages are parseable.
- Emits counts, errors, and a pass/fail result in the workflow log.

## 5. Known limitations / Ограничения

This pilot does not test external URL availability, JavaScript runtime behaviour, CSS rendering, accessibility, mobile layout, server configuration, dependency vulnerabilities, secrets exposure, authentication, or the correctness of document claims. It is not a penetration test, security audit, or autonomous cyber-defence capability. Some dynamically generated links may need explicit exclusions or a future parser enhancement.

A green result means only that the checks implemented in this version passed on the checked-out commit.

## 6. Human review / Проверка человеком

A failed run is a signal for inspection, not permission for the agent to repair or merge. A successful run is supporting evidence, not approval. All proposed changes remain subject to human review and a separate explicit merge decision.

Ошибка требует проверки человеком, а не автоматического исправления. Успешная проверка не заменяет человеческое одобрение. Любые изменения остаются предметом отдельного рассмотрения и явного разрешения на слияние.

## 7. Next stages / Следующие этапы

1. Validate this pilot against all current HTML pages and correct false positives.
2. Add a separate Markdown-link and required-document checker.
3. Add dependency and workflow-permission review with pinned action revisions.
4. Add signed, provenance-aware machine-readable reports.
5. Only after independent review, consider a separate proposal-generating agent. Never grant it direct merge or deployment authority.

