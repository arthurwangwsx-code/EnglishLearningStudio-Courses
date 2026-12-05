# 澄清客户问题 · Clarify What Is Not Working

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-006",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "澄清客户问题",
  "titleEnglish": "Clarify What Is Not Working",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "用中性追问定位顾客问题发生位置",
    "核实理解而不先指责使用方式"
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
  "markdown": "虚构成人课程资料服务，顾客说文件有问题，员工先区分打不开和缺页。"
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
      "id": "s",
      "name": "Staff — Mina"
    },
    {
      "id": "c",
      "name": "Customer — Joel"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "There's a problem with the course pack you sent. I can't use it for tomorrow's class.",
      "chinese": "课程资料有问题，明天课用不了。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I'm sorry you're having difficulty. Does the file fail to open, or is something missing after you open it?",
      "chinese": "抱歉不便，是打不开还是打开后缺东西？"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "It opens, but I only see pages one to six. The task refers to a chart on page eight.",
      "chinese": "能开但只见一到六页，任务指第八页图。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Thank you. So the file opens, but the chart page is missing. Is that correct?",
      "chinese": "所以能打开但图表页缺，对吗？"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Yes. I thought I had to change an app setting, but the page list ends at six.",
      "chinese": "对，我以为得改软件设置，但页列表到六结束。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "I understand. I'll check the pack we sent and look for the complete version. You don't need to change settings just on the basis of this missing page.",
      "chinese": "明白，核已发资料找完整版；不用仅因缺页就改设置。"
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
  "explanation": "Does it fail to open, or…?提供有区分力问题，而不是猜顾客不会用。after you open it锁定发生阶段，So…Is that correct?总结已知。I thought…说明顾客此前解释，员工仍按可见页列表查源文件，不把假设当诊断。I'll check说明下一步而非承诺未找到的完整版本已经发出。",
  "examples": [
    {
      "english": "Does the file fail to open, or is a page missing?",
      "chinese": "打不开还是缺页？"
    },
    {
      "english": "The file opens, but the page list ends at six.",
      "chinese": "能开但列表只到六。"
    },
    {
      "english": "I'll check the version we sent.",
      "chinese": "会核已发版本。"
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
  "prompt": "实际已澄清问题是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The file cannot open at all"
    },
    {
      "id": "option-2",
      "text": "The file opens but lacks the chart page"
    },
    {
      "id": "option-3",
      "text": "The customer's app definitely needs reinstalling"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Joel说能开且页列表一至六，任务提第八页图，故定位缺页。材料不支持软件重装诊断，澄清过程应减少猜测而不是把顾客最初假设当确认事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "员工先给两个可能问题的作用是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To blame the customer without listening"
    },
    {
      "id": "option-2",
      "text": "To make the customer change unrelated settings"
    },
    {
      "id": "option-3",
      "text": "To distinguish opening failure from missing content"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "追问将无法使用拆成打不开或内容缺失，得到可查源文件的线索。它不指责，也没有要求改无关设置，服务人员须让问题定位指导真实下一步。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Mina的服务回复，承认不便，复述能开但页只六、任务需八页图，请确认，再说明核已发资料找完整版；别直接叫顾客改设置或声称已修好。",
  "successCriteria": [
    "问题阶段明确",
    "复述可纠正",
    "下一步不虚报完成"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm sorry for the difficulty. The file opens, but the page list ends at six and the task needs the chart on page eight. Have I understood correctly? I'll check the version we sent and look for the complete pack. We shouldn't assume an app setting is the cause just because a page is missing.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "顾客先只说用不了，你用两项中性问题定位，再请对方核你的总结。",
  "successCriteria": [
    "不急着诊断",
    "追问有区分力",
    "行动对应问题"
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
  "prompt": "新情境：顾客说成人活动票有问题，澄清能显示但姓名拼写错，不是打不开。写回应复述并问正确拼写、核登记记录，不要求重装软件或假称票已更新。",
  "successCriteria": [
    "显示与姓名错区分",
    "问正确拼写",
    "查记录未冒称已改"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm sorry for the trouble. To check my understanding, the ticket displays correctly but your name is misspelled; it isn't an opening problem. Could you confirm the correct spelling? I'll compare it with the registration record and check how to correct the ticket. I haven't updated it yet, and there's no reason to reinstall software based on the spelling issue alone.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：顾客说用不了能直接诊断软件坏了吗？页缺与打不开有何不同？核对不能，分别是打开后内容与访问阶段。明天用票名拼错情境先定位再复述，让问题线索决定查记录而非改设置。有效澄清应减少不必要动作，不是把每个顾客都送入同一套排错脚本。"
}
```
