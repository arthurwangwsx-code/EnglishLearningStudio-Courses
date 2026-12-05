# 调整取消行程 · Asking About Cancelling One Part

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-013",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "调整取消行程",
  "titleEnglish": "Asking About Cancelling One Part",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "区分取消部分活动与取消整趟行程",
    "核实适用条件与执行范围"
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
  "markdown": "虚构旅客询问取消导览、保留住宿。只练习服务沟通，不提供真实退款、保险或法律条款建议。"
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
      "name": "Ellis"
    },
    {
      "id": "b",
      "name": "Booking Agent"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I need to change part of my trip. Could you check the cancellation conditions for Friday's guided walk? I want to keep the hotel booking.",
      "chinese": "需改部分行程。请查周五导览取消条件，我想保留酒店。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Certainly. I'll review the walk's terms separately. What is your booking reference for that activity?",
      "chinese": "可以，单独查导览条款。活动预订号是什么？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The practice reference is W305. I haven't decided to cancel until I know the options and any amount involved.",
      "chinese": "合成编号W305。知道选项金额前还没决定取消。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Understood. The conditions may depend on the booking details and timing. I'll explain what applies here rather than use a rule from another activity.",
      "chinese": "明白，可能取决于预订细节与时间。我查本项而非套别项规则。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please also confirm whether changing the walk would affect anything linked to it. Don't change the hotel or other visits without my agreement.",
      "chinese": "也请确认改导览会否影响关联项，没同意不要改酒店或别的参观。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll send the options first and wait for your explicit choice. An enquiry will not be recorded as a completed cancellation.",
      "chinese": "先发选项等明确选择，咨询不记成已取消。"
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
  "explanation": "part of my trip限定范围，keep the hotel强调保留项，separately要求分开核实。cancellation conditions指适用条件，不能由一般印象推断费用或退款。until I know…说明决定前提，explicit choice要求明确选择。linked arrangements提醒检查关联影响，without my agreement说明执行边界；询问取消与实际取消是不同动作。",
  "examples": [
    {
      "english": "I want to cancel only the walk, if the conditions work for me.",
      "chinese": "若条件适合，我只想取消导览。"
    },
    {
      "english": "Please keep the hotel booking unchanged.",
      "chinese": "请保留酒店预订。"
    },
    {
      "english": "Explain the options before taking action.",
      "chinese": "行动前请先说明选项。"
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
  "prompt": "Ellis明确要保留什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The hotel booking"
    },
    {
      "id": "option-2",
      "text": "Every activity must be cancelled"
    },
    {
      "id": "option-3",
      "text": "No arrangement at all"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ellis两次限定范围，酒店要保留，只咨询周五导览。取消一项不等于整趟行程都撤销，更不能未查关联影响就自动改其他项目。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "目前W305是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Cancelled and refunded already"
    },
    {
      "id": "option-2",
      "text": "Under enquiry, awaiting conditions and choice"
    },
    {
      "id": "option-3",
      "text": "Replaced by a different hotel"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ellis未决定，代理要先发条件与选项等明确选择。咨询不是已取消，材料也没有退款或换酒店结果，状态要如实保留。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ellis写范围明确的咨询，含W305周五导览、酒店保留、先核条件金额及关联影响、等明确同意再执行，不加入真实退款政策或宣称取消已完成。",
  "successCriteria": [
    "只导览保酒店",
    "条件费用关联",
    "先说明后选择"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please review the cancellation options for Friday's guided walk, practice reference W305, while keeping my hotel and other visits unchanged. I haven't decided yet. Could you explain the applicable conditions, any amount involved and any linked effects? Please send the information first and wait for my explicit choice before taking action. This is an enquiry, not a completed cancellation.",
  "minimumWords": 50,
  "maximumWords": 110
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练只改部分行程的请求，分别说改变项、保留项、待查条件与执行同意。",
  "successCriteria": [
    "范围可复述",
    "不套别项政策",
    "明确询问非取消"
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
  "prompt": "新情境：你报名社区学习日三课，只想了解取消下午陶艺，保留上午绘画与晚间讲座；先查费用和关联材料包影响再决定。写请求，不说整天已退。",
  "successCriteria": [
    "陶艺咨询而非全取消",
    "绘画讲座保留",
    "费用材料影响等同意"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you check the cancellation options for my afternoon pottery class? Please keep the morning drawing session and evening talk unchanged. I need to understand any fee and whether the shared materials pack is affected before deciding. Send the options first and wait for my explicit agreement; I am not asking you to cancel the whole learning day.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：询问取消等于已取消吗？导览变更能自动带动酒店变更吗？核对都不能。写出改变项与保留项，再提出费用和关联问题。明天换学习日课程，检查你的动词是review、propose还是cancel，状态要对应真实动作；真实退款或条款需另核，不用本故事代替具体服务规定。"
}
```
