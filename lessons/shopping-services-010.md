# 解决网购问题任务 · An Online Order That Has Not Arrived

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-010",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "解决网购问题任务",
  "titleEnglish": "An Online Order That Has Not Arrived",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "从订单记录整理延迟问题",
    "提出含记录与明确下一步的询问"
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
  "markdown": "查看虚构网购时间线。仅使用合成订单号，不要求上传真实账户截图、住址或付款信息。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Use the record, not a guess\n\nOrder Q214 contains two storage boxes. It was placed on Monday, dispatched on Tuesday, and given an estimated delivery window of Thursday to Friday. On Saturday morning, the tracking page still says 'in transit', and no parcel has arrived. The estimate has passed, but the record does not show that the parcel is lost. The buyer writes through the order's existing support message, lists the dates and asks the seller to check the current status and next step. The buyer does not place a duplicate order or post an address publicly to get attention. Any revised delivery estimate or other response still needs confirmation.\n\n合成订单Q214有两个收纳箱，周一下单周二发出，预计周四至周五送达。周六早跟踪仍显示运输中，包裹未到。预计窗口已过，但记录不证明丢失。买家通过订单已有支持消息列日期，要求核实状态和下一步，不重复下单、不公开住址；新预计或其他处理仍需确认。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/shopping-services-010.png",
  "alt": "合成订单Q214时间线：周一下单两箱，周二发出，周四至周五预计送达，周六早仍在途且未收到，需要询问更新而非断言丢失。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "was placed和was dispatched描述订单记录事件，has not arrived描述到现在未到。estimated window与guaranteed date不同，has passed只说明时间已过，不证明原因。Could you check the current status?请求核实，What is the next step?请求可执行回应。用existing order message联系可把信息限定在相关记录中，本题无需公开地址或账户资料。",
  "examples": [
    {
      "english": "The estimated delivery window has passed.",
      "chinese": "预计送达窗口已经过去。"
    },
    {
      "english": "The tracking page still says 'in transit'.",
      "chinese": "跟踪页仍显示运输中。"
    },
    {
      "english": "Could you check the status and confirm the next step?",
      "chinese": "能核实状态并确认下一步吗？"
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
  "prompt": "周六早可以确定什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The parcel is definitely lost"
    },
    {
      "id": "option-2",
      "text": "The estimate has passed and the parcel has not arrived"
    },
    {
      "id": "option-3",
      "text": "A replacement has already been approved"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "时间记录支持预计窗口已过且未收到，但在途状态不直接证明丢失，也没有任何已批准替换的信息。询问应保持事实与原因未知的区别。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪条消息更有助于核实？",
  "choices": [
    {
      "id": "option-1",
      "text": "You always lose every parcel."
    },
    {
      "id": "option-2",
      "text": "Q214 was dispatched Tuesday, estimated Thursday–Friday, and has not arrived Saturday."
    },
    {
      "id": "option-3",
      "text": "Here is my account password."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "第二条含合成订单号、发货日期、预计窗口和当前未到事实，便于查记录。绝对化指责无依据，密码不应成为普通客服查询材料。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "根据时间线替买家写客服询问，含Q214、两收纳箱、周二发货、周四五预计和周六未到，请核实当前状态与下一步，不自行认定丢失或更换已获批。",
  "successCriteria": [
    "订单事实与日期",
    "当前未到不猜原因",
    "请求状态和下一步"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, order Q214 is for two storage boxes. It was dispatched on Tuesday with an estimated Thursday-to-Friday delivery window. It is now Saturday morning, the tracking still says 'in transit', and I haven't received it. Could you check the current status and confirm the next step, including any revised estimate?",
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
  "prompt": "看图口头汇报订单进展，区分已记录事件、过期估计和原因未知，再提出一个问题。",
  "successCriteria": [
    "按顺序说明",
    "不将估计当保证",
    "不公开私人地址"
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
  "prompt": "新情境：合成印刷订单P318周三确认、周四开始制作、预计周五取，周六仍显示制作中未收到通知。给店铺写事实和核实请求，不沿用包裹在途或寄送日期。",
  "successCriteria": [
    "P318正确时间线",
    "制作中未通知",
    "请求当前状态和取件安排"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check printing order P318? It was confirmed on Wednesday and production started on Thursday, with collection estimated for Friday. It is now Saturday, the record still says 'in production', and I haven't received a collection message. Please confirm the current status and the next collection arrangement rather than an unverified promise.",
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
  "markdown": "合上时间线回答：发货是否等于已送达？预计窗口已过能否证明丢失？核对两种事件不同、原因仍需查。把四个时间点按顺序复述，再删除消息里的无证据猜测。明天换印刷订单整理记录，保留订单号、日期、当前事实和请求；使用合成资料练习即可，不需要将真实账户截图或住址放入公开讨论。"
}
```
