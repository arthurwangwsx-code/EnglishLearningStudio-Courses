# 表达基本赞同 · Agreeing With a Particular Point

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-004",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "表达基本赞同",
  "titleEnglish": "Agreeing With a Particular Point",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "表达基本赞同并给简单理由",
    "明确赞同范围而不假定全盘同意"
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
  "markdown": "虚构同事讨论培训安排，可同意一个点同时另有问题。"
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
      "name": "Rosa"
    },
    {
      "id": "b",
      "name": "Kim"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I think we should put the short examples before the long explanation. What do you think?",
      "chinese": "我想短例放长解释前，怎么看？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I agree with that order. An example helps me understand the topic first.",
      "chinese": "同意顺序，例子先帮懂主题。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Great. Do you also agree with the ten o'clock start?",
      "chinese": "也同意十点开始吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I'm not sure about the time yet. I need to check my calendar.",
      "chinese": "时间尚不确定，需查日历。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That's fine. So we agree on the order, but the start time is still open.",
      "chinese": "好，顺序同意，开始时间待定。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Exactly. I'll check the time and reply after lunch.",
      "chinese": "对，午饭后核好回复。"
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
  "explanation": "I agree with that order赞同具体顺序，I agree on the plan可说就方案达成一致，但需看上下文范围。because或简单第二句给理由。I'm not sure…yet保留另项未知，不等于反对所有内容。So we agree on X, but Y is open分别总结共识与待定；一句yes不应被转述成对全部时间、地点与责任都同意。",
  "examples": [
    {
      "english": "I agree with putting examples first.",
      "chinese": "同意先例子。"
    },
    {
      "english": "I'm not sure about the start time yet.",
      "chinese": "开始时刻还不确定。"
    },
    {
      "english": "We agree on the order, not the time yet.",
      "chinese": "顺序同意，时间尚未。"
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
  "prompt": "Kim明确同意什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The examples-before-explanation order"
    },
    {
      "id": "option-2",
      "text": "Every detail including ten o'clock"
    },
    {
      "id": "option-3",
      "text": "Nothing in the whole discussion"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Kim同意示例在前并给理由，但十点需要查日历。赞同范围是顺序，不是全部细节，也不是因为时间未定就没有任何共识。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Kim何时说会回复时间？",
  "choices": [
    {
      "id": "option-1",
      "text": "After lunch"
    },
    {
      "id": "option-2",
      "text": "Before the invented meeting last week"
    },
    {
      "id": "option-3",
      "text": "Never, because all plans are final"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "最后说明午后检查并回复，为待定项给下一步。材料没有上周已核或全部最终，不能把尚未确定时间误写成完成确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Kim写给Rosa的短答复，同意例子在前并说帮助理解，十点尚待日历、午饭后回复。不要只写yes让对方以为时间也已同意。",
  "successCriteria": [
    "赞同对象具体",
    "简单理由",
    "时间待查及回复"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I agree with putting the short examples before the long explanation because that helps me understand the topic. I'm not sure about the ten o'clock start yet. I'll check my calendar and reply after lunch, so the order is agreed but the time is still open.",
  "minimumWords": 35,
  "maximumWords": 65
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "一人提出两个安排，你同意一个并给理由，另一个明确待查而不假装赞同。",
  "successCriteria": [
    "范围不含糊",
    "理由与对象相连",
    "待定有后续"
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
  "prompt": "新情境：社区展览先看画再讨论你同意，但周六两点能否参加需查，晚上回复。写有限赞同，不沿用培训例子与午饭时点。",
  "successCriteria": [
    "先看后谈赞同",
    "周六两点待查",
    "晚上回复"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I agree that we should look at the paintings before discussing them. It gives us something clear to talk about. I still need to check whether Saturday at two works for me. I'll reply this evening, so please keep the time unconfirmed for now.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：同意顺序能自动同意十点吗？时间待定等于否定顺序吗？核对都不能。用I agree with说明对象，再用I'm not sure about另列问题。明天换看画活动练有限赞同，保留理由与回复节点；基本同意也可清楚，不靠一句宽泛yes掩盖自己尚未确认的部分。"
}
```
