# 约定回复时间 · Agree When a Reply Will Arrive

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-008",
  "revision": 4,
  "categoryId": "email-messaging",
  "title": "约定回复时间",
  "titleEnglish": "Agree When a Reply Will Arrive",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "区分确认收到、实质答复与最终决定时间",
    "协商回复安排而不是承诺未知结果"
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
  "markdown": "虚构培训场地询价往来。本课沿用既有课程身份，正文完整重写供本人试学。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Three different points in one email exchange\n\nNina asks a venue about prices for a training day. The venue replies on Monday: 'Thank you, we have your request. We need to check room availability and catering prices. We can send an initial answer by Wednesday at three. This may include questions for you; it will not necessarily be a final quotation.' Nina replies that an initial answer at that time is useful. She asks the venue to tell her on Wednesday if any price is still missing, with a new expected reply time. They have agreed when Nina will hear more, not that every price or booking will be final by then.\n\nNina问培训场地报价，周一场地方确认收到，还需核房间与餐价，周三三点前初答，可能含追问，不一定最终报价。Nina接受，若周三仍缺价格请说明及新预期回复时间。双方约定何时再听消息，不是保证全部价格与预订届时最终确定。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/email-messaging-008.png",
  "alt": "回复安排表：周一只确认收到，周三三点前初答可含问题而非最终报价；缺价格须说明与下次时间；最终报价待核查，未保证周三完成。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "initial answer初步答复与final quotation最终报价不同。by Wednesday at three给答复截止，not necessarily限定答复未必最终。if any price is still missing请对方真实说明缺什么，并约new expected reply time，不能只反复说很快。约回复时间本身不等于同意价格、确认预订或保证检查结果。",
  "examples": [
    {
      "english": "Could you send an initial answer by Wednesday at three?",
      "chinese": "能周三三点前初答吗？"
    },
    {
      "english": "It won't necessarily be a final quotation.",
      "chinese": "不一定是最终报价。"
    },
    {
      "english": "If anything is missing, please give a new expected reply time.",
      "chinese": "若有缺项，请给新的预计回复时间。"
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
  "prompt": "双方确定的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "All prices are approved on Monday"
    },
    {
      "id": "option-2",
      "text": "A room is booked for Wednesday"
    },
    {
      "id": "option-3",
      "text": "Nina will receive an initial answer by Wednesday at three"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "邮件只约初答截止，且明说不一定最终报价。周一只是收到请求，房间与餐价都待核，所以不能推出价格已批或房间已订。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "若周三有价格缺项，应怎样？",
  "choices": [
    {
      "id": "option-1",
      "text": "Report the missing item and a new expected reply time"
    },
    {
      "id": "option-2",
      "text": "Pretend the quote is final"
    },
    {
      "id": "option-3",
      "text": "Stop replying because an initial answer was promised"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Nina明确请求说明缺项与新的预计答复时间，让安排可追踪。假装最终会误导，完全不回则违背初答安排，并不能通过缺资料为沉默提供理由。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Nina回复场地，接受周三三点前初答、理解未必最终报价，若缺餐价请说清并给下一次预计回复；不确认订房或价格。",
  "successCriteria": [
    "初答截止准确",
    "最终报价未承诺",
    "缺项及新时间"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for confirming receipt. An initial answer by Wednesday at three would be useful. I understand that this may include questions and may not be the final quotation. If the catering price is still missing, please tell me and give a new expected reply time. We haven't confirmed a booking or accepted a price at this stage. Best, Nina.",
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
  "prompt": "伙伴问周三是不是价格全定，你解释初答与最终报价，提出缺项时的沟通办法。",
  "successCriteria": [
    "状态区分",
    "截止具体",
    "不把答复当批准"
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
  "prompt": "新情境：你问印刷店双语折页，周二确认收件，周四午前给初步反馈但纸价可能待定。写接受回复时间的消息，请缺项注明和下一次时间，别接受尚未给出的订单价。",
  "successCriteria": [
    "周四午前初步",
    "纸价可能待定",
    "不虚构接受订单"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks for confirming receipt on Tuesday. An initial response by Thursday noon works for us. I understand the paper price may still need checking. If it isn't ready, please state what is missing and when you expect to reply again. This agrees a reply time; it doesn't confirm an order or acceptance of a price we haven't received.",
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
  "markdown": "关表回答：收到、初答、最终报价是否同一阶段？周三三点前保证的具体是什么？核对不是同阶段，只是初答可带问题。明天用印刷询价重建三阶段，写缺项说明和新预计时间。练习把可承诺的回复与仍需核查的价格结果分开，不能为了让时间表漂亮就编造完成。"
}
```
