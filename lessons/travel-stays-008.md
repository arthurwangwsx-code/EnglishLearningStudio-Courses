# 询问航班变更 · When Flight Details Change

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-008",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "询问航班变更",
  "titleEnglish": "When Flight Details Change",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "说明预订原信息与变更后的疑问",
    "核对连接行程影响而不擅自另购"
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
  "markdown": "虚构航空预订讨论。航班、时刻与处理流程均为练习，不提供真实改签权利或承运方规则。"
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
      "name": "Drew"
    },
    {
      "id": "b",
      "name": "Agent"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "My booking message shows the first flight now leaves at three instead of two. Could you check what that means for my connection?",
      "chinese": "预订消息首段由两点改三点，能查对转机有什么影响吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I can review the whole booking. What does the message say about the second flight?",
      "chinese": "我看完整预订。消息对第二段怎么写？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "It still shows five thirty, but I don't have an updated arrival time for the first flight. I don't want to assume the connection still works.",
      "chinese": "仍写五点半，但首段新到达时间未知，不想假定仍接得上。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "That's important to check. A later departure alone doesn't tell us the full connection time. I'll review the revised arrival and the applicable options for this booking.",
      "chinese": "应核实。首段晚走本身不能给完整转机时间。我查新到达及本预订可选处理。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please explain any proposed change and complete cost before I agree. I'd rather not buy a separate flight before the whole itinerary is reviewed.",
      "chinese": "同意前请说明拟改与完整费用，未查整程前不想另买。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood. I'll distinguish confirmed details from proposals when I reply.",
      "chinese": "明白，回复会区分确认信息与提议。"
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
  "explanation": "instead of说明替代原时间，connection是连接下一段行程。departure改变不直接告诉arrival，still shows只说明记录当前显示，不证明整程可行。whole itinerary强调完整行程，proposed change需顾客接受后才成立。before I agree保留决定权，complete cost需解释范围，不默认免费或另购一定必要。",
  "examples": [
    {
      "english": "What does the change mean for my connection?",
      "chinese": "变化对转机有什么影响？"
    },
    {
      "english": "I don't yet have the revised arrival time.",
      "chinese": "我还没有新的到达时间。"
    },
    {
      "english": "Please review the whole itinerary before proposing a change.",
      "chinese": "提出更改前请看完整行程。"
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
  "prompt": "为何现在不能算连接时间？",
  "choices": [
    {
      "id": "option-1",
      "text": "The revised first-flight arrival is unknown"
    },
    {
      "id": "option-2",
      "text": "The second flight has disappeared from every record"
    },
    {
      "id": "option-3",
      "text": "Three always means five thirty"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "已知首段出发改三点、第二段仍显示五点半，但缺首段新到达，不能计算两段间隔。出发时间不是到达时间，也没有说第二段已取消。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Drew希望代理如何回复？",
  "choices": [
    {
      "id": "option-1",
      "text": "Treat every proposal as accepted"
    },
    {
      "id": "option-2",
      "text": "Explain confirmed details, proposals and complete cost separately"
    },
    {
      "id": "option-3",
      "text": "Tell Drew to invent a new arrival time"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Drew请求整程核实和同意前解释，代理也答应区分状态。提议不是已接受变更，未知时刻不能编造为后续决定基础。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Drew写咨询，包含首段两点改三点、第二段仍五点半、首段新到达未知，请查整程连接与选项费用，等你同意再改，不自行宣称权利或处理已完成。",
  "successCriteria": [
    "原新和未知信息",
    "整程连接核实",
    "费用与接受在执行前"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The first flight in my booking now shows a three o'clock departure instead of two, while the connection still shows five thirty. I don't have the revised arrival time, so please review the whole itinerary and whether the connection remains workable. Explain any available options and complete cost, distinguishing confirmed details from proposals, before making a change for me.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "说明一次合成行程变更，明确已知改动、未知字段及完整行程问题。",
  "successCriteria": [
    "离开与抵达不混淆",
    "未查前不买新段",
    "提议需接受"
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
  "prompt": "新情境：展品首段货运两点改三点发，后段仍五点半接，但新到仓时间未给。写给协调人请核全程与费用，先解释再同意，不套用航班政策。",
  "successCriteria": [
    "发车与到仓区别",
    "后段连接未知",
    "整程选项费用先核"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The first delivery leg now departs at three instead of two, but the onward collection still shows five thirty. We don't have a revised warehouse arrival, so please check the entire transfer plan. Could you explain whether the connection works and any proposed alternatives with their full costs? Please wait for our agreement before changing the arrangement.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：三点发车能直接算出五点半前有多少转机时间吗？still shows是否证明连接可行？核对缺新到达、显示不等于可行验证。列出出发、到达、下一段三项，再标未知。明天换货运连接情境，询问完整行程与费用状态；不能用一个时间变化自动推断所有后续安排已调整或已获接受。"
}
```
