# 办理简单付款 · Paying Once, Checking First

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-004",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "办理简单付款",
  "titleEnglish": "Paying Once, Checking First",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "核对数量与总价后选择付款方式",
    "付款状态不清楚时先请店员确认"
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
  "markdown": "Finn购买虚构文具用品。本课只练习收银交流，不涉及银行故障诊断、账户资料或真实支付操作。"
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
      "name": "Assistant"
    },
    {
      "id": "b",
      "name": "Finn"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "That's two pens at one pound each and a notebook at four pounds. Six pounds altogether.",
      "chinese": "两支笔每支一英镑，笔记本四英镑，共六英镑。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Thank you. Can I pay by card?",
      "chinese": "谢谢，可以刷卡吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Yes. Please wait for the screen to show the result.",
      "chinese": "可以，请等屏幕显示结果。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "The screen is blank now. Did the payment go through?",
      "chinese": "现在屏幕空白了。付款成功了吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Let me check before you try again. Yes, it shows paid. Would you like a receipt?",
      "chinese": "重试前我先检查。显示已付。要小票吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes, please. So I don't need to pay again?",
      "chinese": "要，谢谢。所以不需要再付一次？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "That's right. Here are your items and receipt.",
      "chinese": "对，这是商品和小票。"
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
  "explanation": "at one pound each表示每件一英镑，altogether表示合计。Did the payment go through?询问付款是否完成；屏幕空白本身不能说明成功或失败。Let me check before you try again先核实状态，避免语言上把不确定当作未付款。receipt是收据，已确认paid后再复述不需重付；本情境不要求输入或分享任何账户信息。",
  "examples": [
    {
      "english": "Two pens at one pound each.",
      "chinese": "两支笔每支一英镑。"
    },
    {
      "english": "Did the payment go through?",
      "chinese": "付款成功了吗？"
    },
    {
      "english": "Could you check before I try again?",
      "chinese": "我重试前能先核实吗？"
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
  "prompt": "购买项目合计多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£5"
    },
    {
      "id": "option-2",
      "text": "£6"
    },
    {
      "id": "option-3",
      "text": "£8"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "两支笔各1合计2，加笔记本4共6。只加一支笔会得5；把数量或单价重复计算则可能误得8，需要先核对each的含义。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "屏幕空白后对话中的下一步是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Pay again immediately"
    },
    {
      "id": "option-2",
      "text": "Share bank passwords"
    },
    {
      "id": "option-3",
      "text": "Ask the assistant to check the payment status"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Finn先询问，店员核实显示paid后确认不需重付。屏幕空白不是失败证据，也没有任何需要分享密码的理由；本题重点是确认状态而非猜测。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Finn身份写三四句收银交流，先核对两支笔和笔记本合计六，再询问能否刷卡；屏幕没有结果时请求检查而不是立即再付，最后要小票。",
  "successCriteria": [
    "数量与六英镑",
    "刷卡询问",
    "状态核实和小票"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "That's two pens and one notebook, six pounds altogether. Can I pay by card? The screen is blank; could you check whether the payment went through before I try again? I'd like a receipt, please.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练一轮付款，加入结果不明确的瞬间，用问题确认状态后再决定下一句。",
  "successCriteria": [
    "合计先核对",
    "不明确时不编造成功失败",
    "礼貌索取收据"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你买两张活动票每张3、一本节目册2，显示结果不清楚。写核对总额及付款状态的话，最后请提供票和收据，不使用文具商品。",
  "successCriteria": [
    "两票加册共8",
    "询问状态",
    "票和收据"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I have two tickets at three pounds each and one programme at two pounds. Is the total eight pounds? The result isn't clear on the screen. Could you check the payment status, please? I'd also like the tickets and a receipt.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：each表示单价还是总价？空白屏幕是否足以认定付款失败？核对单价、不能只凭屏幕猜。再口算两支笔加本子的金额，并用英语询问是否付款成功。明天换活动票场景，练习核对数量、总额和状态三步；这里的语言练习不替代真实交易记录确认，也不需要披露账户或密码。"
}
```
