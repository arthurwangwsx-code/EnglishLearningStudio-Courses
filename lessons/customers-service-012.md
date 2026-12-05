# 区分期望与已承诺事项 · Separate Expectations from What Was Actually Confirmed

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-012",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "区分期望与已承诺事项",
  "titleEnglish": "Separate Expectations from What Was Actually Confirmed",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "核对原沟通措辞并理解顾客的合理期待",
    "解释差异而不把文字核对用来责备顾客"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading"
  ],
  "status": "published",
  "rights": "original",
  "license": "Owner-authorized original educational content for official EnglishLearningStudio distribution and personal App use; independent teaching review pending.",
  "extensions": {
    "authoring": "individually-authored-owner-release",
    "humanReview": "pending",
    "publicationAuthorization": "owner-20261205",
    "audience": "adult"
  }
}
```

```els-block
{
  "id": "context",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "虚构课程用品预留沟通，讨论信息理解，不作合同效力或法律责任判断。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Read the message together, then find a useful next step\n\nA customer expects a personalised workbook to be ready on Friday. The earlier message says: 'We have received your request. We aim to prepare the workbook for Friday, once you confirm the name spelling.' The customer sent the spelling on Thursday evening, but did not receive a final collection confirmation. The assistant checks the message with the customer rather than saying that they read it badly. The wording described an aim with an outstanding input, not a confirmed collection slot. At the same time, the assistant recognises that the Friday reference could have shaped the customer's plan. She checks the actual preparation status and offers the next available collection time after confirming it with the production team. The service conversation can explain the gap and improve clarity without inventing a promise or using the gap as a reason to stop helping.\n\n顾客以为个性化讲义周五好，旧信是收到请求、确认姓名拼写后力争周五做。顾客周四晚才发拼写，未收最终取件确认。员工一起看而非怪看错；措辞是有待输入的目标非已确认取件时段，也承认周五提法影响安排。查实际制作，再与制作组核下个可取时间，解释差异仍继续帮助，不编旧承诺也不以文字当拒助理由。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "aim to不同于have confirmed，once…标前置输入，但不在本课判断法律含义。I can see why Friday shaped your plan承认期待来源，不等于虚构原信无条件保证。Let's check the wording together中性共查，next available time须实际核。不用you misunderstood当终点，发现表达易误会也应考虑改进后续通知。",
  "examples": [
    {
      "english": "The message described an aim, not a confirmed collection slot.",
      "chinese": "信描述目标非已定取件时段。"
    },
    {
      "english": "I can see why the Friday reference shaped your plan.",
      "chinese": "理解提周五影响你安排。"
    },
    {
      "english": "Let me check the actual status and next available time.",
      "chinese": "查真实状态与下可取时间。"
    }
  ]
}
```

```els-block
{
  "id": "check-01",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "旧信明确还需要什么输入？",
  "choices": [
    {
      "id": "option-1",
      "text": "A new unrelated payment"
    },
    {
      "id": "option-2",
      "text": "Confirmation of the name spelling"
    },
    {
      "id": "option-3",
      "text": "The customer to cancel every other plan"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "once you confirm the name spelling是明确前置输入，顾客周四晚才补。材料没有新增付款要求，更无取消其他计划条件；核文字不应擅增顾客义务。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "最合适服务态度是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Use the wording gap to stop helping"
    },
    {
      "id": "option-2",
      "text": "Pretend an unconditional Friday slot was confirmed"
    },
    {
      "id": "option-3",
      "text": "Explain the wording, acknowledge the plan impact and check a real next option"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "材料要求共查措辞、承认期待及查实际可行下一步。既不能凭空改写无条件承诺，也不能用文字差异责怪后结束帮助，解释与服务行动应同时存在。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写员工回应，说明旧信是确认拼写后的周五目标而非最终取件确认，承认周五让顾客安排，查制作状态及核实下次可取时间，不作法律结论或归责。",
  "successCriteria": [
    "原措辞状态准确",
    "期待影响被理解",
    "继续查真实选项"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's look at the earlier message together. It said we aimed for Friday once the name spelling was confirmed; it wasn't a final collection confirmation. I can see why the Friday reference affected your plans. I'll check the current preparation status and confirm the next available collection time with production. I don't want to invent an earlier promise or use the wording difference as a reason to leave you without help.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "顾客说你们答应周五，你先共看原句，解释目标与确认，再承认影响并给查证动作，不教训对方阅读。",
  "successCriteria": [
    "不责备不伪造",
    "目标确认区分",
    "帮助继续"
  ],
  "referenceTurnIds": []
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：成人展览图册旧信说收到封面批准后争取周二印，批准周一晚才来，顾客以为周二能取但无确认。写服务回应，承认期待、核原文、查印刷与真实可取时间，不下法律判断。",
  "successCriteria": [
    "封面批准前置",
    "周二目标非取件确认",
    "查状态并帮助"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The earlier message said we aimed to print on Tuesday after cover approval; it did not confirm a collection slot. I understand why Tuesday became part of your plan. Since approval arrived on Monday evening, I'll check the printing status and ask the team for the next available collection time. We can clarify the difference while still helping you find a practical arrangement, rather than blame you or invent a confirmation that was never sent.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：aim to与最终确认是否同义？解释文字差异后就应停止帮助吗？核对不同，也不应。明天用图册例子先逐字核实际说过什么，再说明顾客为何期待，最后给真实下一步。本课只训练沟通，不把用词当作法律责任结论；清晰与同理都应保留，而非用其一排斥另一。"
}
```
