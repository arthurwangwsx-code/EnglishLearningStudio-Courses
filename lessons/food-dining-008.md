# 请求修改订单 · Changing an Order in Time

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-008",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "请求修改订单",
  "titleEnglish": "Changing an Order in Time",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "清楚说明订单哪部分需要修改",
    "先询问能否修改再确认最终版本"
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
  "markdown": "Faye下单后发现自己想换饮品。对方需先确认制作状态；顾客不能把请求当作已经生效。"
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
      "name": "Faye"
    },
    {
      "id": "b",
      "name": "Server"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Excuse me, I ordered a hot coffee a moment ago. Is it still possible to change it?",
      "chinese": "不好意思，我刚点了热咖啡，现在还可以改吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Let me check. We haven't started making the drink yet. What would you prefer?",
      "chinese": "我看看。饮品还没开始做，你想换什么？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Could I have an iced tea instead? Please keep the cheese sandwich the same.",
      "chinese": "可以改成冰茶吗？芝士三明治保持不变。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Of course. The iced tea costs one pound more. Is that okay?",
      "chinese": "可以。冰茶贵一英镑，可以吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, that's fine. Could you confirm that only the drink has changed?",
      "chinese": "可以。请确认只改了饮品好吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. Your order is now one iced tea and the original cheese sandwich. I'll update the bill before you pay.",
      "chinese": "是的，现在是一杯冰茶及原来的芝士三明治。付款前我会更新账单。"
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
  "explanation": "修改订单先说原项目，再问Is it still possible to change it?，因为制作进度可能影响能否改。instead说明替换而非加点，keep…the same明确不变部分。one pound more表示增加一英镑，不是总价一英镑。最终复述新订单和金额变化，才能区分请求、接受与更新完成。",
  "examples": [
    {
      "english": "Could I have an iced tea instead?",
      "chinese": "可以换成冰茶吗？"
    },
    {
      "english": "Please keep the sandwich the same.",
      "chinese": "三明治请保持不变。"
    },
    {
      "english": "It costs one pound more.",
      "chinese": "它贵一英镑。"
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
  "prompt": "最终订单是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Coffee, iced tea and two sandwiches"
    },
    {
      "id": "option-2",
      "text": "Iced tea and the original sandwich"
    },
    {
      "id": "option-3",
      "text": "Only a hot coffee"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "iced tea instead表示用冰茶替换咖啡，三明治保持原样，不是增加一杯或增加一份三明治。服务员最后明确复述了更新结果。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "one pound more是什么意思？",
  "choices": [
    {
      "id": "option-1",
      "text": "The total order costs one pound"
    },
    {
      "id": "option-2",
      "text": "The drink change adds one pound"
    },
    {
      "id": "option-3",
      "text": "The sandwich is free"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "more表示相对原价格增加一英镑，不是整份订单总价，也没有减免三明治。修改时要区分差价与总价，避免付款信息误解。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Faye写一个一次说明清楚的改单请求，引用原热咖啡、改冰茶、三明治不变，并询问能否修改和差价。注意请求阶段不假定服务员已经接受。",
  "successCriteria": [
    "原项目与替代项目",
    "不变部分",
    "询问可改与差价"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Excuse me, is it still possible to change the hot coffee I ordered to an iced tea? Please keep the cheese sandwich the same. Could you let me know whether the change is possible and how much extra it would cost before updating the order?",
  "minimumWords": 35,
  "maximumWords": 75
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练改单：说明原订单、替换一项、保留一项，并在对方报差价后明确是否接受。",
  "successCriteria": [
    "instead表达替换",
    "不变项清楚",
    "接受前核实费用"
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
  "prompt": "新情境：你预订印刷十张蓝色海报与二十张传单，想把海报改绿色、传单不变。请先问是否已经开印，若未开印再请确认可改和费用，不沿用餐饮词。",
  "successCriteria": [
    "十张海报蓝改绿",
    "二十传单不变",
    "先核实进度费用"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Have you started printing my order yet? If not, could I change the ten blue posters to green? Please keep the twenty leaflets the same. Before you update anything, could you confirm whether the change is possible and whether it would affect the price?",
  "minimumWords": 35,
  "maximumWords": 75
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：Faye加点了第二杯饮品吗？为什么服务员先看制作状态？核对是替换而非加点，以及未制作才确认可改。把“贵一英镑”与“总共一英镑”各写一句。第二天在非餐饮场景练习改单，明确原项、新项、不变项和是否可行四部分；收到对方接受前，不把请求描述为已经完成。"
}
```
