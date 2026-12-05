# 咖啡店点单任务 · Ordering for a Café Break

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-005",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "咖啡店点单任务",
  "titleEnglish": "Ordering for a Café Break",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合菜单价格完成两人点单",
    "核对预算、选择与堂食安排"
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
  "markdown": "你和朋友在虚构咖啡店休息，共有12英镑预算。图表提供全部本题价格；饮食偏好按文字条件选择，不推断额外配料或套餐。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Two people, one clear order\n\nYou and Dani have £12 for a café break. Dani wants a cold drink and does not want coffee today. You would like a hot drink. You also want one cheese toast to share. On this menu, lemon water costs £2, hot tea costs £2, iced coffee costs £3, and cheese toast costs £5. You plan to eat here, not take the food away.\n\n你和Dani共有12英镑预算。Dani想喝冷饮，今天不喝咖啡；你想喝热饮，还要一份芝士吐司分享。菜单上柠檬水2、热茶2、冰咖啡3、芝士吐司5。你们计划堂食而非打包。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/food-dining-005.png",
  "alt": "练习菜单：冷柠檬水2英镑，热茶2英镑，冷冰咖啡3英镑，热芝士吐司5英镑。两人预算12，Dani不喝咖啡。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "点多人订单时用one…和one…明确数量，to share表示分享一份，并不是每人一份。Would like表达这次选择，for here或to eat here表示堂食。根据菜单核对温度与偏好，再把价格相加；under the budget表示低于预算，不代表必须把预算全部用完。点单前可用So, that's…复述。",
  "examples": [
    {
      "english": "One cheese toast to share, please.",
      "chinese": "一份芝士吐司分享。"
    },
    {
      "english": "We'd like to eat here.",
      "chinese": "我们想堂食。"
    },
    {
      "english": "That is nine pounds in total.",
      "chinese": "合计九英镑。"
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
  "prompt": "哪组订单符合两人条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Lemon water, hot tea and one cheese toast"
    },
    {
      "id": "option-2",
      "text": "Two iced coffees and two toasts"
    },
    {
      "id": "option-3",
      "text": "Only hot tea for both"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "柠檬水满足Dani冷饮且不喝咖啡，热茶满足你的热饮要求，一份吐司可分享。两杯冰咖啡违反偏好，只有热茶也不满足Dani的冷饮条件。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "符合条件的订单合计多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£12"
    },
    {
      "id": "option-2",
      "text": "£9"
    },
    {
      "id": "option-3",
      "text": "£14"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "柠檬水2、热茶2、吐司5，总计9，低于12预算。预算是上限，不是账单数字；不能直接把12当作合计，也不能误算两份吐司。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "根据图表替两人写完整点单，明确各一杯柠檬水与热茶、一份吐司分享、堂食，并写一句合计核对，不需要为了用完预算而多点。",
  "successCriteria": [
    "两种正确饮品",
    "一份吐司分享和堂食",
    "合计9"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could we have one lemon water, one hot tea and one cheese toast to share, please? We'd like to eat here. That is nine pounds in total, is that right?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "先看图确认饮品温度，再不看图向服务员点单，最后核对一份分享而非两份。",
  "successCriteria": [
    "偏好与饮品相符",
    "数量清楚",
    "合计和堂食核对"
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
  "prompt": "新情境：野餐摊苹果汁3、热可可4、面包卷2。你要冷苹果汁，朋友要热可可，两人分享两个面包卷，预算12，全部打包。写订单并核算合计。",
  "successCriteria": [
    "苹果汁和热可可",
    "两个卷打包",
    "合计11低于12"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could we have one apple juice, one hot chocolate and two bread rolls to share, please? Everything is to take away. I think the total is eleven pounds, so that is within our twelve-pound budget.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上菜单回答：为什么不选冰咖啡给Dani？一份吐司分享是否意味着点两份？核对Dani今天不喝咖啡，分享仍是一份。口头算出2加2加5，再说完整点单。隔天换野餐摊数据，核对数量、冷热、用餐方式和总额四个条件；不要只记食物名称，也不要把预算上限当成必须支付的金额。"
}
```
