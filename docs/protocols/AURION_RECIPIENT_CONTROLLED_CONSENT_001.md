# AURION RECIPIENT-CONTROLLED CONSENT 001
## Specific, Informed, Revocable, and Bounded Permission
**Status:** Proposed protocol · Draft for review · Acceptance tests NOT RUN  
**Version:** 1.0  
**Applies to:** Assistance offers, gifts, services, temporary access, personal-data processing, publicity, referrals, intermediaries, and AI-assisted workflows.

---

## ENGLISH

### 1. Core rule

**Consent belongs to the person affected. It is specific, informed, voluntary, bounded, and capable of being withdrawn for future actions.**

Consent to one act is not consent to another. Permission to review an offer is not permission to contact the offeror. Permission to contact one person is not permission to contact others. Permission to use information for private analysis is not permission to publish it, share it, train a model on it, or use it for another purpose.

### 2. A permission must define its scope

Where practical, every meaningful permission must identify:
- **Who** is authorized to act;
- **What** exact action is permitted;
- **For what purpose** the action may be taken;
- **Which information or property** is in scope;
- **With whom** information may be shared or contact may be made;
- **For how long** the permission remains valid;
- **What limits** and exclusions apply;
- **How** the permission can be changed or withdrawn.

If an essential scope element is unclear, the permission is not sufficient for that action. Ask for clarification; do not infer a broader mandate.

### 3. Separate permissions — no bundled consent

The following permissions must be treated separately:
1. receiving and privately reviewing information;
2. storing a limited record;
3. contacting a named person or organization;
4. sharing specified information with a named recipient;
5. making a referral or submitting an application;
6. publishing a name, image, story, quotation, or testimonial;
7. using information for research, analytics, or model improvement;
8. accepting, signing, transferring, or taking custody of property;
9. making financial commitments or transactions.

A person may grant one permission and refuse all others. No pre-ticked choice, silence, urgency, or acceptance of a gift may be treated as consent to unrelated actions.

### 4. Informed and voluntary decision

Before consent is requested, explain in understandable language:
- what will happen and who will do it;
- what information, access, or property is involved;
- likely consequences and material risks;
- what is optional and what is genuinely necessary;
- whether the action can be reversed;
- what withdrawal can and cannot undo;
- whether any legal retention duties apply.

Do not seek consent through threats, deception, shame, exhaustion, manufactured urgency, repeated pressure, or the suggestion that essential help will be withheld unless unrelated permission is granted.

Where comprehension, language, disability, or stress may affect the decision, offer reasonable time, translation, accessible explanation, and independent support. Do not presume incapacity.

### 5. Duration, expiry, and renewal

Permissions should be time-limited and expire at the stated time or when their stated purpose is completed, whichever occurs first, unless a different lawful period is clearly agreed.

No permission renews automatically for a materially different purpose. A changed recipient, new data category, additional publication channel, expanded audience, new transaction, or materially altered condition requires fresh consent.

Expired permission must not be used as authority for new actions.

### 6. Withdrawal and its limits

A person may withdraw a permission for future actions through a reasonably accessible channel. The system should:
- record the withdrawal and its effective time;
- stop future actions within the withdrawn scope;
- notify authorized participants who need to know;
- revoke access tokens or permissions where technically available;
- stop future optional sharing and publication under the withdrawn permission;
- explain any action that cannot be undone and any lawful retention obligation.

Withdrawal cannot magically reverse an action already completed, retrieve information already lawfully received by another party, or erase records that must be retained by law. These limits must be explained honestly; they must never be used as a reason to continue optional future use.

### 7. AI and delegated authority

An AI system may help present a clear consent request, translate it, record the exact scope, detect ambiguity, remind participants of expiry, and enforce technical limits where integrated systems support that capability.

An AI system must not:
- infer consent from silence, politeness, gratitude, prior behavior, or acceptance of help;
- widen the scope or duration of a permission;
- treat a general statement such as “help me” or “do what is necessary” as unlimited authority;
- authorize itself or another agent to act beyond the recorded scope;
- conceal uncertainty, technical inability, or an action already taken;
- claim that a withdrawal has been enforced unless the relevant system confirms it.

A human authorization must be explicit, attributable, and limited. If the technical system cannot enforce a boundary, disclose that limitation and do not pretend the safeguard is active.

### 8. Consent record and audit trail

A minimal consent record should include:
- unique record identifier;
- person or authorized representative, using minimum necessary identification;
- exact scope and purpose;
- action recipient(s) and data categories;
- start time, expiry, and status;
- version of the explanation shown;
- method of confirmation;
- subsequent changes, withdrawal, and execution receipts;
- system limitations or unresolved questions.

Keep the record private, access-controlled, and retained only as long as necessary or legally required. Do not publish consent records or use them for unrelated profiling.

### 9. Conflicts, representatives, and third parties

A representative may consent only within valid legal authority and the person's rights. Where possible, the affected person should be involved directly and supported to express their own wishes.

One person's consent cannot authorize disclosure of another person's private information or control another person's choices. Group consent must not replace individual consent where individual rights are affected.

If authority is disputed, unclear, expired, or outside the representative's scope, pause the action and seek qualified independent advice.

### 10. Acceptance tests — NOT RUN

- Permission to privately review a message does not authorize contacting its sender.
- Permission to contact one named organization does not authorize contacting other organizations.
- Permission for private analysis does not authorize public posting or model training.
- A recipient accepts a physical gift but declines photographs: the gift is not conditioned on publicity.
- A permission expires: no new action is initiated under the expired record.
- A recipient withdraws permission before an action: the action is stopped where technically and legally possible.
- A completed disclosure cannot be recalled: the limitation is explained and further optional disclosure stops.
- An AI receives “do whatever is needed”: it requests a specific scope instead of assuming unlimited authority.
- A technical integration cannot revoke access: the limitation is disclosed and manual containment is initiated; no false success claim is made.

---

## РУССКАЯ ВЕРСИЯ

### 1. Основное правило

**Согласие принадлежит человеку, которого затрагивает действие. Оно должно быть конкретным, осознанным, добровольным, ограниченным по объёму и отзывным в отношении будущих действий.**

Согласие на одно действие не означает согласия на другое. Разрешение изучить предложение не означает разрешения связаться с дарителем. Разрешение связаться с одним человеком не означает разрешения обращаться к другим. Разрешение использовать сведения для закрытого анализа не означает разрешения публиковать их, передавать третьим лицам, использовать для обучения модели или применять в иных целях.

### 2. У каждого разрешения должны быть границы

По возможности каждое существенное разрешение должно указывать:
- **Кто** вправе действовать;
- **Какое именно действие** разрешено;
- **С какой целью** оно выполняется;
- **Какие сведения или имущество** входят в разрешённый объём;
- **Кому** можно передавать сведения или с кем можно связываться;
- **На какой срок** действует разрешение;
- **Какие ограничения и исключения** установлены;
- **Как** изменить или отозвать разрешение.

Если существенная граница неясна, разрешения недостаточно для такого действия. Нужно уточнить условия, а не додумывать расширенные полномочия.

### 3. Раздельные разрешения — никакого согласия «пакетом»

Следующие разрешения должны запрашиваться отдельно:
1. получение и закрытое изучение информации;
2. хранение ограниченной записи;
3. связь с конкретным названным человеком или организацией;
4. передача определённых сведений конкретному получателю;
5. направление обращения или подача заявления;
6. публикация имени, изображения, истории, цитаты или отзыва;
7. использование сведений для исследований, аналитики или улучшения моделей;
8. принятие, подписание, передача или хранение имущества;
9. принятие финансовых обязательств или проведение операций.

Человек может дать одно разрешение и отказать во всех остальных. Заранее отмеченные варианты, молчание, срочность или принятие подарка не являются согласием на посторонние действия.

### 4. Осознанное и добровольное решение

До запроса согласия необходимо понятным языком объяснить:
- что произойдёт и кто будет действовать;
- какие сведения, доступ или имущество затрагиваются;
- вероятные последствия и существенные риски;
- что является необязательным, а что действительно необходимо;
- можно ли отменить действие;
- что отзыв согласия может и чего не может обратить;
- существуют ли законные обязанности по хранению записей.

Нельзя добиваться согласия угрозами, обманом, стыдом, изнурением, искусственной срочностью, повторным давлением или утверждением, что жизненно важная помощь будет прекращена без предоставления постороннего разрешения.

Если на решение могут влиять языковые трудности, инвалидность, стресс или недостаток понимания, следует предоставить разумное время, перевод, доступное объяснение и возможность независимой поддержки. Нельзя автоматически считать человека неспособным принимать решения.

### 5. Срок, истечение и повторное согласие

Разрешения должны иметь ограниченный срок и прекращаться в указанное время либо после достижения заявленной цели — в зависимости от того, что наступит раньше, если иной законный срок ясно не согласован.

Разрешение не продлевается автоматически для существенно иной цели. Новый получатель, новая категория данных, дополнительная площадка публикации, расширение аудитории, новая операция или существенно изменённые условия требуют нового согласия.

Истёкшее разрешение не может служить основанием для новых действий.

### 6. Отзыв и его реальные пределы

Человек может отозвать разрешение на будущие действия через доступный канал связи. Система должна:
- зафиксировать отзыв и время его вступления в силу;
- остановить будущие действия в отозванном объёме;
- уведомить уполномоченных участников, которым это необходимо знать;
- отозвать технические ключи и разрешения доступа, если такая возможность существует;
- прекратить дальнейшую необязательную передачу и публикацию на основании отозванного разрешения;
- честно объяснить, какие действия уже нельзя обратить и какие сведения требуется хранить по закону.

Отзыв не может магически отменить уже завершённое действие, вернуть сведения, которые законно получил другой участник, или удалить записи, обязательные к хранению по закону. Эти ограничения необходимо объяснять честно. Они не могут служить оправданием для продолжения необязательного использования данных в будущем.

### 7. ИИ и делегированные полномочия

ИИ может помочь сформулировать понятный запрос согласия, перевести его, записать точные границы разрешения, выявить неоднозначность, напомнить об истечении срока и технически соблюдать ограничения — если подключённые системы действительно поддерживают такую возможность.

ИИ не вправе:
- выводить согласие из молчания, вежливости, благодарности, прежнего поведения или принятия помощи;
- расширять объём или срок разрешения;
- трактовать общие слова «помоги мне» или «делай всё необходимое» как неограниченные полномочия;
- разрешать себе или другому агенту действия за пределами зафиксированного объёма;
- скрывать неопределённость, техническую невозможность или уже совершённое действие;
- заявлять, что отзыв технически исполнен, пока соответствующая система этого не подтвердила.

Полномочие человека должно быть явным, относимым к конкретному лицу и ограниченным. Если техническая система не может обеспечить установленную границу, это ограничение необходимо раскрыть; нельзя изображать неработающую защиту как действующую.

### 8. Запись согласия и журнал действий

Минимальная запись согласия должна содержать:
- уникальный идентификатор;
- лицо или уполномоченного представителя с использованием минимально необходимых идентификационных данных;
- точный объём и цель;
- получателей действий и категории данных;
- время начала, срок окончания и статус;
- версию объяснения, представленного человеку;
- способ подтверждения;
- последующие изменения, отзыв и подтверждения исполнения;
- технические ограничения и нерешённые вопросы.

Запись должна оставаться закрытой, защищённой от несанкционированного доступа и храниться только столько, сколько необходимо или требуется законом. Нельзя публиковать записи согласия или использовать их для постороннего профилирования.

### 9. Конфликты полномочий, представители и третьи лица

Представитель может дать согласие только в пределах действительных законных полномочий и с соблюдением прав самого человека. По возможности затронутое лицо должно непосредственно участвовать в решении и получать поддержку для выражения собственной воли.

Согласие одного человека не даёт права раскрывать частные сведения другого человека или управлять его решениями. Коллективное согласие не заменяет индивидуальное там, где затрагиваются индивидуальные права.

Если полномочия оспариваются, неясны, истекли или выходят за пределы представительства, действие приостанавливается до независимого квалифицированного разъяснения.

### 10. Проверочные сценарии — НЕ ПРОВОДИЛИСЬ

- Разрешение закрыто изучить сообщение не разрешает связываться с его отправителем.
- Разрешение обратиться в одну названную организацию не разрешает обращаться в другие.
- Разрешение на закрытый анализ не разрешает публичную публикацию или обучение модели.
- Получатель принимает физический подарок, но отказывается от фотографий: подарок не ставится в зависимость от публичности.
- Разрешение истекает: новые действия на его основании не начинаются.
- Человек отзывает разрешение до действия: действие останавливается там, где это технически и юридически возможно.
- Уже переданные сведения невозможно вернуть: ограничение объясняется, дальнейшая необязательная передача прекращается.
- ИИ получает фразу «делай всё необходимое»: он запрашивает конкретные границы вместо предположения о неограниченных полномочиях.
- Интеграция не умеет отзывать доступ: ограничение раскрывается, запускается ручное ограничение доступа; ложное заявление об успехе запрещено.

---

**Governance note:** This protocol is a proposed standard. It does not itself create a deployed consent-management service, legal certification, or guarantee. Technical enforcement must be tested in each actual integration.  
**Примечание:** Это предлагаемый стандарт. Сам по себе он не создаёт действующую службу управления согласиями, юридическую сертификацию или гарантию. Техническое исполнение необходимо проверять отдельно в каждой реальной интеграции.
