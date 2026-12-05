# 询问基本报价 · Ask for a Basic Price Quote

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-001",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "询问基本报价",
  "titleEnglish": "Ask for a Basic Price Quote",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问物品单价及价格单位",
    "在数量已知时核对基础总价"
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
  "markdown": "虚构成人活动材料询价，单位钱仅作算数与语言练习，不是实际商家价格。"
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
      "name": "Buyer — Jo"
    },
    {
      "id": "s",
      "name": "Seller — Nia"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "Hello, how much is one pack of plain activity cards?",
      "chinese": "一包空白活动卡多少钱？"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "One pack is five units. There are ten cards in a pack.",
      "chinese": "一包五单位钱，一包十张。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "Is that five for one card or five for a pack?",
      "chinese": "五是一张还是一包？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Five for the whole pack of ten cards.",
      "chinese": "整包十张五。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "Thank you. So two packs cost ten units, with twenty cards in total?",
      "chinese": "所以两包十钱，共二十张？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Yes. That's the card price only; we haven't discussed delivery.",
      "chinese": "是，仅卡价，配送还未谈。"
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
  "explanation": "How much is one pack…?询价带单位，five for a pack不等于five per card。there are ten in a pack给包装数量，两包二十张基础价十。price only限定已谈范围，未讨论配送不能自动说含运费或免运费。即使数字简单也要核币值单位与货物单位，防把一包价格当每张价。",
  "examples": [
    {
      "english": "How much is one pack of cards?",
      "chinese": "一包卡多少钱？"
    },
    {
      "english": "Five units per pack, with ten cards in each pack.",
      "chinese": "一包五钱，每包十卡。"
    },
    {
      "english": "Two packs cost ten units, before any delivery discussion.",
      "chinese": "两包十钱，配送另未谈。"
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
  "prompt": "五单位钱对应什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "One pack of ten cards"
    },
    {
      "id": "option-2",
      "text": "One individual card"
    },
    {
      "id": "option-3",
      "text": "Twenty packs"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "卖方两次明确整包十张五钱，非单张。两包十钱对应二十张，单位货物与金额必须同时核，不能只听到ten就混成二十包。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "配送费用是否已包括并确认？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, all delivery is always free"
    },
    {
      "id": "option-2",
      "text": "No, delivery has not been discussed"
    },
    {
      "id": "option-3",
      "text": "Yes, the total includes twenty delivery trips"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "最后一句明确仅卡价，配送未谈，因此既不能默认包邮，也不能任意加二十趟费。询价范围之外的项目要另问，不能靠数字凑完整交易。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写询价确认，说明一包十张五钱、两包二十张十钱，请另确认配送费用是否有；不把未谈运费写成已含或免费，不实际发订单。",
  "successCriteria": [
    "包张金额对应",
    "两包合计算对",
    "配送单独询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you. I understand one pack has ten cards and costs five units. Two packs would be twenty cards for ten units. Could you also tell me whether there is a delivery charge? We haven't agreed delivery yet.",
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
  "prompt": "买卖双方口头询价，故意追问五是一张还是一包，最后复述基础总数价和未谈项。",
  "successCriteria": [
    "单位明确",
    "算数简单准确",
    "询价不同于下单"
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
  "prompt": "新情境：虚构书签每包八张六钱，想三包。写确认三包二十四张十八钱并问配送，不能沿用卡片十张五钱。",
  "successCriteria": [
    "八六包装准",
    "三包二十四十八",
    "未谈配送另问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "So each pack has eight bookmarks and costs six units. Three packs would give us twenty-four bookmarks for eighteen units. Is that correct? Please tell me any delivery charge separately before we decide whether to order.",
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
  "markdown": "闭书回答：per pack与per card是否一样？基础价十钱是否自动含配送？核对不一样，不自动。明天用八书签六钱三包口头算数并报单位，再问未谈项目。练习目的是听清价格对象，不是推荐真实购买；询价确认也不能被写成顾客已经同意订单或所有费用。"
}
```
