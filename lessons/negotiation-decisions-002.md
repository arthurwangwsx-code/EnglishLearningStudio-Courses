# 确认数量与单位 · Check the Quantity and Unit

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-002",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "确认数量与单位",
  "titleEnglish": "Check the Quantity and Unit",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "区分件、包、箱等计数单位",
    "用最终总件数复述采购数量"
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
  "markdown": "虚构成人工作坊马克笔包装表，价格与品牌均不涉及真实商品。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Three packs are not three pens\n\nFor this practice order, one pack contains six markers. A box contains four packs. Lina wants eighteen markers, so she needs three packs, not three boxes. Three boxes would contain twelve packs and seventy-two markers. The seller asks her to confirm the number of packs and the total marker count together. This helps both people understand the same quantity before discussing price.\n\n本例一包六笔，一箱四包。Lina需十八笔所以三包非三箱；三箱十二包七十二笔。卖方请同时确认包数总笔数，谈价前双方数量一致。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/negotiation-decisions-002.png",
  "alt": "包装表：一包六笔，一箱四包二十四笔；所需三包十八笔，非三箱十二包七十二笔。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "contains说明包装构成，three packs of six给每包与包数，eighteen markers in total给最终件数。box与pack在本例有固定不同内容，不能把数量three单独说完让人猜单位。确认总件数可发现单位错，而不需要反复确认同一简单事实多次。",
  "examples": [
    {
      "english": "One pack contains six markers.",
      "chinese": "一包含六笔。"
    },
    {
      "english": "We need three packs, eighteen markers in total.",
      "chinese": "要三包，共十八笔。"
    },
    {
      "english": "Three boxes would contain seventy-two markers.",
      "chinese": "三箱会有七十二笔。"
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
  "prompt": "十八笔需要多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "Three boxes"
    },
    {
      "id": "option-2",
      "text": "Three packs"
    },
    {
      "id": "option-3",
      "text": "Eighteen boxes"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "每包六，十八除六为三包；每箱四包，所以三箱七十二笔远超所需。算数须按给定包装关系，不能把同样三的单位互换。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "三箱共有多少包？",
  "choices": [
    {
      "id": "option-1",
      "text": "Three"
    },
    {
      "id": "option-2",
      "text": "Eighteen"
    },
    {
      "id": "option-3",
      "text": "Twelve"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "一箱四包，三箱是十二包，十二包各六笔共七十二。十八是想要笔数而不是箱中包数，读表需逐层对应单位再计算。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Lina的数量确认，需十八笔即三包每包六，不是三箱；请卖方按三包报价。完整保留包、箱、笔，不只说我要三个。",
  "successCriteria": [
    "十八笔三包",
    "明确排三箱",
    "报价单位清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I need eighteen markers, so please quote for three packs of six. I don't want three boxes, which would contain seventy-two markers. Could you confirm three packs and eighteen individual markers in total before we discuss the price?",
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
  "prompt": "伙伴只说三个，你问单位并用总笔数复述，避免把三包听成三箱。",
  "successCriteria": [
    "单位追问必要",
    "总件数复核",
    "不靠猜"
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
  "prompt": "新情境：虚构文件袋一包五、箱含三包。顾客要二十个即四包，不是四箱六十个。写数量确认并请按包报价，不用原笔包装。",
  "successCriteria": [
    "二十个与四包关系",
    "四箱六十排除",
    "文件袋单位准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We need twenty document envelopes, which means four packs of five. Please quote for four packs, not four boxes. Four boxes would contain sixty envelopes in this example. Could you confirm the pack count and total item count together?",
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
  "markdown": "关表回答：三个为什么不能独立成为清楚订单？三箱与三包各多少笔？核对单位缺失，七十二与十八。明天用五袋一包三包一箱说明四包二十袋，再排除四箱。总件数核对帮助及早发现误解，不是为了增加无意义确认；当双方单位一致后即可继续谈价格。"
}
```
