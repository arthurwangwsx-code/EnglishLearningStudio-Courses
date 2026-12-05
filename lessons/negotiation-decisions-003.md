# 说明简单付款方式 · Ask About Payment Methods in a Practice Quote

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-003",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "说明简单付款方式",
  "titleEnglish": "Ask About Payment Methods in a Practice Quote",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问可用付款方式和付款时间",
    "将付款方式与是否已付款区分"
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
  "markdown": "虚构活动用品店付款方式练习，不提交真实卡号、银行信息或付款。"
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
      "name": "Buyer — Eve"
    },
    {
      "id": "s",
      "name": "Seller — Noah"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "How can we pay for the workshop notebooks?",
      "chinese": "工作坊本可怎么付？"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "For collection orders in this shop, you can pay by card or cash at the desk.",
      "chinese": "本店自取单可柜台卡或现金。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "Do we pay now, or when we collect the notebooks?",
      "chinese": "现在付还是取时？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "For this quote, payment is at collection. We don't need payment details in this conversation.",
      "chinese": "本报价取时付，这对话不用付款资料。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "So we can choose card or cash when we collect. We haven't paid yet, correct?",
      "chinese": "所以取时选卡现金，现在尚未付，对吗？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Correct. This explains the method and time; it doesn't record a payment.",
      "chinese": "对，只说明方式时间非付款记录。"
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
  "explanation": "pay by card/pay in cash说方式，at collection说时机，have paid说已发生付款，三者不同。Can we…?问可用，do we pay now or…?问安排。规则只属本虚构店本报价，不推所有商家都相同；练习讨论不能写成真实交易收据，也不需输入任何真实支付资料。",
  "examples": [
    {
      "english": "Can we pay by card?",
      "chinese": "可刷卡付吗？"
    },
    {
      "english": "Payment is at collection for this quote.",
      "chinese": "本报价取件时付。"
    },
    {
      "english": "We haven't paid yet; we're checking the method.",
      "chinese": "尚未付，只核方式。"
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
  "prompt": "本例何时付款？",
  "choices": [
    {
      "id": "option-1",
      "text": "At collection"
    },
    {
      "id": "option-2",
      "text": "Automatically after asking a question"
    },
    {
      "id": "option-3",
      "text": "Before the quote exists"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "卖方明确本报价自取时付，方式可卡现金。问方式不是自动付款动作，也不能从一般商店经验替换本情境已给的付款时间。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "对话要求真实支付资料吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, post a full card number"
    },
    {
      "id": "option-2",
      "text": "No, it only explains method and timing"
    },
    {
      "id": "option-3",
      "text": "Yes, any bank password is a course answer"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Noah明确不需要支付资料，课程只模拟语言，不应把卡号密码当答案。了解可用方式与真实授权付款是不同事，练习不能产生付款记录。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Eve的付款安排确认，本店自取时可卡或现金，不是现在付，当前没付款只是核方式。不要填真实支付资料或把例子当所有商家规则。",
  "successCriteria": [
    "两方式准确",
    "取时非现在",
    "讨论非付款记录"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you. For this quote, we can pay by card or in cash when we collect the notebooks. We don't need to pay now, and we haven't paid yet. This message only confirms the method and timing.",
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
  "prompt": "角色扮演问方式再问时机，同伴说所以你已付，你解释已知安排和实际未付。",
  "successCriteria": [
    "方式时机分开",
    "状态真实",
    "无需支付资料"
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
  "prompt": "新情境：虚构艺术店本报价只在取件时卡付，不收现金、不需现在支付。写安排确认并说明尚未付款，不照搬卡现金两种可选。",
  "successCriteria": [
    "仅卡非现金",
    "取件时付",
    "未付款状态"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For this quote, payment is by card at collection, and cash isn't accepted. We don't need to pay now. I understand the payment arrangement, but no payment has been made in this conversation. Please keep that distinction in the summary.",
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
  "markdown": "闭书回答：pay by card与have paid含义一样吗？本例取时付款能否推所有商家都这样？核对不一样，不能。明天换只卡付的虚构店说明方式时机及未付状态。练习中用合成安排即可，不需任何真实卡号或密码；清楚确认付款方式也不代表已经授权实际付款。"
}
```
