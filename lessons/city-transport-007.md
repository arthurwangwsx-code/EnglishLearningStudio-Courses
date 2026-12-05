# 预约出租车 · Confirming a Taxi Pickup

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-007",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "预约出租车",
  "titleEnglish": "Confirming a Taxi Pickup",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "预约接车并区分接车时间与希望到达时间",
    "确认会面点、费用状态与联系方法"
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
  "markdown": "Kai向虚构接车服务询问预约。所有时间与报价为本题情境，不推荐真实出行服务。"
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
      "name": "Kai"
    },
    {
      "id": "b",
      "name": "Dispatcher"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I'd like to arrange a taxi from the community centre to North Hall tomorrow. I need to arrive by ten.",
      "chinese": "想约明天从社区中心去North Hall的车，十点前要到。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "We can request a pickup at nine fifteen. The journey is usually around twenty minutes, but traffic can change that.",
      "chinese": "可申请九点十五接，通常约二十分钟，但交通会变。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Please note the main entrance on Pine Road, not the side gate. Is the pickup confirmed yet?",
      "chinese": "请记Pine路正门，不是侧门。接车已确认吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Not yet. I'm checking availability. The estimated fare is fourteen pounds, and I'll confirm the booking details in a message.",
      "chinese": "还没，正查可用车辆。估价十四英镑，稍后消息确认预约细节。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Could that message also explain how to contact the driver and whether card payment is available?",
      "chinese": "消息能一并说明怎样联系司机、是否可刷卡吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. Please wait for confirmation before treating the nine-fifteen request as an accepted booking.",
      "chinese": "可以，请先等确认，不要把九点十五请求当作已经接受的预约。"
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
  "explanation": "need to arrive by ten是希望最晚到达时间，pickup at nine fifteen是接车时点，不是到达目的地。request与confirmed booking状态不同，estimated fare是估价而非最终保证。not the side gate用于排除容易混淆地点。询问联系和付款方式可用whether…，在收到确认前使用proposed或requested描述预约更准确。",
  "examples": [
    {
      "english": "I need to arrive by ten.",
      "chinese": "我需要十点前到。"
    },
    {
      "english": "The pickup is requested for nine fifteen.",
      "chinese": "申请九点十五接车。"
    },
    {
      "english": "Could you confirm the meeting point and payment options?",
      "chinese": "能确认会面点与付款方式吗？"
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
  "prompt": "九点十五是什么时间？",
  "choices": [
    {
      "id": "option-1",
      "text": "The requested pickup"
    },
    {
      "id": "option-2",
      "text": "A guaranteed arrival at North Hall"
    },
    {
      "id": "option-3",
      "text": "The final payment time"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "调度员提出申请九点十五接车，且仍查车辆。十点是到达需求，二十分钟是通常行程估计；不能把这些时间角色混在一起。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "本题预约当前是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Confirmed without a message"
    },
    {
      "id": "option-2",
      "text": "Requested, awaiting availability and confirmation"
    },
    {
      "id": "option-3",
      "text": "Already completed"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "调度员明确not yet并要求等确认。提供估价和通常路程并不自动表示预约成功，更不能记录成接送完成。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Kai写预约需求摘要，包含明天起终点、十点前到、拟九点十五正门接、非侧门、确认与联系付款询问，保留估价与预约待确认状态。",
  "successCriteria": [
    "接车与到达区别",
    "入口具体",
    "等待确认及联系付款"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please request a nine-fifteen pickup tomorrow from the community centre's main entrance on Pine Road to North Hall. I need to arrive by ten. Please don't use the side gate. Could you confirm availability, the fare details, how to contact the driver and whether I can pay by card before I treat the booking as accepted?",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练预约，先说到达需求，再核对拟接车时间与会面点，最后询问确认状态。",
  "successCriteria": [
    "时间角色明确",
    "排除错误入口",
    "不把估计当保证"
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
  "prompt": "新情境：你为展品预约取送，周三十一点前送到展馆，拟十点从工作室后侧装卸门取，不是公众入口。写需求，询问可用性和完整费用，别宣称已获确认。",
  "successCriteria": [
    "取件与送达分开",
    "后装卸门非公众门",
    "费用和预约确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you arrange collection of our display materials on Wednesday? They need to reach the exhibition hall by eleven. We would like a ten o'clock pickup at the studio's rear loading door, not the public entrance. Please confirm availability and the complete price before accepting the booking. We are still checking the arrangement.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：到达十点前等于十点接车吗？收到十四英镑估价是否等于预约已确认？核对时间事件不同、仍需确认。写三句区分需求、申请与已接受安排。明天换展品取送场景，核对门口、时间、联系人和费用状态；真实交通与价格可能变化，本题数据只用于表达清楚而不构成准点保证。"
}
```
