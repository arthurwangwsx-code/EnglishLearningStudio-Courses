# 写短邀请与回应 · Write an Invitation and a Clear Reply

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "writing-expression-004",
  "revision": 2,
  "categoryId": "writing-expression",
  "title": "写短邀请与回应",
  "titleEnglish": "Write an Invitation and a Clear Reply",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "邀请中提供活动时间地点",
    "回应明确接受或婉拒并处理缺项"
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
  "markdown": "阅读两个成人为周末散步互发的虚构短消息，注意邀请和回复各承担什么信息。"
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
      "id": "a",
      "name": "Mina"
    },
    {
      "id": "b",
      "name": "Cal"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Would you like to join our short walk on Sunday? We meet at ten beside the library entrance.",
      "chinese": "周日短散步吗？十点图书馆入口旁见。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Thanks for asking. I'd like to come. How long is the walk?",
      "chinese": "谢谢，想来，多久？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "About one hour. We finish near the river cafe, but we don't need to buy anything there.",
      "chinese": "约一小时，河边咖啡馆附近结束，无需消费。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "That works for me. I'll be at the library entrance at ten.",
      "chinese": "合适，十点入口到。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Great. Bring a light bag and some water if you want.",
      "chinese": "好，可带轻包水。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Thank you. See you on Sunday morning.",
      "chinese": "谢谢，周日上午见。"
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
  "explanation": "邀请用Would you like to…?后动词原形，含what/when/where使对方能决定。接受可Thanks,I'd like to并读回关键时间地点；不确定时先问缺项，别只回maybe让人不知人数。婉拒可Thank you,but I can't…加简短原因，不必暴露私事。回应应与当前确定程度一致，例中问时长后才明确确认。",
  "examples": [
    {
      "english": "Would you like to join our walk?",
      "chinese": "想加入散步吗？"
    },
    {
      "english": "I'd like to come. How long is it?",
      "chinese": "想来，多久？"
    },
    {
      "english": "Thanks, but I can't come on Sunday.",
      "chinese": "谢谢，但周日不能来。"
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
  "prompt": "邀请已给哪三项核心信息？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only the weather and price"
    },
    {
      "id": "option-2",
      "text": "Activity, Sunday at ten, library entrance"
    },
    {
      "id": "option-3",
      "text": "Everyone's private address"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "散步、周日十点、图书馆入口直接给活动时间地点；时长随后问清。天气价钱私人地址不在邀请核心原文，不能用常见邀请内容替代已给事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪回复明确接受并便于安排？",
  "choices": [
    {
      "id": "option-1",
      "text": "Maybe whatever with no answer"
    },
    {
      "id": "option-2",
      "text": "I can never understand any invitation"
    },
    {
      "id": "option-3",
      "text": "Thanks, I'll meet you at the library entrance at ten on Sunday."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "读回周日十点入口并说I'll meet是清楚接受。只有maybe不明确是否来，过度泛化也不回应此邀请；有缺项可先具体问再确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写一份散步邀请与一份接受回复，邀请含周日十点入口和约一小时，回复礼貌并读回关键信息。两段合计建议字数，不增加收费或真实私人地址。",
  "successCriteria": [
    "邀请三要素",
    "回复状态清楚",
    "礼貌且可行动"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like to join our walk on Sunday at ten? We meet at the library entrance and walk for about an hour. Thanks for inviting me. I'd like to come, and I'll meet you at the entrance at ten on Sunday.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "模拟邀请与回应两角色，先问一项缺信息，再明确接受或婉拒，录回检查是否留下人数悬念。",
  "successCriteria": [
    "问题具体",
    "状态明确",
    "时间地点准确"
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
  "prompt": "新情境：周六三点社区二号室桌游约两小时，你另有安排不能来。写邀请和礼貌拒绝并祝活动顺利，不复用散步时间或编复杂私人原因。",
  "successCriteria": [
    "新邀请信息完整",
    "拒绝明确礼貌",
    "不误读为接受"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like to play board games on Saturday at three in Room Two at the centre? We plan about two hours. Thank you for the invitation, but I can't come on Saturday. I have another plan. I hope you all have a good afternoon.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合消息回答：邀请哪三个信息帮助决定？只回maybe算明确接受吗？核对活动时间地点与不算。明天换活动写邀请及两种回复，一接受一拒绝，再读回安排核错。也问缺时长时怎样办；具体提问而非猜。短消息不需很长，但应让邀请者知道下一步如何安排，并保留礼貌自然的语气。"
}
```
