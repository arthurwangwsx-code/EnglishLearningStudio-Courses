# 处理航班延误任务 · Managing a Delay Across Three Conversations

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-015",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "处理航班延误任务",
  "titleEnglish": "Managing a Delay Across Three Conversations",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "针对服务方、住宿方和同伴分别提出相关问题",
    "把通知事实与未确认安排分开"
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
  "markdown": "虚构航班延误导致晚到。本题不提供现实航空保障、住宿赔付或法律规则，只练习跨服务沟通。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Not everyone needs the same message\n\nA practice flight was due to arrive at five, but the latest message now estimates arrival at eight thirty. The guesthouse note says the usual staffed reception ends at nine, while the group originally planned dinner with Jo at seven. The flight estimate alone does not confirm when travellers will leave the airport or reach the guesthouse. Ada makes three separate enquiries. She asks the carrier about the current arrival information and any relevant next steps for her booking. She asks the guesthouse whether a later arrival can be arranged and what confirmation is needed, without assuming a late-entry method exists. She tells Jo that dinner at seven no longer fits the current plan and proposes discussing another time after the revised arrival arrangement is clearer. She does not send an unverified room-entry instruction to the group or describe a new dinner as booked before Jo agrees.\n\n模拟航班原五点到，最新估八点半；旅馆通常有人前台九点结束，原约七点与Jo晚餐。航班到达不等于离机场或到旅馆时间。Ada分别问承运方当前信息与预订下一步、旅馆是否可晚到及如何确认，不假定存在夜间入住法；告诉Jo七点不再匹配，等安排清楚再谈时间。不向全组发未经核实的进房指令，也不在Jo答应前写新晚餐已订。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/travel-stays-015.png",
  "alt": "延误联系表：承运方到达估20:30需当前预订信息；旅馆通常21点前台结束需问晚到；Jo原19点晚餐需另谈；全组只在安排确认后统一收信息。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "跨服务沟通要按每方能回答的问题拆分，rather than sending the same vague message说明避免模糊群发。estimated arrival与arrival at the guesthouse不同。Can late arrival be arranged?请求安排而不假定权限；propose another time不等于book dinner。share agreed details later先核实再转告，让同伴得到统一、可执行的信息。",
  "examples": [
    {
      "english": "The arrival estimate doesn't tell us when we'll reach the guesthouse.",
      "chinese": "到达估计不说明何时到旅馆。"
    },
    {
      "english": "Could a later arrival be arranged for this booking?",
      "chinese": "这次预订可安排晚到吗？"
    },
    {
      "english": "Let's discuss dinner once the arrival plan is clearer.",
      "chinese": "到达安排更清楚后再谈晚餐。"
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
  "prompt": "为什么不能直接确认八点半到旅馆？",
  "choices": [
    {
      "id": "option-1",
      "text": "Eight thirty is the flight arrival estimate, not the full onward journey"
    },
    {
      "id": "option-2",
      "text": "The guesthouse has definitely closed forever"
    },
    {
      "id": "option-3",
      "text": "Dinner automatically moves to any time"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "八点半仅估航班到达，未包括离机场和后续路程。旅馆九点通常前台结束不等于永久关闭，晚餐时间也需Jo同意，不能自动搬动。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "谁最适合回答是否能为这次预订安排晚到？",
  "choices": [
    {
      "id": "option-1",
      "text": "Jo alone"
    },
    {
      "id": "option-2",
      "text": "The guesthouse contact"
    },
    {
      "id": "option-3",
      "text": "An invented instruction from another hotel"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "旅馆才能说明该预订的晚到安排与确认方式。朋友Jo负责晚餐协商，不应替旅馆授权；别家酒店经验也不能直接成为本次进房指令。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "根据表给旅馆写消息，说明原五点现估八点半航班到、九点前台条件和到店仍未知，询问是否可安排晚到与确认方式，不自动要求开放或发布进房指令。",
  "successCriteria": [
    "飞抵与到店区分",
    "九点条件",
    "请求具体晚到确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our flight was originally due at five, but the latest estimate is now eight thirty. That is airport arrival, so we cannot yet confirm when we will reach the guesthouse. We understand reception is usually staffed until nine. Could you explain whether a later arrival can be arranged for our booking and what confirmation you need? Please don't assume we already have an agreed late-entry method.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用三段短话分别联系承运方、旅馆和Jo，每段只提对方能回答的核心问题。",
  "successCriteria": [
    "问题对象匹配",
    "时间范围保留",
    "新安排待同意"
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
  "prompt": "新情境：展品预计六点到仓而非原三点，场地接收台六点半结束，同事原四点布展。分别说明该向物流、场地和同事问什么，不能把到仓当到展区。",
  "successCriteria": [
    "物流当前到仓",
    "场地晚接收确认",
    "同事改布展需同意"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll ask the delivery provider for the current warehouse arrival estimate and booking update. Then I'll ask the venue whether receiving after six thirty can be arranged, since warehouse arrival at six is not arrival in the exhibition area. I'll tell the setup colleague that the original four o'clock plan no longer fits and discuss a new time once the route is clearer, rather than announce an unagreed change.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上联系表回答：问Jo能否代替旅馆确认晚到？航班八点半到是否包括之后全部流程？核对不能、到达范围不同。为三方各写一个专属问题，再划掉对方无法回答的内容。明天换展品延误，分别查物流、接收与团队安排；统一转告前要有实际确认，不用听起来顺畅的推测替代跨服务协调。"
}
```
