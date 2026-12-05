# 询问客户基本需求 · Ask What the Customer Needs

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-002",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "询问客户基本需求",
  "titleEnglish": "Ask What the Customer Needs",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "从开放询问逐步缩小用途与偏好",
    "推荐前先听取顾客的基本需求"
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
  "markdown": "虚构书店服务，读物与库存均为练习，没有真实商品购买建议。"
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
      "name": "Staff — Mia"
    },
    {
      "id": "c",
      "name": "Customer — Ben"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "s",
      "english": "Hello. What kind of book are you looking for today?",
      "chinese": "你好，今天想找哪类书？"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "I want something for my train journeys. I don't want a long novel.",
      "chinese": "火车上读的，不想长篇。"
    },
    {
      "id": "turn-03",
      "roleId": "s",
      "english": "Would you prefer short stories or a book about a real place?",
      "chinese": "更喜欢短篇故事还是介绍真实地方的书？"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "Short stories, please. I like funny stories, but not stories for children.",
      "chinese": "短篇，喜欢幽默，但不要儿童故事。"
    },
    {
      "id": "turn-05",
      "roleId": "s",
      "english": "So, short funny stories for adults, easy to read on the train. Is that right?",
      "chinese": "所以成人幽默短篇，火车上好读，对吗？"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "Yes, that's what I need. Could you show me that section?",
      "chinese": "对，能带看那区吗？"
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
  "explanation": "What kind of…?开放问类别，Would you prefer A or B?提供相关选择，So…Is that right?总结理解。something for train journeys说明用途，不等于儿童书或任何短文本都合适。先听顾客短、幽默、成人三偏好，再指区域，比直接推自己喜欢的长篇更符合服务任务。",
  "examples": [
    {
      "english": "What kind of book are you looking for?",
      "chinese": "想找哪类书？"
    },
    {
      "english": "Would you prefer short stories or travel writing?",
      "chinese": "偏短篇还是旅行写作？"
    },
    {
      "english": "So, funny short stories for adults. Is that right?",
      "chinese": "所以成人幽默短篇，对吗？"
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
  "prompt": "顾客需要哪类？",
  "choices": [
    {
      "id": "option-1",
      "text": "A long children's novel"
    },
    {
      "id": "option-2",
      "text": "Short funny stories for adults"
    },
    {
      "id": "option-3",
      "text": "Any train timetable"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ben说不长篇、要幽默短故事且非儿童，Mia总结成人读物获确认。train journeys是阅读用途，不等于要火车时刻表，需求要综合而非抓单词。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "总结需求的作用是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To let the customer confirm or correct the understanding"
    },
    {
      "id": "option-2",
      "text": "To make the customer buy immediately"
    },
    {
      "id": "option-3",
      "text": "To replace listening with a fixed sales script"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Is that right给顾客核实理解机会，能纠正员工误会后再推荐。它不是强迫购买，也不替代前面听取具体偏好，固定脚本不能凭空得知需求。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Mia写服务回应，先问书籍用途和类型，列短篇或地方书的选择，最后根据顾客回答总结成人幽默短篇适合通勤并请确认，不声称已选好某本必买书。",
  "successCriteria": [
    "询问先于推荐",
    "三偏好保留",
    "总结请确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "What kind of book are you looking for, and when will you read it? Would you prefer short stories or a book about a place? So you need funny short stories for adults to read on train journeys. Is that right?",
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
  "prompt": "顾客只说想买本书，员工用两问了解用途偏好，再复述让顾客纠正。",
  "successCriteria": [
    "不抢答推荐",
    "选择相关",
    "理解可纠正"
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
  "prompt": "新情境：顾客想工作休息时用的笔记本，要小、空白页、不带日期。写询问与总结回应，不沿用书籍幽默故事需求，也不虚构有货。",
  "successCriteria": [
    "用途与小尺寸",
    "空白无日期",
    "总结未虚报库存"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "What will you use the notebook for? Would you prefer lined or blank pages? So you need a small notebook with blank pages and no dates for your work breaks. Is that right? I can check that type for you.",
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
  "markdown": "闭书回答：顾客在哪读书和想哪类书是同一个问题吗？短是否自动等于儿童？核对用途与类型不同，不自动。明天换笔记本情境，用两项相关追问缩小需求，再让对方确认。服务总结要保留具体限制，不能为了快速推荐把成人幽默或无日期这样的关键偏好丢掉。"
}
```
