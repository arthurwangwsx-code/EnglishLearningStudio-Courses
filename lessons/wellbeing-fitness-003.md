# 预约一般服务时间 · Booking a General Information Session

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-003",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "预约一般服务时间",
  "titleEnglish": "Booking a General Information Session",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "预约普通服务说明时间",
    "区分咨询服务与诊疗内容"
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
  "markdown": "预约虚构社区活动中心的入会说明，不涉及就医分诊或临床建议。"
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
      "name": "Jin"
    },
    {
      "id": "b",
      "name": "Reception"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I'd like to book an information session about the community centre's activities.",
      "chinese": "想预约社区中心活动介绍。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "We have Tuesday at ten or Thursday at two. The session is fifteen minutes.",
      "chinese": "周二十点或周四两点，十五分钟。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thursday at two, please. Is this a fitness assessment?",
      "chinese": "周四两点，是体能评估吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No. It only explains the timetable, booking process and facilities. It is not a medical or fitness assessment.",
      "chinese": "不是，只介绍时间表、报名与设施，不做医学或体能评估。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. Can I ask about quieter activity times?",
      "chinese": "谢谢，能问安静些的活动时间吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. Please meet us at the main reception. We'll confirm the appointment in a message.",
      "chinese": "可以，请到主前台，稍后消息确认预约。"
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
  "explanation": "information session是说明会，assessment是评估，两者服务范围不同。about接主题，fifteen minutes是时长，at two是开始点。Thursday at two作为选择后仍等确认信息。Can I ask about…?询问话题范围，不应把设施介绍当成对个人身体情况的判断或许可。复述时带日期、时间、地点和目的。",
  "examples": [
    {
      "english": "I'd like an information session about the activities.",
      "chinese": "想约活动说明。"
    },
    {
      "english": "Is this an assessment or an introduction?",
      "chinese": "是评估还是介绍？"
    },
    {
      "english": "The session starts at two and lasts fifteen minutes.",
      "chinese": "两点开始，十五分钟。"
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
  "prompt": "说明会提供什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A medical diagnosis"
    },
    {
      "id": "option-2",
      "text": "Timetable, booking and facility information"
    },
    {
      "id": "option-3",
      "text": "A guaranteed exercise prescription"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "前台明确范围只是活动安排、预订与设施介绍，不含医学或体能评估。不能因为在活动中心就把普通信息服务当成个人健康建议。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Jin选择的时间地点是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Tuesday ten, outside the gym"
    },
    {
      "id": "option-2",
      "text": "Thursday two, main reception"
    },
    {
      "id": "option-3",
      "text": "Thursday fifteen, any room"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Jin选择周四两点，前台指主前台。十五是分钟时长，不是钟点；另一个周二选项未被选定，预约还将通过消息确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Jin写预约确认请求，周四两点主前台、十五分钟活动说明，想问安静时段，明确不是评估，并等待确认消息，不添加诊疗需求。",
  "successCriteria": [
    "时地时长",
    "说明范围与安静问题",
    "确认待消息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm my information session on Thursday at two, at the main reception. I understand it lasts fifteen minutes and explains activities, bookings and facilities, not a health assessment. I'd also like to ask about quieter activity times. Thank you.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练预约一个普通说明服务，核对它做什么和不包含什么，再复述时间。",
  "successCriteria": [
    "主题清楚",
    "时间时长区别",
    "范围不夸大"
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
  "prompt": "新情境：虚构图书馆周五十一点有二十分钟数字借阅说明，入口咨询台见，不是设备维修。你想问大字显示设置。写确认请求，不沿用活动中心健身内容。",
  "successCriteria": [
    "周五十一二十分钟",
    "咨询台数字借阅非维修",
    "大字显示问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm the digital-borrowing introduction on Friday at eleven, for twenty minutes. I'll meet you at the entrance information desk. I understand this is an explanation of the service, not device repair. Could I ask about larger text settings during the session?",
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
  "markdown": "遮住材料回答：十五分钟是开始时间吗？信息说明是否包括体能评估？核对是时长、没有评估。把日期、开始、时长、地点、服务范围分五项复述。明天换数字借阅说明，使用相同核对能力而换主题；服务名称里有健康或活动相关词，不代表自动提供诊断或个人训练许可。"
}
```
