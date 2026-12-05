# 完成首次客户接待 · Handle a First Customer Visit

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-005",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "完成首次客户接待",
  "titleEnglish": "Handle a First Customer Visit",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "整合问候、需求澄清和准确总结",
    "给首次来访者清楚的下一步"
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
  "markdown": "虚构成人活动材料服务台接待，任务止于需求和下一步，不涉及真实支付。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A first visit to the materials desk\n\nA customer arrives for the first time. The assistant introduces herself as Rosa and asks how she can help. The customer, Amir, needs six plain notebooks for an adult drawing session. Rosa checks that he wants blank pages, not lined pages, and a small size. She summarises the request, then explains that she will check the shelf. Amir has not placed an order or paid yet.\n\n初来顾客Amir找六本成人绘画用本，员工Rosa自介问需，核空白非横线、小号，复述后去查架。尚未下单付款。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "How can I help?开问，Do you mean blank pages?澄清，So you need…总结，I'll check the shelf给下一步。plain在本课结合blank pages澄清，不能仅凭模糊词猜是否无印花或无横线。接待完整不等于已经完成订单；描述实际完成到哪一步，让顾客知道接下来会发生什么。",
  "examples": [
    {
      "english": "How can I help you today?",
      "chinese": "今天需要什么帮助？"
    },
    {
      "english": "Do you mean blank pages rather than lined pages?",
      "chinese": "指空白而非横线页吗？"
    },
    {
      "english": "I'll check the shelf for six small notebooks.",
      "chinese": "去架上查六本小本。"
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
  "prompt": "最终要什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Six small notebooks with blank pages"
    },
    {
      "id": "option-2",
      "text": "Six large lined notebooks"
    },
    {
      "id": "option-3",
      "text": "An already paid order of twelve books"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "需求经Rosa核实为六、小号、空白页，尚未下单付款。首次接待要按已澄清规格总结，不能因plain一词含糊而忽略后续明确限制。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Rosa下一步是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Claim the notebooks were already delivered"
    },
    {
      "id": "option-2",
      "text": "Check the shelf for the requested type and number"
    },
    {
      "id": "option-3",
      "text": "Ask Amir to change his name"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "正文明确去查架上可用物品，接待与需求核实已完成，供货还没确认。不能将下一步写成已送达，也没有任何需要改名字的服务任务。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Rosa写完整初接待话语，介绍自己、问需、核空白非横线小号六本，汇总并说去查架。不要虚构价格订单或付款已完成。",
  "successCriteria": [
    "问候介绍问需",
    "规格数量澄清",
    "下一步真实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, I'm Rosa. How can I help today? Do you mean six small notebooks with blank pages rather than lined pages? Thank you, Amir. I'll check the shelf for that exact type and number before we continue.",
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
  "prompt": "两人做首次接待，顾客只先说plain notebook，员工通过必要问题澄清并交代下一步，不反复弹式确认每句。",
  "successCriteria": [
    "自然顺畅",
    "关键歧义核准",
    "不虚报交易"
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
  "prompt": "新情境：你Eli接待第一次来的Nora，要八个成人活动用大号红文件袋非夹子，核清后去查架。写完整短接待，不沿用六本小绘画本。",
  "successCriteria": [
    "角色问候明确",
    "八大红袋非夹",
    "查货为下一步"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, I'm Eli. Welcome to the materials desk. You need eight large red document envelopes for an adult activity, not folders. Is that right, Nora? Thank you. I'll check the shelf for that type and quantity before confirming availability.",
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
  "markdown": "闭书回答：plain为何仍需核空白页？复述需求后是否已经付款下单？核对词义可能含糊，后续澄清才准；没有。明天换八个红文件袋做初接待，让顾客复述你理解的物品及下一步。完整体验是顺畅地从问候到查货，不是用虚构交易状态把流程假装一次做完。"
}
```
