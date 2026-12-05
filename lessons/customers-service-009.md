# 礼貌说明暂时无法满足 · Explain a Limit and Offer a Relevant Option

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-009",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "礼貌说明暂时无法满足",
  "titleEnglish": "Explain a Limit and Offer a Relevant Option",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "礼貌说明当前无法满足的具体部分",
    "给基于已知信息的相关替代而不强迫接受"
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
  "markdown": "虚构活动用品服务台，库存仅在故事中设定，不是实际商品供应。"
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
      "name": "Staff — Ivo"
    },
    {
      "id": "c",
      "name": "Customer — Lara"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Do you have ten large red document bags for our evening workshop? We need to collect them today.",
      "chinese": "晚间工作坊要十个大红资料袋，今天取，有吗？"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I've checked today's stock. I'm sorry, we only have four large red bags, so I can't provide ten in that colour today.",
      "chinese": "查今日库存，抱歉大红仅四，今天不能供十同色。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "We need all ten to look the same. Could another colour work?",
      "chinese": "十个需统一，其他色呢？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "We have ten large blue bags available for collection today. Would those meet your need, or is red essential for the activity?",
      "chinese": "十大蓝今日可取，是否满足还是必须红？"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Blue is fine as long as all ten are the same large size. Please use blue instead.",
      "chinese": "蓝可，十个都同大号即可，改蓝。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Of course. I'll prepare ten large blue bags. I won't promise more red stock today because we have no confirmed arrival time.",
      "chinese": "好，备十大蓝，红补货到时未定不乱保证今天有。"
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
  "explanation": "only have four界定库存限制，can't provide ten in that colour today限定无法满足的部分，不是所有服务都拒。Would those meet your need?邀请顾客判断替代，as long as保留大小一致条件。no confirmed arrival time解释为何不保证补货，不能为促成交易说马上有；也不把可选蓝色当顾客已经同意直到其回应。",
  "examples": [
    {
      "english": "We only have four large red bags today.",
      "chinese": "今天大红仅四。"
    },
    {
      "english": "Would ten blue ones meet your need?",
      "chinese": "十个蓝能满足吗？"
    },
    {
      "english": "I can't promise a restock today without a confirmed arrival time.",
      "chinese": "没确认到时就不能保证今天补货。"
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
  "prompt": "顾客为何接受蓝色？",
  "choices": [
    {
      "id": "option-1",
      "text": "She no longer needs matching bags"
    },
    {
      "id": "option-2",
      "text": "All ten can match in the same large size"
    },
    {
      "id": "option-3",
      "text": "The employee promised red would arrive in an hour"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "顾客要十个统一大号，蓝色同规格可接受，非必须红。员工没保证红到货，且明确不知时间，不能把替代成功归于不存在的补货承诺。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪种说明最准确？",
  "choices": [
    {
      "id": "option-1",
      "text": "No one can ever get document bags here"
    },
    {
      "id": "option-2",
      "text": "Red is impossible forever"
    },
    {
      "id": "option-3",
      "text": "Ten large red bags cannot be supplied today from the checked stock"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "限制有数量、颜色和今天范围，已查仅四。它不代表所有袋都无货，也不证明永久没有红色，服务回应须避免把局部限制夸成全面拒绝。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写员工回应，说明已查今日四大红无法供十，十大蓝同大号今日可，问是否可接受而非强推；补货时未定不保证红今天到。",
  "successCriteria": [
    "限制具体有范围",
    "替代对应统一大号",
    "由顾客判断不假保证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've checked today's stock. We have only four large red bags, so I can't supply ten red ones today. We do have ten matching large blue bags for collection. Would blue meet your need, or is red essential? We don't have a confirmed restock time, so I shouldn't promise more red bags will arrive today.",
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
  "prompt": "顾客先要红，你解释具体缺口、问颜色必要性，再根据回答给相关替代。",
  "successCriteria": [
    "不泛称没办法",
    "替代有核实",
    "不逼接受"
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
  "prompt": "新情境：顾客要十二本小横线本，已查仅五；十二本同小空白今日可但顾客可能需横线，补货未知。写说明并让其判断空白是否可，不能替顾客宣布已选。",
  "successCriteria": [
    "十二五限制准确",
    "小空白替代相关",
    "留选择无补货保证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've checked the stock: there are only five small lined notebooks, so I can't provide twelve today. We have twelve matching small notebooks with blank pages available now. Would blank pages work for your activity, or are lines essential? The restock time isn't confirmed, so I can't promise more lined copies today. Please choose whether the alternative meets your need.",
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
  "markdown": "闭书回答：今天红色不足是否等于什么都无法提供？可选替代是否应由员工替顾客决定？核对不等，不应。明天换小笔记本说明数量页型限制，先问横线是否必需。替代要对应真正需求并有供应依据，不为显得热情而承诺未核补货，或将顾客的犹豫写成已经接受。"
}
```
