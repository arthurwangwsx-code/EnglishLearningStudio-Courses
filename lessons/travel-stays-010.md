# 抵达陌生城市任务 · Arriving With One Clear Route

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-010",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "抵达陌生城市任务",
  "titleEnglish": "Arriving With One Clear Route",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "结合路线图、住宿信息和会面安排抵达",
    "核实最后一段与未确认入住细节"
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
  "markdown": "你抵达虚构Riverton。地图是原创非比例示意，旅馆与服务时间只为语言任务，不作真实导航建议。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## From the station to the guesthouse\n\nYou arrive at Riverton Station at three. Your practice note says to use the east exit, walk east for five minutes to the visitor desk, then turn left and walk north for four minutes to Pine Guesthouse. The visitor desk is open until four in this story. Your room booking begins today, but the note does not confirm whether the room is ready at three. You plan to ask the desk to check the route information and message the guesthouse about arrival. A friend offers to meet you at the café south-west of the guesthouse, but you agree to confirm a meeting time after checking in rather than promise an exact arrival from walking estimates alone.\n\n三点到Riverton站，从东出口东走五分钟到游客咨询，再左转北走四分钟到Pine旅馆。咨询处本题四点关。预订今天开始，但没确认三点房间就绪。你先核路线并给旅馆发到达消息，朋友可在旅馆西南咖啡店见，入住后再定时间，不凭估步行就保证具体抵达。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/travel-stays-010.png",
  "alt": "虚构抵达图：车站左下，东走五分钟到右下咨询处，左转北走四分钟到右上旅馆；咖啡店位于旅馆西南方区域，会面时间待入住后商定，地图非比例。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "arrival note描述到达路线，booking begins today只说明日期，不保证房间任何时刻都ready。turn left后方向取决于当前行进方向，本题先向东再左转朝北。after checking in说明会面确认的前置事件。walking estimates是行走估计，不含咨询或办理时间，不能把九分钟加三点直接宣布朋友会面已定。",
  "examples": [
    {
      "english": "Use the east exit and walk east to the visitor desk.",
      "chinese": "用东出口向东走到咨询处。"
    },
    {
      "english": "Is the room ready for my arrival?",
      "chinese": "我到时房间准备好了吗？"
    },
    {
      "english": "I'll confirm a meeting time after checking in.",
      "chinese": "入住后我再确认会面时间。"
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
  "prompt": "从咨询处应往哪边去旅馆？",
  "choices": [
    {
      "id": "option-1",
      "text": "North after turning left"
    },
    {
      "id": "option-2",
      "text": "West back to the station"
    },
    {
      "id": "option-3",
      "text": "South to the café first"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "路线先东到咨询处，再左转向北到旅馆。咖啡店是之后可能会面的地方，不在这段规定路径上；不能把图上所有地点都当必经点。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么不能直接约朋友三点九分见？",
  "choices": [
    {
      "id": "option-1",
      "text": "Walking estimates exclude checking and check-in time"
    },
    {
      "id": "option-2",
      "text": "The guesthouse booking is certainly cancelled"
    },
    {
      "id": "option-3",
      "text": "The visitor desk is always closed"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "五加四只是估计步行，尚需咨询和办理，房间就绪也未知。材料未说取消，咨询处本题到四点，所以精确会面不能只靠行走加法确定。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给朋友写抵达安排，说明三点站到、东出口经咨询处转北去旅馆、房间需问，入住后确认咖啡店见面。避免把估计九分钟当包含全部手续的保证。",
  "successCriteria": [
    "地图路线正确",
    "房间就绪待问",
    "会面在入住后确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I arrive at the station at three. I'll use the east exit, walk to the visitor desk and then turn left towards the guesthouse. The walking estimate is about nine minutes, but I need to check the route and ask whether the room is ready. I'll confirm our café meeting time after checking in rather than promise an exact time now.",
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
  "prompt": "沿图口述抵达顺序，指出一项路线事实、一项未知住宿信息与一项之后再定的安排。",
  "successCriteria": [
    "左右按行进方向",
    "估计不包含手续",
    "不把后续会面提前确认"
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
  "prompt": "新情境：你两点到展览站，南走三分钟到接待台再右转西走六分钟到工作室，桌位今天起但未确认已备好。与同事入住场地后再定茶歇。写路线和确认安排。",
  "successCriteria": [
    "南后右转西",
    "九分钟仅步行",
    "桌位准备和茶歇待确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I arrive at Exhibition Station at two, then walk south for three minutes to reception and turn right to walk west for six minutes to the studio. Nine minutes is only the walking estimate. I still need to check whether my workspace is ready. I'll confirm our tea-break meeting after completing the arrival process.",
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
  "markdown": "遮住图回答：向东走后左转朝哪？今天开始的预订是否证明三点房间就绪？核对朝北、准备状态仍需问。把九分钟步行和办理等候分开，再写会面确认条件。明天用工作室新路线练习，先确定行进方向再判断左右；真实抵达仍查现场路线，不把练习估计变成对朋友的精确保证。"
}
```
