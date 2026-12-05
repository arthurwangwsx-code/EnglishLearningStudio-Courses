# 说明出发与到达时间 · Departure Is Not Arrival

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-004",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "说明出发与到达时间",
  "titleEnglish": "Departure Is Not Arrival",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "区分出发、到达与集合时间",
    "根据行程表描述简单时间顺序"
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
  "markdown": "阅读虚构直达班次与朋友集合消息。时间只用于本题，不是真实交通时刻。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Meet before the bus leaves\n\nThe bus to Stone Bay leaves Hill Station at nine fifteen and arrives at ten. There are no changes on this journey. Mei asks Sol to meet her at the station entrance at nine. They need time to find the stop together. Sol first thinks nine is the departure time, so Mei explains: 'We meet at nine; the bus leaves at nine fifteen.'\n\n去Stone Bay的车九点十五从Hill站出发，十点到达，中途不换乘。Mei请Sol九点在站入口见，留时间一起找站点。Sol误以为九点发车，Mei澄清九点集合、九点十五发车。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "leaves表示离开发车，arrives表示抵达到站，meet表示人之间集合，三者不能混用。at nine fifteen是九点十五，at ten是十点。before the bus leaves表示发车前；from…to…可说明起终点。no changes在这里是不换乘，不表示时刻永远不变。复述时间时要带对应事件，避免只发三个数字让朋友猜。",
  "examples": [
    {
      "english": "We meet at nine.",
      "chinese": "我们九点集合。"
    },
    {
      "english": "The bus leaves at nine fifteen.",
      "chinese": "车九点十五出发。"
    },
    {
      "english": "It arrives at ten.",
      "chinese": "它十点到达。"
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
  "prompt": "九点对应什么事件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Arrival at Stone Bay"
    },
    {
      "id": "option-2",
      "text": "Meeting at the station entrance"
    },
    {
      "id": "option-3",
      "text": "Bus departure"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Mei明确九点在入口集合，九点十五才出发，十点到达。三个时间各对应不同事件，不应把最早的数字自动理解成发车。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "从九点十五到十点的表列行程多久？",
  "choices": [
    {
      "id": "option-1",
      "text": "Fifteen minutes"
    },
    {
      "id": "option-2",
      "text": "Forty-five minutes"
    },
    {
      "id": "option-3",
      "text": "One hour and fifteen minutes"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "九点十五到十点相差四十五分钟。十五分钟是集合到发车的预留时间，不能把这段准备时间误算成整个乘车行程。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mei写给Sol的集合确认，分别说明九点入口见、九点十五发车、十点到Stone Bay及无需换乘，至少一句解释为什么提前见面。",
  "successCriteria": [
    "三事件时间准确",
    "起终点与无换乘",
    "提前找站点原因"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's meet at Hill Station entrance at nine so we can find the stop together. The bus leaves at nine fifteen and arrives at Stone Bay at ten. We don't need to change buses.",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用三句话说集合、出发和到达，每句话必须把时间与事件连在一起。",
  "successCriteria": [
    "不只罗列数字",
    "时间顺序合理",
    "动词与事件匹配"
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
  "prompt": "新情境：你们两点在展馆入口见，接驳车两点二十走，两点五十到公园。写确认并说明有二十分钟找上车点，不沿用早班车时间。",
  "successCriteria": [
    "两点集合",
    "二点二十走二点五十到",
    "预留二十分钟"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's meet at the exhibition entrance at two. That gives us twenty minutes to find the shuttle stop. The shuttle leaves at two twenty and arrives at the park at two fifty.",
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
  "markdown": "遮住材料回答：九点是发车还是集合？四十五分钟是哪段时间？核对集合、九点十五到十点乘车。再算集合到发车的十五分钟，把两种时长分开说。明天换下午接驳安排，先写事件再配时间；向朋友发消息时用meet、leave、arrive明确含义，别把不换乘误写成时刻永远不会变化。"
}
```
