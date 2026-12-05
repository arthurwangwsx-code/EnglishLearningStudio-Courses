# 介绍项目目标 · Say What a Project Is For

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-001",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "介绍项目目标",
  "titleEnglish": "Say What a Project Is For",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单句说明项目产物与使用目的",
    "区分本次范围和以后可能做的事情"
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
  "markdown": "虚构成人学习中心为新同事制作两页入门指南。"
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
      "name": "Aya"
    },
    {
      "id": "b",
      "name": "Ben"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "What is the goal of our small project this week?",
      "chinese": "本周小项目目标是什么？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "We want to make a two-page guide for new colleagues at the learning centre.",
      "chinese": "做给学习中心新同事的两页指南。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "What should the guide help them do?",
      "chinese": "指南帮他们做什么？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Find the main rooms and know who to ask for help.",
      "chinese": "找主要房间，知道找谁帮忙。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Are we writing a full course handbook too?",
      "chinese": "也写完整课程手册吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "No, not in this project. The goal is a short, useful guide, not every detail about every course.",
      "chinese": "本次不写，目标短有用指南非每课全部细节。"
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
  "explanation": "The goal is…说目标，We want to make…说产物，help them find…连接用途。for new colleagues标使用对象，not in this project界定这次范围，不代表以后永远不做。目标不是只有guide一个词，应说给谁、帮助做什么，才能避免两页入门被误听成完整课程手册。",
  "examples": [
    {
      "english": "The goal is a two-page guide for new colleagues.",
      "chinese": "目标给新同事两页指南。"
    },
    {
      "english": "It helps them find rooms and ask for help.",
      "chinese": "帮他们找房间和求助。"
    },
    {
      "english": "A full handbook is outside this project's scope.",
      "chinese": "完整手册不在本项目范围。"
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
  "prompt": "本次产物是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A full handbook for every course"
    },
    {
      "id": "option-2",
      "text": "A two-page guide for new colleagues"
    },
    {
      "id": "option-3",
      "text": "A new building with every room"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ben明确两页新同事指南，帮助找房间求助；完整手册被排除，新建楼也未提出。理解项目目标须同时看产物和范围，不能因提到房间就当建筑工程。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "用途是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Help new colleagues find rooms and people to ask"
    },
    {
      "id": "option-2",
      "text": "Replace all course teaching"
    },
    {
      "id": "option-3",
      "text": "List every detail about every course"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "对话直接说找主要房间及知向谁求助，体现入门指南作用。课程教学和全细节不在本次范围，把用途扩大会改变交付目标而非丰富描述。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Ben写项目介绍，含本周为新同事做两页指南、帮找主要房间和求助联系人，完整课程手册不在本次范围。用完整句不只列标题。",
  "successCriteria": [
    "产物两页对象明确",
    "用途具体",
    "本次范围清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "This week, our goal is to make a two-page guide for new colleagues. It will help them find the main rooms and know who to ask for help. A full course handbook isn't part of this project.",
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
  "prompt": "向没参与项目的人说三十秒目标，伙伴复述产物对象用途，再问是否要写全部课程。",
  "successCriteria": [
    "不只说做指南",
    "范围未扩大",
    "听众能复述"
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
  "prompt": "新情境：成人艺术活动项目做一页参观卡，给首次访客，帮找展厅和服务台；不是全馆历史书。写目标介绍，不沿用新同事两页指南。",
  "successCriteria": [
    "一页首次访客",
    "展厅服务台用途",
    "历史书不在本次"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our project is a one-page visit card for first-time guests at the adult art event. It will help them find the exhibition rooms and the service desk. We aren't writing a full history of the gallery in this project.",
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
  "markdown": "闭书回答：目标为什么不只说做指南？本次不做全手册是否代表永远不能做？核对要说对象用途产物，不代表永远。明天换参观卡说目标，伙伴应知道交付多大以及帮助谁做什么。范围清楚能让合作方对齐，不必为了显得项目重要就把所有以后想做的内容都加进当前承诺。"
}
```
