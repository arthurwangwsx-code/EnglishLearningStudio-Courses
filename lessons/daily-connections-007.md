# 邀请朋友见面 · An invitation with enough details

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "daily-connections-007",
  "revision": 2,
  "categoryId": "daily-connections",
  "title": "邀请朋友见面",
  "titleEnglish": "An invitation with enough details",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "从邀请信息中提取活动、时间、会合地点和回复方式。",
    "发出信息完整但不过度施压的简短邀请。"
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
  "markdown": "你收到朋友发来的周末活动消息。先判断对方是在邀请、建议还是要求，再据此写自己的邀请，不要漏掉让对方作决定所需的信息。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A message from Priya\n\nHi Eli! Would you like to join me at the small photography exhibition on Sunday? It opens at eleven, but I suggest we meet at the station entrance at ten forty-five. The gallery is a ten-minute walk from there. I'm planning to stay for about an hour, then have a snack nearby. You don't need to know much about photography; I just want some company. Please let me know by Friday evening if you can come. If Sunday doesn't work for you, that's fine—we can do something another time. Priya\n\nEli，你好！星期日想和我一起看小型摄影展吗？展览十一点开放，不过我建议十点四十五在车站入口会合。从那里步行到画廊约十分钟。我打算看一小时左右，然后在附近吃点东西。你不必懂很多摄影，我只是想有人作伴。请在星期五晚上前告诉我能否来。如果星期日不合适也没关系，我们可以另找时间做点别的。Priya"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "Would you like to…?提出邀请，比直接说You must come更尊重对方选择。Let's…和I suggest we…都可提出安排，但要把建议与已经确定的事实分开：展览开放时间是eleven，会合建议是ten forty-five。by Friday evening表示回复期限，不是活动日期。完整邀请还应交代会合地点和大致时长，让对方判断是否方便。",
  "examples": [
    {
      "english": "Would you like to visit the exhibition with me?",
      "chinese": "你愿意和我一起看展览吗？"
    },
    {
      "english": "I suggest we meet at the main entrance.",
      "chinese": "我建议在正门会合。"
    },
    {
      "english": "Please let me know by Thursday evening.",
      "chinese": "请在星期四晚上前告诉我。"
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
  "prompt": "When does Priya suggest meeting Eli?",
  "choices": [
    {
      "id": "option-1",
      "text": "Sunday at ten forty-five."
    },
    {
      "id": "option-2",
      "text": "Friday at eleven."
    },
    {
      "id": "option-3",
      "text": "Sunday at the end of the exhibition."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "活动在星期日，建议会合时间是十点四十五。星期五晚上是回复期限；十一点是展览开放时间，不能把这些不同用途的时间合并成会合安排。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Which invitation leaves Eli a real choice?",
  "choices": [
    {
      "id": "option-1",
      "text": "You must come because I need company."
    },
    {
      "id": "option-2",
      "text": "You don't know photography, so you cannot come."
    },
    {
      "id": "option-3",
      "text": "Would you like to join me? If Sunday doesn't work, that's fine."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "第三项保留邀请和婉拒空间，符合原消息语气。原文没有要求Eli必须陪同，也没有把摄影知识作为参加条件，另外两项都改变了信息与人际含义。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Priya写一个更短的邀请，保留星期日摄影展、十点四十五车站入口会合和星期五晚上前回复三个关键信息，并说明对方不方便也可以拒绝。",
  "successCriteria": [
    "活动与会合信息齐全。",
    "回复期限和活动日期分开。",
    "语气给对方选择空间。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like to visit the photography exhibition with me on Sunday? Let's meet at the station entrance at ten forty-five. Please let me know by Friday evening. If you can't come, that's completely fine.",
  "minimumWords": 28,
  "maximumWords": 70
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "向伙伴发出一次完整邀请，说明做什么、哪天几点、在哪里会合和大约多久。最后留出拒绝或提出其他时间的空间，再听伙伴复述安排。",
  "successCriteria": [
    "邀请信息足够具体。",
    "不把建议说成必须服从的要求。",
    "复述后能发现漏掉的细节。"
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
  "prompt": "你想邀请同学星期六参加河边素描活动，九点半在游客中心会合，活动约两小时，请星期四中午前回复。写一则新的邀请，避免沿用摄影展和车站信息。",
  "successCriteria": [
    "新活动、时间和地点准确。",
    "回复期限明确。",
    "语气友好且可拒绝。"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like to join the riverside sketching activity on Saturday? We can meet at the visitor centre at nine thirty and stay for about two hours. Please let me know by Thursday lunchtime. No problem if you're busy.",
  "minimumWords": 30,
  "maximumWords": 75
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "## 邀请的信息清单\n1. 活动时间、会合时间和回复期限有什么区别？\n2. 哪个表达能自然发出邀请？\n3. 为什么给出拒绝空间很重要？\n\n**自检线索：** 分别决定何时参加、何时见面和何时答复；Would you like to…?；邀请需要尊重对方选择。重新写一条你自己的活动邀请，再遮住原文让伙伴提问：Where、When、How long、Reply by when？检查是否每项都有答案。"
}
```
