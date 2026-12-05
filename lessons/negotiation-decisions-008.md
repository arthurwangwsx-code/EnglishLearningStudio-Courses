# 礼貌提出还价 · Make a Polite Counter-offer with a Reason

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-008",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "礼貌提出还价",
  "titleEnglish": "Make a Polite Counter-offer with a Reason",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "提出清楚可回应的还价而非含糊说太贵",
    "以真实可调条件讨论替代报价"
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
  "markdown": "虚构成人读书活动书签报价，金额均为练习，不建议真实采购或保证优惠。"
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
      "name": "Buyer — Mira"
    },
    {
      "id": "s",
      "name": "Seller — Owen"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "Thank you for the quote of eight units per pack. For twenty packs, that is one hundred and sixty before any delivery. Our materials budget is lower than that.",
      "chinese": "每包八钱二十包一百六未运，预算更低。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "Which part of the arrangement could change? The pack quantity and printed design both affect our work.",
      "chinese": "哪些安排可变？包数印样均影响工作。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "Could you consider seven units per pack if we keep one simple design and collect the packs ourselves? We don't need separate designs for each table.",
      "chinese": "若统一简单设计自己取，可考虑每包七吗？不用每桌不同设计。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "I can check that option, but I can't agree to seven before reviewing the simpler design and collection arrangement.",
      "chinese": "可查但核简设计自取前不能同意七。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "Of course. Please compare that option and tell us what is possible. This is a counter-offer to discuss, not an agreed new price.",
      "chinese": "请比后告可行，这是待谈还价非已同意新价。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Understood. I'll review it and reply tomorrow with the scope and any revised quote.",
      "chinese": "会评估明天回范围与修订报价。"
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
  "explanation": "Could you consider…if…?还价带可调条件，one simple design/collect ourselves说真实愿让步，不编别人更低报价。counter-offer是提案非已经同意，what is possible允许对方评估。明确七每包比只说too expensive更可答，但没有保证卖方必接受，也不将礼貌请求包装成既成价格。",
  "examples": [
    {
      "english": "Could you consider seven per pack with one simple design?",
      "chinese": "统一简单设计可考虑每包七吗？"
    },
    {
      "english": "We can collect the packs ourselves.",
      "chinese": "可自己取。"
    },
    {
      "english": "This is an option to discuss, not an agreed price.",
      "chinese": "是待谈选项非已同意价。"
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
  "prompt": "买方提出哪些可调条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "One simple design and self-collection"
    },
    {
      "id": "option-2",
      "text": "More separate designs and guaranteed free delivery"
    },
    {
      "id": "option-3",
      "text": "A fictional competitor quote stated as fact"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Mira愿统一简设计且自取，以此询七每包，不是增加工作并强求免运。材料没有竞争报价，谈判理由应真实而非捏造其他供应商条件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "七每包目前是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A final agreed price already paid"
    },
    {
      "id": "option-2",
      "text": "A proposed counter-offer pending the seller's review"
    },
    {
      "id": "option-3",
      "text": "A universal discount every seller must provide"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "卖方仅承诺查简设计及取件安排，明天回，并未接受七价。还价被听到不等于成交，更无普遍强制优惠政策，本例只训练可回应提案。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写礼貌还价，引用八每包二十包一百六，提统一简设计自取能否七每包，请评后回范围报价，明确尚非新价已同意，不编竞品价。",
  "successCriteria": [
    "原价量准确",
    "新提案条件真实",
    "待评估非成交"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for quoting eight units per pack, one hundred and sixty for twenty packs before delivery. Could you consider seven per pack if we use one simple design and collect the packs ourselves? Please review that option and tell us the scope and any revised price you can offer. I understand this is a counter-offer for discussion, not an agreed new price.",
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
  "prompt": "一方给原报价，一方用具体条件还价，卖方可说要评估；练习在未接受时准确总结阶段。",
  "successCriteria": [
    "数字清楚",
    "条件可理解",
    "允许对方不接受"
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
  "prompt": "新情境：虚构活动卡每包六钱，十五包九十；若统一无个别姓名、自己取，问能否五钱每包。写还价，不假称卖方已答应或他家更便宜。",
  "successCriteria": [
    "六乘十五九十",
    "无个别姓名自取条件",
    "五价为请求待评"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks for the quote of six units per pack, ninety for fifteen packs. Could you consider five per pack if the cards use one shared design without individual names and we collect them? Please check whether that changes the work enough for a revised offer. We haven't agreed a new price, and I don't want to describe the request as accepted before your reply.",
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
  "markdown": "闭书回答：Could you consider是否等于已同意？为何说明统一设计自取而不只说贵？核对不等，给对方可评的真实条件。明天用十五包活动卡提出一个完整还价并听取对方回应。礼貌还价不是保证获折，也不靠虚构竞品价格施压，最终摘要应保留提案与接受的差别。"
}
```
