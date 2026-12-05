# 讨论折扣与条件 · Ask What a Discount Depends On

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-006",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "讨论折扣与条件",
  "titleEnglish": "Ask What a Discount Depends On",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "问清折扣数量门槛和适用范围",
    "按给定条件算折后价而不推广为通用优惠"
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
  "markdown": "虚构工作坊文件夹报价，金额与折扣仅用于练习，不代表真实商家政策。"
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
      "id": "b",
      "name": "Buyer — Tara"
    },
    {
      "id": "s",
      "name": "Seller — Hugo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "Your quote says ten units per pack. Is there a discount if we order several packs for the adult workshop?",
      "chinese": "每包十钱，工作坊多包可折吗？"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "For this offer, orders of ten packs or more receive five percent off the folder price. Delivery is charged separately.",
      "chinese": "本优惠十包以上文件夹价减百分之五，运费另算。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "So ten packs normally cost one hundred units. With the discount, the folder price would be ninety-five, before delivery?",
      "chinese": "十包原一百，折后九十五未含运费？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "That's correct. The five percent doesn't apply to delivery. Nine packs would not reach the offer's quantity threshold.",
      "chinese": "对，运费不折，九包不到门槛。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "Thank you. We only need nine at the moment, so I'll check whether a tenth pack is actually useful before changing the quantity.",
      "chinese": "现只需九，先核第十包真有用再改数。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Of course. A discount condition is information to compare, not a reason you must buy more than you need.",
      "chinese": "当然，折扣条件供比较，不是必须多买的理由。"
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
  "explanation": "ten packs or more包括十包，five percent off the folder price限定商品价而非运费。before delivery明确九十五不是最终含运总额，quantity threshold指优惠门槛。询折扣不等于一定要加量；按实际需要比较，本例政策不可推所有卖家，未报价的运费也不可自行当零。",
  "examples": [
    {
      "english": "Does the discount apply to ten packs or more?",
      "chinese": "折扣适用十包以上吗？"
    },
    {
      "english": "The folder price is ninety-five before delivery.",
      "chinese": "文件夹九十五未含运费。"
    },
    {
      "english": "The discount doesn't apply to delivery.",
      "chinese": "运费不享此折。"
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
  "prompt": "十包商品折后价是多少，不含运费？",
  "choices": [
    {
      "id": "option-1",
      "text": "Ninety-five units"
    },
    {
      "id": "option-2",
      "text": "Five units for everything including delivery"
    },
    {
      "id": "option-3",
      "text": "One hundred and five units"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "十乘十为一百，五个百分点减五，商品九十五。卖方明确运费另算且不折，不能把折扣五钱当全部价，也不应把减价误加成一百零五。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "目前九包需求该如何对待？",
  "choices": [
    {
      "id": "option-1",
      "text": "Automatically buy ten because any discount proves a better choice"
    },
    {
      "id": "option-2",
      "text": "Check whether the extra pack is useful before changing quantity"
    },
    {
      "id": "option-3",
      "text": "Claim nine already qualifies for ten-pack terms"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Tara说只需九，先问第十是否真有用，不能让优惠代替需求判断。九也未到门槛，比较时应使用实际适用条件而非任意套优惠。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写折扣理解，十包及以上商品价减百分之五、十包原百折九十五，运费另不折，九包不适用；说明先核实际需求再决定加量，不称已下单。",
  "successCriteria": [
    "门槛折后计算",
    "商品与运费范围",
    "需求决定非自动购买"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand the five-percent discount applies to the folder price for ten packs or more. Ten packs would cost ninety-five units instead of one hundred, before the separate delivery charge. Nine packs don't qualify. We currently need nine, so I'll check whether an extra pack is useful before changing the quantity. We haven't confirmed an order.",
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
  "prompt": "伙伴把九十五说含运费，你按商品折扣、数量门槛、运费另算三点纠正，再说明还没决定量。",
  "successCriteria": [
    "范围数字准确",
    "不夸优惠价值",
    "阶段清楚"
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
  "prompt": "新情境：虚构卡纸每包八钱，五包及以上商品减百分之十，运费另。五包原四十折三十六。写理解并说明四包不适用、先核需求，不沿用十包减百分之五。",
  "successCriteria": [
    "五包十百分比门槛",
    "四十减四三十六",
    "运费另与需求判断"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For this offer, five packs or more receive ten percent off the card-paper price. Five packs normally cost forty units, so the discounted goods price is thirty-six, before delivery. Four packs don't meet the condition. We'll check the quantity we need and the delivery charge before deciding; the discount doesn't automatically make a larger order the right choice.",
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
  "markdown": "闭书回答：五百分比折扣适用运费吗？九包为何不能套十包门槛？核对本例只商品价，数量未达。明天用八钱卡纸五包计算四十减四，再单列未谈运费。折扣语言应帮人看清条件而非鼓励多买，数字小也要核数量、比例和费用范围，不把询问写成交易已定。"
}
```
