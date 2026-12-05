# 确认订单信息 · Check an Order Summary Before Confirmation

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-008",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "确认订单信息",
  "titleEnglish": "Check an Order Summary Before Confirmation",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "合并商品数量领取方式与时间核对订单",
    "在顾客修正后给准确的最终摘要"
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
  "markdown": "虚构文具服务订单，全部名称与预约为合成例子，不连接真实交易。"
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
      "name": "Staff — Ada"
    },
    {
      "id": "c",
      "name": "Customer — Owen"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "s",
      "english": "Before I confirm, may I read the order back? You requested eight A4 notebooks with lined pages and delivery to the learning centre on Friday.",
      "chinese": "确认前读回：八本A4横线本，周五送学习中心。"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "The notebooks are right, but I'd like to collect them on Thursday afternoon instead of delivery. We need them early on Friday.",
      "chinese": "本对，但改周四下午自取不配送，周五早要用。"
    },
    {
      "id": "turn-03",
      "roleId": "s",
      "english": "Thank you. So the item and quantity stay the same, and the change is collection on Thursday afternoon. Let me check whether that slot is available.",
      "chinese": "所以物品数量不变，改周四午后自取，先查时段。"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "Yes. Please don't leave the Friday delivery option on the order as well.",
      "chinese": "对，别同时保留周五送货。"
    },
    {
      "id": "turn-05",
      "roleId": "s",
      "english": "The Thursday collection slot is available. The summary is eight A4 lined notebooks, Thursday afternoon collection, with no delivery. Is that correct?",
      "chinese": "周四自取可，摘要八本A4横线、周四午后取、不配送，对吗？"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "Yes, that's correct. Thank you for checking the change before confirming.",
      "chinese": "对，谢谢确认前核改动。"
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
  "explanation": "read the order back作最终摘要，item and quantity stay the same保留没变部分，instead of delivery明确替换非新增并行。let me check是否可用与查后is available不同，no delivery排旧方式。订单核对要反映最新修正，不能只在对话口头答应却摘要仍写旧送货，也无需再次问每个从未改变的细节多轮。",
  "examples": [
    {
      "english": "The item and quantity stay the same.",
      "chinese": "物品数量不变。"
    },
    {
      "english": "Collection on Thursday instead of Friday delivery.",
      "chinese": "周四自取替周五配送。"
    },
    {
      "english": "Eight A4 lined notebooks, collection only. Is that correct?",
      "chinese": "八本A4横线本，仅自取，对吗？"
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
  "prompt": "最终方式是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Thursday afternoon collection, no delivery"
    },
    {
      "id": "option-2",
      "text": "Both Thursday collection and Friday delivery"
    },
    {
      "id": "option-3",
      "text": "Friday delivery of twelve blank notebooks"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "顾客改为周四午后自取，员工查时段可后明确不配送，八本A4横线本不变。替换不是两种都留，也没有改数量页型的请求。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "员工何时说时段可用？",
  "choices": [
    {
      "id": "option-1",
      "text": "Before hearing any request"
    },
    {
      "id": "option-2",
      "text": "After checking the Thursday collection slot"
    },
    {
      "id": "option-3",
      "text": "Because the customer needs it early Friday, without checking"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "先说let me check，再报可用，形成请求与实际核查结果的顺序。顾客急需是用途不能自动产生库存或时段，确认应建立在已核事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写订单最终摘要，保留八A4横线本、周四午后自取替周五配送且旧送货取消，说明已查时段可并请顾客确认；不改原数量规格。",
  "successCriteria": [
    "八A4横线准确",
    "替换非双留",
    "查后可用与读回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've checked that Thursday afternoon collection is available. Your order remains eight A4 notebooks with lined pages. We'll use that collection slot instead of Friday delivery, so there is no delivery option on the updated summary. Is that correct? I'll confirm using this revised arrangement after your check.",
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
  "prompt": "伙伴提出只改领取方式，你先标不变部分再读回修改，防止两种方式同时保留。",
  "successCriteria": [
    "修正被采纳",
    "不扩大改动",
    "最终一次清楚核对"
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
  "prompt": "新情境：六个大蓝资料夹不变，顾客原周二自取改周三配送，已核配送可。写最终摘要说明周二取取消、周三送，不复用笔记本规格或周四时段。",
  "successCriteria": [
    "六大蓝资料夹",
    "周三送替周二取",
    "已核后准确摘要"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Wednesday delivery is available; I've checked the slot. The items stay as six large blue folders. We'll deliver them on Wednesday instead of collection on Tuesday, and the Tuesday collection option will be removed from the summary. Please confirm that this reflects your change before I finalise the order arrangement.",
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
  "markdown": "闭书回答：instead of表示增加第二方式还是替换？需要早用就能自动确认时段可用吗？核对替换，仍须查询。明天换蓝资料夹场景，保持没变数量规格只改方式日期，最后读回一次完整摘要。服务顺畅要靠准确采纳修正，不靠反复确认所有内容或让旧新安排并存。"
}
```
