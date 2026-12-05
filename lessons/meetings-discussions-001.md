# 确认会议时间 · Checking the Meeting Time

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-001",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "确认会议时间",
  "titleEnglish": "Checking the Meeting Time",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "核对会议日期、开始与到场时间",
    "用复述纠正近似时间误听"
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
  "markdown": "虚构团队会议邀请，日期与房间仅用于语言练习。"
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
      "name": "Nora"
    },
    {
      "id": "b",
      "name": "Davi"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Is the team meeting on Thursday at ten?",
      "chinese": "组会周四十点吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Thursday, yes, but it starts at ten thirty. Please come to Room C at ten twenty-five.",
      "chinese": "周四对，但十点半开始，十点二十五来C室。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. Is ten twenty-five the start time?",
      "chinese": "谢谢，十点二十五开始吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No, that's when we meet at the room. The discussion starts five minutes later.",
      "chinese": "不是，到房间会面时间，五分钟后讨论。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "So Thursday, Room C, arrive at ten twenty-five and start at ten thirty.",
      "chinese": "周四C室，十点二十五到、十点半开始。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Exactly. I'll send the invitation with both times so everyone can check.",
      "chinese": "对，会把两时间写邀请供核对。"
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
  "explanation": "on Thursday说星期，at ten thirty说钟点。arrive与start是不同事件，ten twenty-five是二十五分，ten thirty是三十分。重复时间时带事件可减少误会，不能只回一个数字。So…引复述，Exactly确认。邀请写清到场与开始，五分钟差是本题预留，不是所有会议通用要求。",
  "examples": [
    {
      "english": "The meeting starts at ten thirty on Thursday.",
      "chinese": "周四十点半开始。"
    },
    {
      "english": "Please arrive at ten twenty-five.",
      "chinese": "请十点二十五到。"
    },
    {
      "english": "So we arrive five minutes before the discussion.",
      "chinese": "即讨论前五分钟到。"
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
  "prompt": "讨论何时正式开始？",
  "choices": [
    {
      "id": "option-1",
      "text": "Ten"
    },
    {
      "id": "option-2",
      "text": "Ten twenty-five"
    },
    {
      "id": "option-3",
      "text": "Ten thirty"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Davi纠正十点为十点半，十点二十五只是到房间时间。最初问句不等于确认答案，核对后应按最终明确的事件时间记录。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "到场与开始相隔多久？",
  "choices": [
    {
      "id": "option-1",
      "text": "Five minutes"
    },
    {
      "id": "option-2",
      "text": "Thirty minutes"
    },
    {
      "id": "option-3",
      "text": "One day"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "十点二十五到十点半相差五分钟。三十分是钟点的分钟部分，不是两个事件差值；会议仍在同一周四，不涉及隔天。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Nora给同事写确认，周四C室十点二十五到、十点半讨论开始，并说明不是最初误听的十点。不要把到场与开始写成一个时点。",
  "successCriteria": [
    "星期房间",
    "两个事件时间",
    "更正原误听"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The team meeting is on Thursday in Room C. Please arrive at ten twenty-five; the discussion starts at ten thirty, five minutes later. It does not start at ten as I first thought. I'll check the written invitation too.",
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
  "prompt": "同伴读两个近似时间，你用arrive和start复述，再请他确认。",
  "successCriteria": [
    "事件词不省略",
    "数字区别清楚",
    "复述后有确认"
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
  "prompt": "新情境：周六读书讨论A室两点十五开始，两点零五到，最初你以为两点开始。写更正，计算十分钟间隔，不沿用周四C室。",
  "successCriteria": [
    "周六A室",
    "二点零五与十五",
    "十分钟及原误听"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The reading discussion is on Saturday in Room A. We should arrive at two oh five, and it starts at two fifteen. That gives us ten minutes before the discussion. I first thought it began at two, but that was wrong.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：最初十点猜测后来确认了吗？十点二十五与十点半分别做什么？核对没有、到场与开始。说清五分钟间隔，再换两组钟点互问。明天用读书讨论更正消息，保留事件与数字；重复一句邀请不是只背钟点，而是确认大家对日期、地点和两个动作理解一致。"
}
```
