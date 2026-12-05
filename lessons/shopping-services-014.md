# 说明账单错误 · Checking a Duplicate Charge

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-014",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "说明账单错误",
  "titleEnglish": "Checking a Duplicate Charge",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "用记录描述账单差异",
    "请求核实而不提前判断原因或结果"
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
  "markdown": "虚构打印订单出现两行相同取件费。本课只练习客服沟通，不要求读取真实账户或支付资料。"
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
      "name": "Sana"
    },
    {
      "id": "b",
      "name": "Support"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could you help me check invoice P602? It lists the collection service fee twice, but I booked only one collection.",
      "chinese": "能帮我核对P602账单吗？取件服务费列了两次，但只预约一次。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Certainly. Could you describe the two entries without sending any payment passwords or full card details?",
      "chinese": "当然。请描述两行项目，不要发支付密码或完整卡号。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Both say 'collection service' and show four pounds. The printing charge is listed separately and looks correct to me.",
      "chinese": "两行都写取件服务各四英镑。印刷费另列，看起来正确。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Thanks. I'll compare the invoice with the booking record. It may be a duplicate, but I need to check before confirming a correction.",
      "chinese": "谢谢。我对照预约记录。可能重复，但确认更正前需查。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That makes sense. Please let me know whether the second fee should be removed and how any corrected total will be recorded.",
      "chinese": "理解。请告诉我第二行是否应删除，以及更正总额怎样记录。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll reply in this support thread after the review. Raising the query doesn't itself confirm that an adjustment or refund has been completed.",
      "chinese": "核对后在本客服对话回复。提出查询本身不代表调整或退款已完成。"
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
  "explanation": "账单核对用lists…twice描述记录差异，booked only one说明对照事实。looks correct to me限定个人检查范围，不保证账单其他所有内容无误。may be a duplicate保留原因待核实，corrected total说明更正后总额。remove a fee与refund a payment可能涉及不同状态，不能在未查前把查询写成已退款。",
  "examples": [
    {
      "english": "The invoice lists the same fee twice.",
      "chinese": "账单把同一费用列了两次。"
    },
    {
      "english": "Could you compare it with the booking record?",
      "chinese": "能和预约记录核对吗？"
    },
    {
      "english": "Please confirm any corrected total in writing.",
      "chinese": "请书面确认任何更正后的总额。"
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
  "prompt": "Sana指出的具体差异是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two £4 collection entries for one booked collection"
    },
    {
      "id": "option-2",
      "text": "An unknown printing price with no invoice"
    },
    {
      "id": "option-3",
      "text": "A confirmed refund of every charge"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "她有账单和单次预约，两行取件费均4，是待核对的差异。印刷费她认为正常，更无已完成退款；具体记录比笼统说账单错了更清楚。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "客服目前承诺了什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Immediate confirmed refund"
    },
    {
      "id": "option-2",
      "text": "A review and reply in the same support thread"
    },
    {
      "id": "option-3",
      "text": "That every fee is permanently free"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "客服承诺对照记录后回复，并未确认更正或退款结果。将审核步骤升级成最终财务结果会错误表达任务状态。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Sana写查询摘要，含P602、两行各4取件费而只预约一次、印刷项暂未发现问题，请核对并书面确认更正结果。不要发密码或声称退款已经完成。",
  "successCriteria": [
    "记录差异准确",
    "核对范围有限",
    "请求结果而非提前宣告"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please review invoice P602. It shows two collection-service entries of £4 each, although I booked one collection. The separate printing charge appears correct to me. Could you compare the invoice with the booking record and confirm whether one fee should be removed? Please record any corrected total and the next step in this support thread.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用合成账单作说明，先读出两项记录，再解释差异，最后请求核对和书面回复。",
  "successCriteria": [
    "金额单位明确",
    "不推测故意收费",
    "调整状态不虚构"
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
  "prompt": "新情境：合成活动发票E411列三份材料包每份6，但你订两份；场地费看似正确。写查询并请对照订单，确认总额及后续，不用取件服务费内容。",
  "successCriteria": [
    "三份与两份差异",
    "每份6和场地项范围",
    "核实与书面结果"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check event invoice E411 against my order? It lists three material packs at £6 each, but I ordered two. The venue fee appears correct to me. Please confirm the right pack quantity, any revised total and what happens next. I am asking for a review rather than assuming that a correction has already been processed.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：两行同名费用是否已经证明原因？客服回复核对是否等于退款完成？核对仍需对照记录、流程与结果不同。用一句话指出差异，再写一句只含明确请求的结尾。明天换材料包数量账单，检查数量、单价、原订单与总额；保留“看起来正确”的个人范围，不给出未验证的全账单无误或故意多收结论。"
}
```
