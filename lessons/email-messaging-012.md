# 说明任务延期 · Explain a Delay and Its Practical Impact

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-012",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "说明任务延期",
  "titleEnglish": "Explain a Delay and Its Practical Impact",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "尽早说明延期、原因、影响与新安排",
    "用可交付的部分成果降低对方等待成本"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "listening"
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
  "markdown": "虚构团队制作双语展签，练习延期沟通而不是把理由写成免责。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "dialogue",
  "page": 1,
  "required": true,
  "roles": [
    {
      "id": "e",
      "name": "Elena"
    },
    {
      "id": "m",
      "name": "Marcus"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "e",
      "english": "Marcus, I need to update you about the bilingual labels due tomorrow morning. I found two inconsistent names while checking the source notes, and I need clarification before I can finish those entries.",
      "chinese": "更新明早交的双语展签：源注释两处名称不一致，需澄清才能完成两条。"
    },
    {
      "id": "turn-02",
      "roleId": "m",
      "english": "Thanks for telling me now. Does that affect every label, or only those two? The designer is arranging the pages tomorrow afternoon.",
      "chinese": "谢谢提前说。全受影响还是两条？设计师明下午排版。"
    },
    {
      "id": "turn-03",
      "roleId": "e",
      "english": "Only those two. I can send the other eight by the original deadline. For the remaining pair, I propose three tomorrow afternoon, but I'll confirm that after the source owner replies this evening.",
      "chinese": "只两条；其余八条照旧。两条建议明三点，今晚源负责人回后再确认。"
    },
    {
      "id": "turn-04",
      "roleId": "m",
      "english": "That would let the designer start with eight. Please mark the missing entries clearly, so they aren't mistaken for accidental gaps or replaced with invented wording.",
      "chinese": "八条可让设计先动，清楚标缺条，别被当无意遗漏或编字填。"
    },
    {
      "id": "turn-05",
      "roleId": "e",
      "english": "I will. I'm sorry for the disruption. I'll send the eight together with a note explaining the two open names, and update you this evening about the revised time.",
      "chinese": "会标，对打乱安排抱歉；八条附两名称未决说明，今晚更新新时间。"
    },
    {
      "id": "turn-06",
      "roleId": "m",
      "english": "That gives us a workable next step. I'll tell the designer which parts are ready and which still need checking.",
      "chinese": "有可行下一步，我告设计哪些好哪些待核。"
    }
  ]
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "I need to update you主动早报，due tomorrow morning连接原约定。only those two界定影响，the other eight by the original deadline给部分可交付结果。I propose…I'll confirm after…区分建议新时点与有把握承诺。道歉应与实际补救结合，不用长篇解释掩盖缺项，也不为了不延期而填入未经核实的名称。",
  "examples": [
    {
      "english": "The delay affects two entries, not the whole set.",
      "chinese": "延期涉及两条，不是全套。"
    },
    {
      "english": "I can send the other eight by the original deadline.",
      "chinese": "其余八条可按原截止发。"
    },
    {
      "english": "I'll confirm the revised time after the source owner replies.",
      "chinese": "源负责人回后确认新时间。"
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
  "prompt": "什么可以按原截止交？",
  "choices": [
    {
      "id": "option-1",
      "text": "All ten final labels without any checks"
    },
    {
      "id": "option-2",
      "text": "The other eight labels"
    },
    {
      "id": "option-3",
      "text": "Only an apology with no usable material"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Elena明确八条不受名称疑点影响可按时发，两条待核。既非十条全好，也不是只能道歉；范围澄清让设计师能先用真实完成的部分。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "明天下午三点目前是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "A proposed time to be confirmed after an evening reply"
    },
    {
      "id": "option-2",
      "text": "An already missed deadline from last week"
    },
    {
      "id": "option-3",
      "text": "Proof that the source owner has replied"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "发件人说propose且今晚获得回复后再确认。提出新时间不是证明外部依赖已完成，也不应在摘要中把它提升为无条件保证。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给Marcus的延期邮件，说明两名称需核、八条按原明早交、另两建议明三点待今晚确认，告知设计可先做八条，并为影响简短道歉。",
  "successCriteria": [
    "影响范围与原因",
    "部分交付与新时点状态",
    "今晚更新及道歉"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Marcus, two bilingual labels need clarification because the source notes use inconsistent names. I'm sorry for the disruption. I'll send the other eight by tomorrow morning as agreed, with the two missing entries clearly marked. I propose three tomorrow afternoon for the remaining pair, subject to the source owner's reply tonight. I'll update you this evening so the designer knows what is ready and what remains open.",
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
  "prompt": "伙伴担心整套延期，你解释受影响范围，提出可用八条和需要核实的新时间，让对方复述影响。",
  "successCriteria": [
    "原因不是推责",
    "部分成果可用",
    "新时间不夸保证"
  ],
  "referenceTurnIds": [
    "turn-05",
    "turn-06"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：成人课程资料十二页中三页图片说明待作者回，另九页可周四午前交，三页拟周五上午但今晚确认。给排版同事写延期说明及可先做部分，不编造图注。",
  "successCriteria": [
    "十二九三范围准",
    "原交与拟新交分开",
    "今晚更新缺图注标明"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi, three pages of the twelve-page course pack still need captions checked by the author. I can send the other nine by Thursday noon, as agreed, with the incomplete pages clearly identified. I'm sorry this changes the layout plan. Friday morning is my proposed time for the remaining pages; I'll confirm it after tonight's reply. You can start with the nine ready pages without inventing captions for the others.",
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
  "markdown": "闭书回答：延期沟通只说理由够吗？提议三点与承诺三点相同吗？核对还要范围、影响与补救，不相同。明天用十二页情境列原约定、受影响三页、九页可交、新时点及确认依赖。道歉简短即可，关键让合作方知道现在可以做什么和下一次何时得到更新。"
}
```
