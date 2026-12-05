# 理解基础标识 · Read Signs and Follow Their Scope

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-003",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "理解基础标识",
  "titleEnglish": "Read Signs and Follow Their Scope",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "理解基础场地标识的指令",
    "保留标识适用的对象和位置"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading",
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
  "markdown": "虚构博物馆公共区标识，非真实安全规范。先读两人依据标识决定行为的对话记录，再解释范围；朗读为可选支持。"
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
      "name": "Jo"
    },
    {
      "id": "b",
      "name": "Finn"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "The sign says No food or drink in this gallery. We should finish our coffee outside.",
      "chinese": "牌说这展厅禁吃喝，咖啡外面喝完。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Can we take our bags inside? I only see a rule about food and drink.",
      "chinese": "能带包吗？只看到吃喝规则。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "That sign doesn't say. Let's ask at the desk rather than guess.",
      "chinese": "此牌没说，问总台别猜。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Here is another sign: Lift to all floors. The stairs are on the left.",
      "chinese": "另一牌电梯到各层，楼梯左边。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "And this door says Staff only. It isn't the visitor entrance.",
      "chinese": "此门仅工作人员，非访客入口。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Let's use the main entrance and ask about bags there.",
      "chinese": "走主入口并问包。"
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
  "explanation": "No food or drink是简短禁止结构，in this gallery限制场所。Staff only排除一般访客进入；Lift to all floors是方向服务信息而非命令所有人坐电梯。标识文字短但对象范围不能省，没提包不代表已获准或一定禁止。读懂已给规则后对未覆盖问题主动问，比把一块牌推广到全馆所有行为更准确。",
  "examples": [
    {
      "english": "No food or drink in this gallery.",
      "chinese": "本展厅禁止饮食。"
    },
    {
      "english": "Staff only.",
      "chinese": "仅限工作人员。"
    },
    {
      "english": "The sign doesn't mention bags.",
      "chinese": "这标识没提包。"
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
  "prompt": "Staff only的门适合普通访客直接走吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, it is the main entrance"
    },
    {
      "id": "option-2",
      "text": "Only if they have a coffee"
    },
    {
      "id": "option-3",
      "text": "No, it is for staff"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Staff only限定工作人员，对话也明确不是访客入口。持咖啡或看见门都不构成进入许可，标识需连人员范围理解。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "食物饮料牌能直接回答包是否可带吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "No, it doesn't mention bags; ask at the desk"
    },
    {
      "id": "option-2",
      "text": "Yes, every unmentioned object is banned"
    },
    {
      "id": "option-3",
      "text": "Yes, every bag is approved by that sign"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "本牌只规定展厅饮食，没给包信息。不能把未提自动读成批准或禁令，追问总台才可获取该问题的实际场地规则。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给访客写一段入口提醒，说明展厅饮食禁止、Staff only非访客门、电梯覆盖楼层与包规则未给需问。不要把电梯信息写成人人必须使用。",
  "successCriteria": [
    "标识功能区分",
    "范围对象准确",
    "未知去问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please finish food and drinks outside this gallery. The door marked Staff only isn't our entrance. The lift serves all floors, and the stairs are on the left. The signs don't explain the bag rule, so we'll ask at the main desk.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "读出三块标识，再用完整句给朋友解释做什么、去哪、哪些还不清楚。",
  "successCriteria": [
    "禁止与方向不同",
    "对象范围保留",
    "解释可行动"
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
  "prompt": "新情境：社区教室牌写Quiet room、No phone calls、Return books here。给朋友解释保持安静、别打电话、归还书地点；是否能吃点心牌没说，建议询问。",
  "successCriteria": [
    "新标识对应行为",
    "地点信息准确",
    "点心不猜许可"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "This is a quiet room, so keep your voice low and don't make phone calls here. The Return books here sign shows where to leave borrowed books. These signs don't say whether snacks are allowed, so please ask the desk before eating.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：Staff only限定谁？没有提包是否表示包一定获准？核对工作人员与不表示。明天找三则虚构标识分成规则、方向、服务信息，再给每则补地点或人员范围。也问自己是否把说明错当命令；理解短句既要读词也要看功能，未覆盖的实际问题用询问补齐而不是凭猜。"
}
```
