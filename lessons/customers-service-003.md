# 确认产品名称与数量 · Confirm the Item and Quantity

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-003",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "确认产品名称与数量",
  "titleEnglish": "Confirm the Item and Quantity",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "核对商品名称颜色规格及数量",
    "听到数字修正时更新理解而非沿用旧数"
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
  "markdown": "虚构文具服务台领取材料，不涉及真实订单或付款。"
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
      "name": "Staff — Leo"
    },
    {
      "id": "c",
      "name": "Customer — Hana"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "I'd like twelve green folders for our adult workshop, please.",
      "chinese": "成人工作坊想要十二个绿文件夹。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "Twelve green folders. Do you mean the small folders or the large ones?",
      "chinese": "十二绿夹，小号还是大号？"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "The large ones. Sorry, I need thirteen, not twelve. One more person is coming.",
      "chinese": "大号。抱歉要十三非十二，多来一人。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Thank you for the correction. So that's thirteen large green folders.",
      "chinese": "谢谢纠正，所以十三个大号绿夹。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Yes. Not the blue folders; the green ones match our other materials.",
      "chinese": "对，不要蓝的，绿色配其他材料。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Understood. I'll check thirteen large green folders for you before we continue.",
      "chinese": "明白，继续前为你核十三大绿夹。"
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
  "explanation": "I'd like加具体物品作请求，Do you mean…?核规格，thirteen, not twelve纠数字。so that's…把最终数量与大小颜色名称集中复述。the large ones用ones替复数folders，不能因此丢掉数量；核需求也不是已查库存，I'll check与we have都需按真实状态用。",
  "examples": [
    {
      "english": "Do you mean the small folders or the large ones?",
      "chinese": "指小号还是大号？"
    },
    {
      "english": "Thirteen, not twelve.",
      "chinese": "十三，不是十二。"
    },
    {
      "english": "So that's thirteen large green folders.",
      "chinese": "所以十三个大号绿夹。"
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
  "prompt": "最终需求是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Twelve small blue folders"
    },
    {
      "id": "option-2",
      "text": "Thirteen large green folders"
    },
    {
      "id": "option-3",
      "text": "Thirteen large blue folders"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Hana纠正数量为十三，选大号并重申绿色非蓝。最终需求应合并所有最新信息，不能只记第一次数量或看到颜色词就误选被排除的蓝。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "员工是否已证实库存充足？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, because repeating a request creates stock"
    },
    {
      "id": "option-2",
      "text": "Yes, because one more person is coming"
    },
    {
      "id": "option-3",
      "text": "No, the employee says they will check"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Leo只说将核十三个，复述需求不等于库存查询结果。额外参会者解释数量变化，也不能证明商品有货，后续服务应分清理解与实际供应。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Leo的最终确认话语，体现由十二改十三、大号绿色非蓝、名称文件夹，感谢纠正并说明下一步查库存，不虚构已经有货。",
  "successCriteria": [
    "新数量十三",
    "大小颜色名称齐",
    "确认与查货分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks for the correction. You need thirteen folders, not twelve, and you want the large green ones rather than blue. Is that right? I'll check that item and quantity for you before we continue.",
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
  "prompt": "伙伴先说十二再改十三并选大绿夹，你复述最终需求，让其核对，不重复询问已经明确的每个细节多次。",
  "successCriteria": [
    "采纳修正",
    "数字读清",
    "不过度确认"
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
  "prompt": "新情境：顾客先要十本小蓝笔记本，改为十一，本子仍小蓝且要横线页。写最终确认与查库存下一步，不沿用文件夹大小绿色。",
  "successCriteria": [
    "十一替十",
    "小蓝横线笔记本",
    "未报假库存"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for clarifying. You need eleven small blue notebooks, not ten, and the pages should be lined. Is that correct? I'll check whether we have that exact type and quantity before confirming the items for you.",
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
  "markdown": "闭书回答：最终数量为何不是十二？复述十三是否证明有十三库存？核对多一人后改十三，不证明。明天换十一笔记本练听修正，按最终名称、规格、颜色、数目一次总结。服务速度不是沿用最早数字，核准之后也不必每句再问一次，下一步应去做真实查询。"
}
```
