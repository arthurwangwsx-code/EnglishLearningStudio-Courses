# 退换有问题商品 · Explaining a Problem After Purchase

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-007",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "退换有问题商品",
  "titleEnglish": "Explaining a Problem After Purchase",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "描述商品问题与购买信息",
    "询问处理选项并区分检查与批准"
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
  "markdown": "顾客Lin向虚构店铺咨询有问题的台灯。本课练习服务沟通，不提供电器维修指导或法律权利判断。"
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
      "name": "Lin"
    },
    {
      "id": "b",
      "name": "Assistant"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, I bought this desk lamp here on Monday. The switch doesn't work as expected, and I'd like to ask about the next step.",
      "chinese": "你好，我周一在这里买了台灯，开关不能正常工作，想问下一步。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry to hear that. Do you have the receipt or order reference?",
      "chinese": "很抱歉。有收据或订单号吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Yes, here's the receipt. I haven't tried to repair it. Could you explain the options after you check it?",
      "chinese": "有，这里是收据。我没尝试修理。检查后能说明可选处理吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Our service team will review the problem first. We can discuss a replacement or another response once they confirm the details.",
      "chinese": "服务团队会先检查，确认细节后可讨论更换或其他处理。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "How will you contact me, and roughly when should I expect an update?",
      "chinese": "怎么联系我，大概何时有进展？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "We can reply through your existing order message. I'll request an update by Friday, but that isn't approval of a replacement yet.",
      "chinese": "可通过原订单消息回复。我会申请周五前更新，但这还不是批准更换。"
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
  "explanation": "售后沟通先说购买时间和可观察问题，再问next step。doesn't work as expected描述现象，不需要技术诊断。once they confirm…说明后续讨论依赖检查；an update是进展消息，不等于replacement approved。receipt或order reference帮助定位记录，不需提供账户密码。roughly when请求预计时间，而非凭空设定对方保证。",
  "examples": [
    {
      "english": "The switch doesn't work as expected.",
      "chinese": "开关不能正常工作。"
    },
    {
      "english": "Could you explain the available options?",
      "chinese": "能说明可选处理吗？"
    },
    {
      "english": "An update is not approval of a replacement.",
      "chinese": "进展消息不等于批准更换。"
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
  "prompt": "目前更换台灯是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Already approved"
    },
    {
      "id": "option-2",
      "text": "Still dependent on the service review"
    },
    {
      "id": "option-3",
      "text": "Impossible under every policy"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "店员明确先由服务团队确认，再讨论处理，周五更新不等于批准更换。材料也没有给出所有政策或法律结论，不能断言永远不可能。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪个信息有助于店铺定位购买记录？",
  "choices": [
    {
      "id": "option-1",
      "text": "The receipt or order reference"
    },
    {
      "id": "option-2",
      "text": "The customer's password"
    },
    {
      "id": "option-3",
      "text": "An invented technical cause"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "店员索要收据或订单号来查记录，Lin也提供收据。密码不是定位普通订单的必要内容，编造故障原因更不能代替购买信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Lin写售后消息，说明周一购买、开关问题、有收据、未自行修理，请问检查后的选项与更新方式。保留审查状态，不把请求写成已获更换承诺。",
  "successCriteria": [
    "购买和现象具体",
    "收据与未修理",
    "询问流程更新时间"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I bought this desk lamp on Monday and have the receipt. The switch doesn't work as expected, and I haven't tried to repair it. Could your service team review the problem and explain the available options? Please let me know how and when I can expect an update through the order message.",
  "minimumWords": 40,
  "maximumWords": 85
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用虚构商品练习售后说明：购买记录、具体问题、请求检查、询问进度，不给出维修指令。",
  "successCriteria": [
    "不猜故障原因",
    "处理与批准分开",
    "不分享密码"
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
  "prompt": "新情境：你上周订的笔记本缺十页，有订单号，想先让书店核实，再讨论替换，并询问何时回复。写消息，不引用台灯检查方法或自行宣称法定结果。",
  "successCriteria": [
    "缺十页及上周订单",
    "请求核实处理",
    "回复时间询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The notebook from my order last week appears to be missing ten pages. I have the order reference and can provide a photo of the affected section if needed. Could you check the issue and explain whether a replacement or another response is available? Please also let me know when I should expect your reply.",
  "minimumWords": 40,
  "maximumWords": 85
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：周五更新是否保证已经批准换货？描述故障是否必须先判断内部原因？核对不是批准、只需说明观察到的问题。把售后消息分为记录、现象、请求、进度四项。明天换缺页本子练习，不把一种虚构店铺流程推广为所有商家规定；真实权利或安全疑问另行核实，本课只检查沟通信息是否清楚一致。"
}
```
