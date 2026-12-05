# 安排行程与门票 · Booking a Visit Around a Fixed Time

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-006",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "安排行程与门票",
  "titleEnglish": "Booking a Visit Around a Fixed Time",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "结合固定入场时间安排行程",
    "区分开门时间与已订时段"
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
  "markdown": "阅读虚构小城参观计划，开放时段与票务条件只属于本题，不是真实景点推荐。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A museum slot and a flexible afternoon\n\nCleo has booked a museum entry for eleven on Saturday. The building opens at ten, but her ticket is for the eleven o'clock slot, not any time after opening. She plans to arrive at ten forty-five to find the entrance. The visit usually takes about ninety minutes in this practice plan. After lunch, she may walk to the craft market, which closes at four. A friend suggests adding a gallery at twelve, but Cleo explains that this would overlap with the museum visit. She keeps the afternoon flexible instead of buying another timed ticket before checking the full route and available time.\n\nCleo订周六十一点博物馆入场，馆十点开不代表她能任意时段进。计划十点四十五到入口，练习行程参观约九十分钟。午餐后可去四点关的手工市场。朋友提十二点画廊会与博物馆重叠，她先查全程时间，下午留灵活不急买另一限时票。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "opens at ten表示设施开门，entry slot at eleven是个人预订入场时段，两者不同。arrive at ten forty-five是到场准备，visit takes about ninety minutes是停留估计。overlap with表示时间重叠，may visit保留可选。规划固定活动后再检查路线与余量，不能把所有开放时段当成已经获得入场许可。",
  "examples": [
    {
      "english": "My ticket is for the eleven o'clock slot.",
      "chinese": "我的票是十一点时段。"
    },
    {
      "english": "A twelve o'clock visit would overlap with it.",
      "chinese": "十二点参观会与它重叠。"
    },
    {
      "english": "I'll keep the afternoon flexible.",
      "chinese": "我会让下午安排保持灵活。"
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
  "prompt": "十点开门能否证明Cleo的票十点可以入场？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, any open building ignores ticket times"
    },
    {
      "id": "option-2",
      "text": "No, her booked slot is eleven"
    },
    {
      "id": "option-3",
      "text": "Her ticket is actually for four"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "材料明确个人票是十一点，不是任意开门后时间。开门时间描述设施，预订时段描述她的许可范围，不能把两种信息合并。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "十一点开始九十分钟参观，大约何时结束？",
  "choices": [
    {
      "id": "option-1",
      "text": "Twelve thirty"
    },
    {
      "id": "option-2",
      "text": "Twelve"
    },
    {
      "id": "option-3",
      "text": "Ten forty-five"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "十一点加九十分钟到十二点半，所以十二点画廊会重叠。十点四十五是准备到场，不是参观结束；这是按本题估计计算而非现实保证。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Cleo给朋友说明周六计划，包含十点四十五到、十一点票、约十二点半结束和午餐后市场可选，解释不订十二点画廊的原因，不把开门时间当入场票时段。",
  "successCriteria": [
    "到场入场分开",
    "九十分钟计算",
    "重叠与下午灵活"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll arrive at ten forty-five for my eleven o'clock museum slot. The ninety-minute visit would finish at about twelve thirty, so a gallery booking at twelve would overlap. After lunch, I may visit the craft market before it closes at four. I'll check the route first and keep that part of the day flexible.",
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
  "prompt": "讲一个固定时段加一个可选活动的计划，说明为何另一时段冲突。",
  "successCriteria": [
    "固定和可选区别",
    "加总时长正确",
    "保留路线核实"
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
  "prompt": "新情境：社区课程一点票，提前十二点四十五到，上课七十五分钟；两点另一活动冲突，之后咖啡会可选。写计划，区分开门十二点与你的一点课程。",
  "successCriteria": [
    "十二点开门非上课",
    "一点至二点十五",
    "两点冲突后续可选"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The centre opens at noon, but my class starts at one. I'll arrive at twelve forty-five to find the room. A seventy-five-minute class would end at two fifteen, so I can't also book the two o'clock activity. I may join a coffee meetup afterwards, once I check the timing.",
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
  "markdown": "合上材料回答：开门十点和票十一点分别指什么？为什么十二点画廊不合适？核对设施开放与个人时段不同、九十分钟参观到十二点半。明天用社区课数据计算结束时间，再标固定、可选和冲突三类；不要为填满一天而忽略路程与休息，也不要把预计停留写成精确保证。"
}
```
