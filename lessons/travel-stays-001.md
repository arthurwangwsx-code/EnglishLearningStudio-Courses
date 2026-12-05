# 介绍旅行目的地 · Talking About a Short Trip

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-001",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "介绍旅行目的地",
  "titleEnglish": "Talking About a Short Trip",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "介绍目的地、同行者与旅行目的",
    "区分工作旅行与休闲安排"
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
  "markdown": "Mina向朋友Jay介绍前往虚构目的地Amber Bay的短途安排，不提供真实目的地推荐。"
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
      "name": "Jay"
    },
    {
      "id": "b",
      "name": "Mina"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Where are you going next week?",
      "chinese": "你下周去哪？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm going to Amber Bay with my friend, Cora.",
      "chinese": "和朋友Cora去Amber Bay。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Is it a work trip?",
      "chinese": "是出差吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No, it's a short holiday. We want to walk by the water and visit an art gallery.",
      "chinese": "不是，短假期。想在水边走走、看画廊。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "How long are you staying?",
      "chinese": "住多久？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Three nights. We have a small hotel near the station, but we haven't planned every day.",
      "chinese": "三晚，酒店靠车站，但没排满每天。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "That sounds nice. Are you travelling alone after that?",
      "chinese": "听起来不错，之后单独旅行吗？"
    },
    {
      "id": "turn-08",
      "roleId": "b",
      "english": "No, we are both coming home on Sunday.",
      "chinese": "不是，两人周日一起回。"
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
  "explanation": "I'm going to加目的地表示计划前往，with加同行者，for a holiday或a work trip说明目的。How long询问持续多久，three nights是住宿晚数，不自动等于三天所有活动。both指两人都，alone是单独。介绍行程不必填满每日计划，haven't planned every day承认仍有自由空间，不意味着完全没有住宿安排。",
  "examples": [
    {
      "english": "I'm going to Amber Bay with a friend.",
      "chinese": "我和朋友去Amber Bay。"
    },
    {
      "english": "It's a short holiday, not a work trip.",
      "chinese": "这是短假期，不是出差。"
    },
    {
      "english": "We're staying for three nights.",
      "chinese": "我们住三晚。"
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
  "prompt": "Mina此行主要目的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A short holiday"
    },
    {
      "id": "option-2",
      "text": "A confirmed work meeting"
    },
    {
      "id": "option-3",
      "text": "Moving home permanently"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Mina明确否定出差，说是短假期，计划水边散步和画廊。三晚酒店不意味着永久搬家，不能从travel一词推断工作目的。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "谁周日回家？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only Mina"
    },
    {
      "id": "option-2",
      "text": "Only Cora"
    },
    {
      "id": "option-3",
      "text": "Both Mina and Cora"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "最后一句both说明Mina和Cora都周日回来，且明确不是之后单独旅行。问句中的alone是假设，不是被确认的安排。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mina给新朋友写行程介绍，包含Amber Bay、Cora、休闲目的、三晚、站旁酒店与周日两人回家，不编造每天活动或酒店价格。",
  "successCriteria": [
    "目的地同行目的",
    "三晚与酒店位置",
    "两人周日回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm going to Amber Bay with my friend Cora for a short holiday. We're staying three nights in a hotel near the station. We want to walk and visit a gallery. We're both coming home on Sunday.",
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
  "prompt": "用虚构目的地介绍一次短途旅行，说清四项信息，再回答一个How long问题。",
  "successCriteria": [
    "同行者与目的明确",
    "晚数不是任意改天数",
    "不虚构已定活动"
  ],
  "referenceTurnIds": [
    "turn-07",
    "turn-08"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你下周独自去虚构Oak City参加两天工作坊，住一晚，周五回家。写介绍，区分独行、工作学习目的和住一晚，不套用Mina三晚休闲行程。",
  "successCriteria": [
    "独行Oak City",
    "两天工作坊一晚",
    "周五返回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm going to Oak City alone next week for a two-day workshop. I'm staying for one night. This is a learning trip, not a holiday. I'm coming home on Friday.",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：Mina是独自旅行吗？三晚能直接改写成三天所有安排都定好吗？核对与Cora同行、晚数不提供全部日程。用where、who with、why、how long各问一句。明天换工作坊旅行回答这些问题，保留活动天数与住宿晚数区别；不知道的价格或每日安排就不补写。"
}
```
