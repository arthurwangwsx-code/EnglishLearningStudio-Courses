# 询问价格并结账 · Checking the Bill

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-004",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "询问价格并结账",
  "titleEnglish": "Checking the Bill",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "理解单价、合计与付款方式",
    "礼貌核对账单中的不一致"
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
  "markdown": "阅读虚构收银情境，金额仅用于基础语言与计算练习，不涉及真实收费政策。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## At the counter\n\nJo has a sandwich for £5 and a tea for £2. The bill shows £9. Jo asks, 'Could you check the total, please?' The server sees an extra tea on the bill and changes the total to £7. Jo asks if she can pay by card. The server says yes and offers a receipt. Jo takes the receipt and says thank you.\n\nJo点了5英镑三明治和2英镑茶，账单却显示9。她请服务员核对合计。服务员发现多算了一杯茶，改成7。Jo询问能否刷卡，对方同意并提供小票；Jo收下并致谢。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "How much is…?询问单项价格，What's the total?询问合计。Could you check…?礼貌要求复核，比直接认定对方故意多收更合适。pay by card是刷卡，pay in cash是现金，receipt是付款小票；不同店付款方式可能不同，因此本课只依据这次服务员的回答，不推广为所有地方都收卡。",
  "examples": [
    {
      "english": "How much is the sandwich?",
      "chinese": "三明治多少钱？"
    },
    {
      "english": "Could you check the total, please?",
      "chinese": "请核对一下合计好吗？"
    },
    {
      "english": "Can I pay by card?",
      "chinese": "我可以刷卡吗？"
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
  "prompt": "更正后应付多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£9"
    },
    {
      "id": "option-2",
      "text": "£7"
    },
    {
      "id": "option-3",
      "text": "£5"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "三明治5加一杯茶2，合计7。原先9多算了一杯2英镑的茶；5则只包含三明治，漏掉了实际点过的茶。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Jo发现不一致后首先怎么说？",
  "choices": [
    {
      "id": "option-1",
      "text": "You always cheat customers."
    },
    {
      "id": "option-2",
      "text": "Could you check the total, please?"
    },
    {
      "id": "option-3",
      "text": "I want another tea."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Jo先提出核对请求，让服务员检查具体账项。指责所有顾客都被欺骗没有证据，另点一杯茶则不能说明原账单为什么需要更正。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写出Jo在柜台可以连续说的三句话：提出总额疑问，说明一份5元三明治和一杯2元茶，询问刷卡及小票。保留礼貌，不加入未经证实的动机判断。",
  "successCriteria": [
    "提出复核",
    "两项金额正确",
    "刷卡和小票"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check the total, please? I had one sandwich for five pounds and one tea for two pounds. Can I pay by card and have a receipt, please?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练结账：问合计、礼貌核对一个多算项目、询问付款方式并致谢。",
  "successCriteria": [
    "金额表达清楚",
    "先核对不指责",
    "付款方式用疑问句"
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
  "prompt": "新情境：文具摊一本笔记本4元、一支笔1元，账单显示6元，你只拿了这些。写请求复核的话，并询问能否现金付款，不沿用餐饮项目或原金额。",
  "successCriteria": [
    "4加1而非6",
    "礼貌核对",
    "询问现金"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check my bill, please? I have one notebook for four pounds and one pen for one pound. I think the total is five pounds. Can I pay in cash?",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看材料回答：原账单为何多了2英镑？Jo用了什么礼貌核对句？核对多算一杯茶，以及Could you check the total, please。再说清by card和in cash的搭配。明天用两种全新的商品和价格做一次结账角色扮演，先自己算合计，再练习发现差异后的提问；计算正确和语言礼貌都要保留，不推断收银员的动机。"
}
```
