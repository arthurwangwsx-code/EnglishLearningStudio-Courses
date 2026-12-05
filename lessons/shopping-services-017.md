# 解释消费选择标准 · Explaining Your Buying Criteria

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-017",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "解释消费选择标准",
  "titleEnglish": "Explaining Your Buying Criteria",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "明确必要条件与可让步偏好",
    "抵抗无关卖点并解释选择依据"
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
  "markdown": "Jae在虚构商店比较背包。对话聚焦个人标准，商品名称和价格均非真实推荐。"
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
      "name": "Assistant"
    },
    {
      "id": "b",
      "name": "Jae"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "This model has a fashionable finish and is popular with our customers. Would you like to try it?",
      "chinese": "这款外观时髦，很受顾客欢迎。想试试吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Perhaps, but my main criteria are whether my folder fits and whether the bag closes securely. I use public transport and don't want loose papers falling out.",
      "chinese": "也许，但主要标准是文件夹放得下、包能稳妥关上。我坐公交，不想文件散落。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The smaller model looks neater. The larger one has a zip and a separate document section, although it costs more.",
      "chinese": "小款外形更利落，大款有拉链和独立文件区，但更贵。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "A separate section would be useful, but it isn't essential. A closure and enough space are essential. Could I check those first with this sample folder?",
      "chinese": "独立区有用但非必要；能关上且空间够是必要。能先用样本文件夹测试吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Of course. You may find that the simpler zipped model on the lower shelf meets those needs without the extra section.",
      "chinese": "当然。下面架子的简款有拉链，可能满足需要而无额外分区。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "That is worth comparing. I can compromise on colour, but not on whether the folder fits. Please show me the complete prices so I can compare the relevant options rather than choose only by popularity.",
      "chinese": "值得比。我可让步颜色，但不能让步文件夹放不下。请给完整价格，我想按相关选项而非人气选择。"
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
  "explanation": "解释标准先区分essential必要、useful有用、optional可选，再用because说明用途。I can compromise on…表达可让步项，but not on…说明边界。meets those needs关注适用性，不等于最高级或最热门。sample test验证关键条件；popular with customers是其他人的偏好信息，不能替代你自己的文件尺寸与关合需求。",
  "examples": [
    {
      "english": "A secure closure is essential for me.",
      "chinese": "能稳妥关上对我是必要条件。"
    },
    {
      "english": "I can compromise on colour, but not on size.",
      "chinese": "颜色可让步，尺寸不行。"
    },
    {
      "english": "Let's compare options that meet the actual need.",
      "chinese": "先比较满足实际需要的选项。"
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
  "prompt": "哪项是Jae愿意让步的条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Whether the folder fits"
    },
    {
      "id": "option-2",
      "text": "Colour"
    },
    {
      "id": "option-3",
      "text": "Having a closure"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Jae明确颜色可让步，文件夹尺寸与关合是必要条件。独立文件区也非必需，但不能因此把所有功能都当成可有可无。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么不只按人气选择？",
  "choices": [
    {
      "id": "option-1",
      "text": "Popularity proves the folder fits"
    },
    {
      "id": "option-2",
      "text": "Personal transport and document needs require specific checks"
    },
    {
      "id": "option-3",
      "text": "Every popular bag is poor"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "公交携带文件需要尺寸与闭合检查，人气不能回答这些具体问题。对话没有否定热门产品本身，而是要求按个人实际标准比较。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Jae写购物标准，包含公交携带文件的原因、两项必要条件、独立分区非必要、颜色可让步及样本测试与完整价格请求，不追随无关卖点作决定。",
  "successCriteria": [
    "必要与有用区分",
    "颜色让步及用途原因",
    "测试和完整价格"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I need a bag for carrying documents on public transport, so my folder must fit and the bag must close securely. A separate document section would be useful, but it is not essential. I can compromise on colour. Could I test the relevant models with a sample folder and compare their complete prices? Popularity is helpful background, but it does not establish whether a bag meets these requirements.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用一分钟解释三层标准：不可少、可加分、可让步，再请求一次关键条件的实际核对。",
  "successCriteria": [
    "每层有具体项目",
    "原因连到用途",
    "不把人气当适用证明"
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
  "prompt": "新情境：你选社区课程，必须周二晚且有可读讲义，录播有用但非必需，教室装饰可让步。解释因班次与复习需求而定的标准，请先确认时间讲义再比较完整费用。",
  "successCriteria": [
    "周二和讲义必要",
    "录播有用装饰可让步",
    "先确认再比较费用"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Because of my shifts, a Tuesday-evening session is essential. I also need readable handouts for review. Recordings would be useful, but they are not a requirement, and I can compromise on the room's appearance. Before comparing the full fees, could you confirm the timetable and handout format? A popular course would still be unsuitable if it did not meet those practical needs.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：独立文件区和能关上是否同等必要？颜色能否让步？核对分区有用非必需、关合必要、颜色可让步。用essential、useful、can compromise各写一句。明天换课程选择，把标准与具体使用原因连起来，并设计一个核对步骤；不要让广告更醒目的卖点挤掉最初真正需要解决的问题，也不要因一个方案不适合你而断言它对所有人都差。"
}
```
