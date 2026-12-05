# 朋友聚餐安排任务 · Planning Dinner With Friends

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-010",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "朋友聚餐安排任务",
  "titleEnglish": "Planning Dinner With Friends",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "结合菜单和总预算安排聚餐",
    "核对数量与未确认信息"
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
  "markdown": "三位朋友在虚构食堂用餐，总预算30英镑，点单时每人需要一份主食和一杯饮品。菜单价格是本课唯一费用数据。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Three dinners within the plan\n\nMilo, Sara and Wen are choosing dinner. Milo wants chicken, Sara wants a vegetable dish, and Wen is happy with either. Each person wants one main and one drink. Chicken rice costs £8, vegetable rice costs £7, water costs £1 and tea costs £2. The three friends have £30 altogether. They choose chicken rice for Milo and Wen, vegetable rice for Sara, and water for everyone. Before ordering, Sara will ask about the vegetable dish's ingredients rather than assume that its name answers every question. They have not ordered desserts.\n\nMilo想吃鸡肉，Sara想吃蔬菜，Wen两种都行。每人一份主食一杯饮品。鸡肉饭8、蔬菜饭7、水1、茶2，三人共30预算。计划Milo和Wen鸡肉饭、Sara蔬菜饭，三人都喝水。下单前Sara会确认蔬菜菜品成分，不靠名称推断全部情况。他们没有点甜点。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/food-dining-010.png",
  "alt": "三人菜单计划：鸡肉饭每份8点两份，蔬菜饭7点一份且待查成分，水1点三杯，茶2暂不点。总预算30。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "each person强调每人，altogether说明总共。two portions of…表示两份，three waters在餐厅口语可指三份水，但完整表达three glasses of water更清晰。before ordering说明先完成核实。预算核对要按单价乘数量，不把“每份”看成整桌价格；planned quantity只是计划，不表示已经下单。",
  "examples": [
    {
      "english": "We'd like two portions of chicken rice.",
      "chinese": "我们想要两份鸡肉饭。"
    },
    {
      "english": "Each person wants one drink.",
      "chinese": "每人要一杯饮品。"
    },
    {
      "english": "Let's check the ingredients before ordering.",
      "chinese": "下单前先确认成分。"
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
  "prompt": "计划中的费用合计是多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£26"
    },
    {
      "id": "option-2",
      "text": "£30"
    },
    {
      "id": "option-3",
      "text": "£18"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "两份鸡肉饭16，加一份蔬菜饭7，再加三杯水3，共26。30是预算上限，18则漏算或错算数量；必须逐项按数量计算。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项在正式下单前仍需做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Add desserts for everyone"
    },
    {
      "id": "option-2",
      "text": "Ask about the vegetable dish's ingredients"
    },
    {
      "id": "option-3",
      "text": "Assume tea was already ordered"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Sara明确要先询问蔬菜菜品成分；计划尚不能替代确认。甜点未点，茶数量为零，不能因为预算还有余额就自动加入订单。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给三位朋友写计划摘要，列出两份鸡肉饭、一份蔬菜饭、三杯水及总额，并说明下单前核实成分。保留未点甜点状态，不为了用完预算添加项目。",
  "successCriteria": [
    "份数与人对应",
    "总额26预算30",
    "先问成分不添甜点"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our plan is two portions of chicken rice, one vegetable rice and three glasses of water. That comes to £26, within our £30 budget. Sara will check the vegetable dish's ingredients before we order. We haven't chosen any desserts, so please don't add them yet.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表向服务员描述计划，再暂停询问一个未确认点，确认后复述数量。",
  "successCriteria": [
    "三个主食三个饮品",
    "不误点茶",
    "先核实再下单"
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
  "prompt": "新情境：四位朋友野餐，卷饼每份5、果汁每杯2，人人一份卷饼一杯果汁，预算30。其中一人想先问酱料。写份数、总额与下单前动作，不沿用三人餐厅配置。",
  "successCriteria": [
    "四卷饼四果汁",
    "总额28",
    "先问酱料"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We need four wraps and four juices, one of each for every person. The total is £28, so the plan fits our £30 budget. Before we place the order, one friend would like to ask what is in the sauce. Let's confirm that first rather than guess from the wrap's name.",
  "minimumWords": 35,
  "maximumWords": 85
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "遮住图表回答：三人点几份主食几杯饮品？26与30各代表什么？核对三份三杯、计划总额与预算上限。解释为什么还有预算不代表可以自动加甜点。第二天换四人野餐数据，逐项核对人数、份数、单价和总额，再加一个必须先询问的问题；把计划、确认成分和正式下单区分开。"
}
```
