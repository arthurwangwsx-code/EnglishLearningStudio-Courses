# 售后协商任务 · Agreeing on a Useful After-Sales Response

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-015",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "售后协商任务",
  "titleEnglish": "Agreeing on a Useful After-Sales Response",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "根据截止时间比较售后处理选项",
    "确认请求、可用性与最终同意"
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
  "markdown": "虚构活动展示架缺少连接件，需要与店铺协商。表中方案仅为本题服务情境，不构成真实退换政策或安全装配指导。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The replacement part is not the whole problem\n\nAn organiser receives a display stand on Monday, but the package is missing a connector. The event begins on Friday morning. The seller offers to send the missing part with an estimated Monday arrival, which would be too late for the event. A local collection option could make the part available on Thursday afternoon, but stock is not yet confirmed. The seller also mentions a loan stand that may be available for collection on Wednesday; its dimensions need checking. The organiser does not use the incomplete stand or invent an assembly method. Instead, she asks the seller to confirm Thursday stock and the loan stand's size, then discusses who could collect it. She wants a usable option before Friday, not simply a promise that a part will eventually arrive. No option has been accepted until those details are clear.\n\n周一收到展示架缺连接件，活动周五早开始。卖家寄件预计下周一才到，太晚；本地周四下午取件可能可行但库存未确认；周三或有借用展示架，但尺寸待查。组织者不使用缺件架或自创装配，先问周四库存、借用尺寸与谁能取。需要的是周五前可用方案，不只是最终有配件；细节未清前尚未接受任何项。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/shopping-services-015.png",
  "alt": "展示架售后三选：寄连接件预计下周一晚于周五活动；周四下午本地取连接件需确认库存和取件人；周三可借架需确认尺寸与可用性。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "售后方案要看是否解决实际需求，而不只看是否提供某种回应。would be too late说明时间冲突，could work if…说明成立条件。subject to stock confirmation保留库存未知，no option has been accepted防止把讨论当同意。usable before Friday是结果需求，谁取、何时取和尺寸是否匹配是不同待确认项，应逐项询问。",
  "examples": [
    {
      "english": "Monday would be too late for our event.",
      "chinese": "周一对我们的活动太晚。"
    },
    {
      "english": "Collection could work if stock is confirmed.",
      "chinese": "若确认库存，取件可能可行。"
    },
    {
      "english": "Could you confirm the loan stand's dimensions?",
      "chinese": "能确认借用展示架尺寸吗？"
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
  "prompt": "为什么单纯寄配件不满足当前需要？",
  "choices": [
    {
      "id": "option-1",
      "text": "The estimated arrival is after the event begins"
    },
    {
      "id": "option-2",
      "text": "The organiser needs no connector"
    },
    {
      "id": "option-3",
      "text": "Friday always comes after Monday in this story"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "事件是本周五早开始，寄件预计之后的周一，已错过实际用途。配件仍需要，但最终收到不等于及时解决；必须按明确的先后关系比较。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "借用架方案还需核实什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Size and availability"
    },
    {
      "id": "option-2",
      "text": "A guaranteed refund already completed"
    },
    {
      "id": "option-3",
      "text": "A different event date chosen without discussion"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "卖家只是提到可能周三可借，尺寸和可用性都待确认。材料没有批准退款，也没同意改活动日；不能用改变需求来假装方案已适合。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给卖家写协商消息，解释周五期限和寄件太晚，请确认周四配件库存及周三借架尺寸可用性，再说你会安排取件后选择，不擅自接受未核实方案。",
  "successCriteria": [
    "截止及寄件冲突",
    "两个可行项的具体核实",
    "取件与选择待确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our event starts on Friday morning, so an estimated Monday delivery would be too late. Could you confirm local stock for Thursday afternoon collection and the dimensions and availability of the possible Wednesday loan stand? Once those details are clear, we can arrange a collector and agree on a useful option. We haven't accepted either arrangement yet.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表说明为什么一个回应不解决需求，再为两个替代分别提出不同的核实问题。",
  "successCriteria": [
    "结果需求清楚",
    "库存与尺寸分开",
    "不把可能当已承诺"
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
  "prompt": "新情境：活动前需印好海报，补印预计活动后到；本地周四可取但数量待查，周三可提供电子版但场地是否可投影未知。写条件协商，明确哪个问题问供应方、哪个问场地。",
  "successCriteria": [
    "补印太晚",
    "本地数量向供应方查",
    "投影向场地方查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The replacement delivery would arrive after the event, so it would not solve the timing problem. Please confirm how many posters could be collected locally on Thursday. I'll separately ask the venue whether a digital version could be projected on Wednesday. We can choose once those facts are checked, rather than assume either alternative will meet the event's needs.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "遮住表格回答：提供配件是否自动满足周五前可用？借用方案和取件方案各缺什么信息？核对时间冲突、尺寸可用性与库存取件人。把一个无条件接受改成could work if的条件回应。明天换海报服务，把问题发给能回答的人，再确认负责人和截止；讨论可选方案不等于同意，更不能通过未商量就改变活动需求来制造完成。"
}
```
