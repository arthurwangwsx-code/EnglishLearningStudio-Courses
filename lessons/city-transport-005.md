# 第一次乘车任务 · Your First Walk From the Station

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-005",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "第一次乘车任务",
  "titleEnglish": "Your First Walk From the Station",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合路线图和地标找到目的地",
    "区分分段时长与总步行时长"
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
  "markdown": "查看原创虚构路线图，从车站步行到博物馆。示意图不按真实比例，也不是现实过街或导航建议。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## An L-shaped route\n\nStart at the station's north exit. On this practice map, north is at the top. Walk straight north for about three minutes to the library. Turn right there and walk east for about two minutes. The museum is at the end of that path. The park is south of the museum, not your destination. The whole walk is about five minutes, without stops.\n\n从车站北出口开始，练习图上北向朝上。向北直走约三分钟到图书馆，那里右转向东再走约两分钟，到路尽头的博物馆。公园在博物馆南面，不是目的地。不停留全程约五分钟。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/city-transport-005.png",
  "alt": "非比例L形路线图：北向朝上，车站左下，图书馆左上，博物馆右上，公园右下。车站向北约三分钟到图书馆，右转向东约两分钟到博物馆。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "图上north北、east东、south南、west西是固定方位；left与right相对行进方向。此时向北走，右转后向东，但不能把所有right都机械翻为east。for about three minutes表示该段约三分钟，whole walk表示全程。先辨起点与朝向，再看转弯地标；图上出现公园不代表需要经过它。",
  "examples": [
    {
      "english": "Walk north to the library.",
      "chinese": "向北走到图书馆。"
    },
    {
      "english": "Turn right and walk east.",
      "chinese": "右转向东走。"
    },
    {
      "english": "The whole walk is about five minutes.",
      "chinese": "全程步行约五分钟。"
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
  "prompt": "根据图，在哪个地标改变方向？",
  "choices": [
    {
      "id": "option-1",
      "text": "The library"
    },
    {
      "id": "option-2",
      "text": "The park"
    },
    {
      "id": "option-3",
      "text": "The museum entrance after arrival"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "L形路线的转角在左上的图书馆，先向北再向东。公园在右下，不在路线；博物馆是终点，不是途中右转地标。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "全程约多久，且去哪里？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two minutes to the park"
    },
    {
      "id": "option-2",
      "text": "Three minutes to the museum"
    },
    {
      "id": "option-3",
      "text": "Five minutes to the museum"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "两段约三分钟加两分钟共五分钟，终点为博物馆。三分钟只到图书馆，两分钟只描述后段；不能把分段时长当成全程。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "根据路线图给初来朋友写说明，明确车站北出口、三分钟图书馆右转、向东两分钟博物馆及总时长，不把公园作为必经点。",
  "successCriteria": [
    "起点朝向",
    "图书馆右转分段",
    "目的地总约五分钟"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Start at the station's north exit and walk north for about three minutes to the library. Turn right there and walk east for about two minutes to the museum. The whole walk is about five minutes. You don't need to go to the park.",
  "minimumWords": 35,
  "maximumWords": 65
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用手指沿图走一遍再口述方向，指出一个不在路线上的地标。",
  "successCriteria": [
    "行进与地图一致",
    "分段和全程区别",
    "公园不是终点"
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
  "prompt": "新情境：练习图中从画室向东走四分钟到钟楼，再左转向北一分钟到社区花园，市场在钟楼南边不需去。写路线和全程，不沿用车站图书馆地标。",
  "successCriteria": [
    "向东四分钟钟楼",
    "左转向北一分钟",
    "花园五分钟非市场"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "From the studio, walk east for about four minutes to the clock tower. Turn left and walk north for one minute to the community garden. The whole walk is about five minutes. The market is south of the tower, but you don't need to go there.",
  "minimumWords": 35,
  "maximumWords": 65
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上图回答：向北走时右转会朝哪边？公园是否在路线内？核对此图为向东、公园不在路线。分别说三分钟与五分钟对应哪段，再画一个不同的L形路线口述。明天换成向东后左转的迁移图，先确认朝向再判断左右；示意时长只是练习估计，不用于现实出行保证或忽视现场交通信息。"
}
```
