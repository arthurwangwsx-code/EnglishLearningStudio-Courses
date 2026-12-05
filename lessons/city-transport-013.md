# 说明遗失物品 · Reporting a Lost Bag Clearly

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-013",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "说明遗失物品",
  "titleEnglish": "Reporting a Lost Bag Clearly",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "提供可用于查找的物品与行程特征",
    "区分最后看见、发现遗失和已找回"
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
  "markdown": "虚构旅客Tia向失物服务报告背包。练习使用合成时间与描述，不公开真实地址或包内敏感资料。"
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
      "name": "Tia"
    },
    {
      "id": "b",
      "name": "Lost-property Staff"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I'd like to report a missing bag. I last saw it on the bus from Cedar Square to West Station this morning.",
      "chinese": "想报告丢包，今早在Cedar广场到West站的车上最后见过。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Can you describe it and tell me roughly when you travelled? Please don't list sensitive contents in a public message.",
      "chinese": "能描述包及大概乘车时间吗？别在公开消息列敏感物品。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "It's a small dark-green backpack with a yellow ribbon on one handle. I boarded around eight twenty and got off around eight fifty.",
      "chinese": "小深绿背包，一侧提手系黄丝带，约八点二十上、八点五十下。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "When did you notice it was missing? That may be different from the last time you saw it.",
      "chinese": "何时发现不见？这可能与最后见到时间不同。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "At about nine, when I reached the café. I think I left it on the bus, but I can't confirm that. Is there a reference for this report?",
      "chinese": "约九点到咖啡店才发现。猜落车上但不确定。有报失编号吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll create a report and give you a reference. We'll tell you the next contact step, but that doesn't mean the bag has been found yet.",
      "chinese": "我建记录给编号，再告知跟进方式，但这不代表包已找到。"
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
  "explanation": "last saw指最后确认看见，noticed it was missing指发现遗失，两者时间可能不同。I think I left it…保留地点推测，can't confirm承认未知。描述先说类型、颜色、独特标记，再给大概行程；report reference用于跟进，不是找到物品的证明。roughly或around标明估计，不能转述成精确追踪记录。",
  "examples": [
    {
      "english": "I last saw it on the bus.",
      "chinese": "我最后在车上见过。"
    },
    {
      "english": "I noticed it was missing at about nine.",
      "chinese": "约九点才发现不见。"
    },
    {
      "english": "Could I have a reference for the report?",
      "chinese": "可以给报失编号吗？"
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
  "prompt": "九点在材料中是什么时间？",
  "choices": [
    {
      "id": "option-1",
      "text": "The exact moment someone took the bag"
    },
    {
      "id": "option-2",
      "text": "When Tia noticed it was missing"
    },
    {
      "id": "option-3",
      "text": "A confirmed recovery time"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Tia约九点到咖啡店才发现遗失，并不知道何时离开包或是否被人拿走。发现时间不能自动当成丢失发生或找回时间。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项有助于识别物品？",
  "choices": [
    {
      "id": "option-1",
      "text": "Small dark-green backpack with a yellow ribbon"
    },
    {
      "id": "option-2",
      "text": "A public list of passwords inside"
    },
    {
      "id": "option-3",
      "text": "An invented seat number"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "类型、颜色和黄色丝带是材料提供的识别特征。密码不应公开，座位号没有给出；为了显得详细而编造记录会妨碍准确查找。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Tia写报失摘要，含背包特征、起终点、大概上下车时间、九点发现和落车上仅推测，请求编号及跟进方式，不说已找到或公开敏感内容。",
  "successCriteria": [
    "描述可识别",
    "两类时间与推测分开",
    "编号和下一步"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm reporting a small dark-green backpack with a yellow ribbon on one handle. I travelled from Cedar Square to West Station, boarding around eight twenty and leaving around eight fifty. I noticed the bag was missing at about nine. I may have left it on the bus, but cannot confirm that. Please provide a report reference and the next contact step.",
  "minimumWords": 50,
  "maximumWords": 105
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用虚构物品作一分钟报失说明，明确最后看见与发现不见两种信息，并提出跟进问题。",
  "successCriteria": [
    "至少两个识别特征",
    "不猜窃取者或精确地点",
    "跟进不等于已找回"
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
  "prompt": "新情境：你在社区活动最后看见蓝色文件夹带白标签，约两点离开会场，三点到家发现不见，可能在阅读桌但未确认。写给活动失物联系人的合成报告与编号请求。",
  "successCriteria": [
    "蓝文件夹白标签",
    "离开发现时间分开",
    "阅读桌只是可能"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I am looking for a blue folder with a white label that I last saw during the community event. I left the hall at around two and noticed it was missing at about three. It may have been left on the reading table, but I haven't confirmed that. Could you record the report, provide a reference and explain how I should follow up?",
  "minimumWords": 50,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：最后见包和发现遗失必然同一时间吗？有报失编号是否表示已找到？核对两者都不是。把事实、估计、推测分列，再写两项识别特征。明天用文件夹场景报告，避免编造座位号或公开私人内容；跟进时用记录编号查状态，保留“待查”而不把创建记录当作找回完成。"
}
```
