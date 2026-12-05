# 预约理发服务 · Booking a Haircut and Explaining Length

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-008",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "预约理发服务",
  "titleEnglish": "Booking a Haircut and Explaining Length",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "预约服务并确认时段",
    "用具体长度与确认动作避免误解"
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
  "markdown": "Bo向虚构理发店预约简单修剪。清楚表达个人选择，不需要说明真实外貌或个人资料。"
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
      "name": "Bo"
    },
    {
      "id": "b",
      "name": "Receptionist"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I'd like to book a haircut for Thursday afternoon. Is anything available after three?",
      "chinese": "想预约周四下午理发，三点后有空吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "We have three thirty with Alex or five with Ren. Which would you prefer?",
      "chinese": "Alex三点半或Ren五点，你选哪个？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Three thirty with Alex, please. I only want a trim, about two centimetres off the ends.",
      "chinese": "Alex三点半。我只想修剪，发尾约剪两厘米。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I'll note that. You can confirm the exact length with Alex before the cut begins.",
      "chinese": "我会备注，开始前可和Alex确认具体长度。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. Could you also tell me the price for the service before I arrive? I don't want any extra treatment without asking first.",
      "chinese": "谢谢，能在我到前告诉我价格吗？额外护理请先询问，不要直接加。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes, I'll send the listed price through the booking message. Any additional service will need a separate discussion.",
      "chinese": "可以，通过预约消息发标价。额外服务另行讨论。"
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
  "explanation": "a trim表示修剪，但具体长度仍可不同，应补about two centimetres off the ends。off在这里表示剪去，不是留下两厘米。before the cut begins明确先确认。with Alex表示预约Alex提供服务，after three是可用范围，three thirty是最终时间。extra treatment不是原预约自动包含内容，需要单独询问和讨论。",
  "examples": [
    {
      "english": "I'd like a trim, about two centimetres off.",
      "chinese": "我想修剪，大约剪掉两厘米。"
    },
    {
      "english": "Could we confirm the length before you start?",
      "chinese": "开始前可以确认长度吗？"
    },
    {
      "english": "Please ask before adding another service.",
      "chinese": "增加服务前请先问。"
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
  "prompt": "最终预约是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Thursday at three thirty with Alex"
    },
    {
      "id": "option-2",
      "text": "Thursday at five with Alex"
    },
    {
      "id": "option-3",
      "text": "Friday at three with Ren"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Bo选周四三点半的Alex。五点是Ren的另一个选项，after three是需求范围而非三点整，复述时要保留最终人选与时间。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "two centimetres off the ends表示什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Leave all hair only two centimetres long"
    },
    {
      "id": "option-2",
      "text": "Remove about two centimetres from the ends"
    },
    {
      "id": "option-3",
      "text": "Add a treatment lasting two minutes"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "off the ends指从发尾剪去约两厘米，不是所有头发只留两厘米。两分钟护理则既改变单位也改变服务内容，不符合顾客表达。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Bo写预约确认，包含周四三点半Alex、发尾约剪两厘米、开始前确认长度、提前确认价格及额外服务先讨论。不要把备注当成已经完成服务。",
  "successCriteria": [
    "时间服务者",
    "剪去长度与先确认",
    "价格和额外服务边界"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm my haircut with Alex on Thursday at three thirty. I'd like a trim, about two centimetres off the ends, and I want to confirm the length before the cut begins. Please send the listed price beforehand and ask before adding any extra service.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "练习预约并用具体数量说明服务范围，再加一句开始前确认的请求。",
  "successCriteria": [
    "日期时间服务者完整",
    "长度单位清楚",
    "额外项目需先问"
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
  "prompt": "新情境：你预约周六十点请Jo修改窗帘，只缩短五厘米、不改宽度。请开始前量好确认，并提前说明价格，其他改动需先问。写与理发不同的服务确认。",
  "successCriteria": [
    "周六十点Jo",
    "缩短五厘米宽不变",
    "量好报价与额外改动确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm my appointment with Jo on Saturday at ten. I'd like the curtains shortened by five centimetres, with the width unchanged. Could we measure and confirm the length before the work begins? Please explain the price in advance and ask me before making any other alterations.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：after three是不是最终预约三点整？剪掉两厘米与只留两厘米一样吗？核对范围与三点半不同、剪去与保留不同。写一条含数字和单位的服务需求，再加开始前确认。明天用窗帘修改场景练习，区分长度与宽度、原定服务与额外项目；具体表达比只说“修一下”更容易让双方核对。"
}
```
