# 请求同事协助 · Asking a Colleague for a Specific Favour

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-006",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "请求同事协助",
  "titleEnglish": "Asking a Colleague for a Specific Favour",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "提出范围时间明确的协助请求",
    "接受同事可用性并给替代方案"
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
  "markdown": "虚构同事准备两页活动说明，学习请求而不把对方默认为随时可用。"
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
      "name": "Jo"
    },
    {
      "id": "b",
      "name": "Ava"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could you help me check one section of the event guide? I need a second reader for the two sentences about the entrance.",
      "chinese": "能帮查活动指南一段吗？想找人看入口两句。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I might be able to. When do you need it, and are you asking for the whole guide to be edited?",
      "chinese": "可能能，何时要，是要改整份吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "By three tomorrow, if possible. Just the entrance section for clarity, not a full edit or a final approval.",
      "chinese": "若可明天三点前，只看入口清楚不全改也不最终批准。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I have time tomorrow morning. Please mark the section and tell me what the reader needs to understand.",
      "chinese": "明早有时间，请标段并说读者需懂什么。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. If your plans change, let me know and I can ask someone else rather than assume you're still available.",
      "chinese": "谢谢，如安排变告诉我，可另找人不假你仍有空。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "That works. I'll comment on those two sentences in the morning, and you can decide what to revise.",
      "chinese": "行，明早给两句意见，你决定如何改。"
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
  "explanation": "Could you help me…?礼貌请求，by three tomorrow给截止，just one section划范围。for clarity说明检查目的，不等于full edit或final approval。if possible保留可用性，let me know if plans change建立更新方式。请求应让同事能判断工作量与时间，再确认愿承担部分；不把同意看两句扩大成负责整个指南。",
  "examples": [
    {
      "english": "Could you check just the entrance section for clarity?",
      "chinese": "能只看入口段是否清楚吗？"
    },
    {
      "english": "I need comments by three tomorrow, if possible.",
      "chinese": "若可明天三点前要意见。"
    },
    {
      "english": "Please tell me if your availability changes.",
      "chinese": "若空闲改变请告知。"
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
  "prompt": "Jo请求Ava承担什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Comments on two entrance sentences for clarity"
    },
    {
      "id": "option-2",
      "text": "Editing and approving the entire guide"
    },
    {
      "id": "option-3",
      "text": "Running the whole event"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Jo明确两句入口说明的清晰度，否定全编辑与最终批准。范围具体让Ava能评估，不能把小协助请求扩成对整活动负责。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Ava同意何时给意见？",
  "choices": [
    {
      "id": "option-1",
      "text": "Tomorrow morning"
    },
    {
      "id": "option-2",
      "text": "Immediately without reading"
    },
    {
      "id": "option-3",
      "text": "After an unspecified month"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ava说明早有空并复述明早评论，早于Jo明天三点截止。不是即时答应完成，也不是无限期承诺；若时间变化还要告知。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Jo写请求消息，说明只两句入口清晰度、明天三点前、请确认可用并标段，强调非全编辑最终批准，时间变可另找人，不对同事施压。",
  "successCriteria": [
    "范围目的明确",
    "截止与可用性",
    "小协助不扩责任"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you read the two marked entrance sentences in the event guide for clarity? I need comments by three tomorrow, if you have time. This is not a full edit or final approval. I'll explain what visitors need to understand. Please let me know if your availability changes so I can arrange another reader.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练提出小范围请求，同伴问范围时间后准确回应，并接受其不能马上做。",
  "successCriteria": [
    "请求可估工作量",
    "截止明确",
    "不默认为已承担更多"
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
  "prompt": "新情境：你请志愿同伴只核展览地图三个房间标签，周五中午前，不要重设计整图或批准活动。写请求，允许无空时告知并另安排。",
  "successCriteria": [
    "三标签限定",
    "周五中午",
    "不扩为重设计与审批"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check the three marked room labels on the exhibition map by Friday noon, if you have time? I'm asking only whether the labels are clear, not for a complete redesign or approval of the event. Please tell me if you can't fit it in, and I'll find another way to get the check done.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：看两句是否等于全指南批准？if possible是否可以忽略同事时间？核对不是、要确认可用。用范围、目的、截止、更新四项写请求。明天换地图标签，保留同伴可以说不或改变安排的空间；具体礼貌并非只加please，还要让对方知道究竟答应了多大任务。"
}
```
