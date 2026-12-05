# 回答简单现场问题 · Answer a Simple Question During a Talk

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-009",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "回答简单现场问题",
  "titleEnglish": "Answer a Simple Question During a Talk",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "先回应提问范围再给已知事实",
    "未知时承认并给具体查证回复安排"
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
  "markdown": "虚构成人课程资料展示现场问答，不要求演讲者为了流畅编造答案。"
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
      "id": "p",
      "name": "Presenter — Leo"
    },
    {
      "id": "a",
      "name": "Audience — Mira"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "You said the course pack has six sections. Does every section include a practice task, or are some only for reading?",
      "chinese": "你说六部分，每部分有练习还是有些只阅读？"
    },
    {
      "id": "turn-02",
      "roleId": "p",
      "english": "Each of the six sections includes a short practice task. The first section has a simple matching task, and later sections include short written responses.",
      "chinese": "六部分都有短练习，首部配对，后面短写作。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. Are large-print copies available for the first session?",
      "chinese": "首课有大字版吗？"
    },
    {
      "id": "turn-04",
      "roleId": "p",
      "english": "I don't have that information yet. I need to check with the course administrator rather than guess from the standard pack.",
      "chinese": "尚无信息，需问管理员，不能凭标准版猜。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Could you let the group know before Friday?",
      "chinese": "周五前能告诉小组吗？"
    },
    {
      "id": "turn-06",
      "roleId": "p",
      "english": "I'll ask today and send an update by Thursday afternoon. If availability is still being checked, I'll explain that and give the next reply time.",
      "chinese": "今天问，周四下午前更新，如可用性仍核就说明和下次时间。"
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
  "explanation": "Does every…?问范围，Each of the six…直接回应，不绕回原演示所有内容。I don't have that information yet承认未知，need to check with…给核查对象。send an update不等于保证大字版届时一定存在，若仍未定须讲清。短问答可先答案再简例，避免因为临场压力夸称所有特殊需求都已满足。",
  "examples": [
    {
      "english": "Each section includes a short practice task.",
      "chinese": "每部分都有短练习。"
    },
    {
      "english": "I need to check with the administrator.",
      "chinese": "需向管理员核实。"
    },
    {
      "english": "I'll send an update by Thursday afternoon.",
      "chinese": "周四下午前给更新。"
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
  "prompt": "Leo对大字版目前知道什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every learner already has a large-print copy"
    },
    {
      "id": "option-2",
      "text": "Availability still needs checking"
    },
    {
      "id": "option-3",
      "text": "The request must be refused"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Leo明确尚无信息，要问管理员。未知不等于全部已准备，也不是拒绝需求；可靠回应应说核查和更新安排，而不是在两个无据结论间选一。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周四下午前承诺的具体是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Delivery of every possible format"
    },
    {
      "id": "option-2",
      "text": "A completed answer regardless of missing information"
    },
    {
      "id": "option-3",
      "text": "An update, including any unresolved availability"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "他承诺更新，如可用性还核就说明及给下次时间。更新可包含未决状态，不是保证所有格式交付；区分回复安排与最终供应结果是本题重点。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Leo写现场回答摘要，先说明六部分各有练习并举首部配对，再答大字版未知、今日问管理员、周四下午前更新含缺项时的下次回复。",
  "successCriteria": [
    "直接回答已知范围",
    "未知不猜",
    "核查与更新时间"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Each of the six sections has a short practice task; the first uses matching. I don't yet know whether large-print copies will be available for the first session. I'll ask the administrator today and update the group by Thursday afternoon. If availability is still being checked, I'll explain what remains open and when to expect another reply.",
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
  "prompt": "伙伴先问一个你有资料的问题再问无资料的问题，分别直接答与说明核查，不把所有问题都拖后或都乱答。",
  "successCriteria": [
    "已知给实答",
    "未知诚实",
    "跟进可追踪"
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
  "prompt": "新情境：你介绍成人工艺课，四单元各有展示任务，首单元展示草图；有人问晚到者有无回看，你不知道，今天问协调人、周二午前更新。写合适回答，不保证一定有录影。",
  "successCriteria": [
    "四单元任务实答",
    "回看未知",
    "今天问周二午前回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "All four units include a presentation task; in the first, learners show a sketch. I don't yet know whether a replay is available for late arrivals. I'll ask the coordinator today and send an update by Tuesday noon. If the arrangement is still being checked, I'll say so and give a further reply time rather than promise a recording that may not exist.",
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
  "markdown": "闭书回答：有资料与没资料的问题应同样拖后吗？承诺更新是否等于保证大字版供应？核对不必，已知可直接答；更新不等于结果保证。明天练两轮随机问答，用简短例子支持已知，用对象时间支持待查。流利不应建立在猜答案之上，也别借诚实未知回避本来知道的简单问题。"
}
```
