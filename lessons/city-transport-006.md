# 换乘地铁与公交 · One Change to Reach the Gallery

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-006",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "换乘地铁与公交",
  "titleEnglish": "One Change to Reach the Gallery",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "理解换乘点、线路与行驶方向",
    "区分路线计划与当前站台信息"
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
  "markdown": "在虚构城市线路中，Nina询问去画廊的换乘。线路名称与时间只是教学数据。"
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
      "name": "Nina"
    },
    {
      "id": "b",
      "name": "Staff"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Does this metro line go directly to the City Gallery?",
      "chinese": "这条地铁直达城市画廊吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Not directly. Take the Blue Line towards East Gate and change at Central for the Green Line.",
      "chinese": "不直达。乘蓝线往East Gate，在Central换绿线。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Which direction do I need on the Green Line?",
      "chinese": "绿线坐哪个方向？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Towards Hill Park. Get off at Gallery Square. The gallery is beside that station.",
      "chinese": "往Hill Park，在Gallery Square下，画廊在站旁。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "So I change once at Central, not at East Gate?",
      "chinese": "就是Central换一次，不是East Gate换？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "That's right. East Gate is the direction of the first train, not your change point. Check the current signs for the Green Line platform at Central.",
      "chinese": "对，East Gate是第一段方向，不是换乘点。到Central看当前绿线站台标识。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thanks. I'll keep the route and the platform information separate.",
      "chinese": "谢谢，我会把路线和站台信息分开核对。"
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
  "explanation": "towards接行驶方向终点，change at接换乘地点，get off at接下车站；同一句里出现多个站名时要分清角色。go directly表示直达，change once表示一次换乘。not at…纠正误解。路线方案不必提供固定站台号码，current signs可能另给现场信息，不能把方向终点当成必须坐到底的目的地。",
  "examples": [
    {
      "english": "Take the Blue Line towards East Gate.",
      "chinese": "乘蓝线往East Gate方向。"
    },
    {
      "english": "Change at Central for the Green Line.",
      "chinese": "在Central换乘绿线。"
    },
    {
      "english": "Get off at Gallery Square.",
      "chinese": "在Gallery Square下车。"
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
  "prompt": "在哪里换乘？",
  "choices": [
    {
      "id": "option-1",
      "text": "East Gate"
    },
    {
      "id": "option-2",
      "text": "Central"
    },
    {
      "id": "option-3",
      "text": "Hill Park"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Central是明确换乘点，East Gate是第一段方向，Hill Park是绿线方向。几个站名都真实出现在本题，但它们在路线中的功能并不相同。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "绿线应往哪边坐，在哪站下？",
  "choices": [
    {
      "id": "option-1",
      "text": "Towards Hill Park, off at Gallery Square"
    },
    {
      "id": "option-2",
      "text": "Towards East Gate, off at Central"
    },
    {
      "id": "option-3",
      "text": "Any direction, off at the last stop"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "工作人员给出的绿线方向是Hill Park，下车站Gallery Square。方向终点用于选方向，不表示一定坐到最后一站，第二项还混合了第一段信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同行朋友写两段路线，说明蓝线方向、Central换绿线、绿线方向和Gallery Square下车，再提醒当前站台看现场标识，不加入未提供的站台号。",
  "successCriteria": [
    "蓝线方向及Central换",
    "绿线Hill Park方向下车站",
    "现场站台核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Take the Blue Line towards East Gate and change once at Central for the Green Line. On the Green Line, travel towards Hill Park and get off at Gallery Square. The gallery is beside the station. Check the current platform signs at Central rather than guess a platform number.",
  "minimumWords": 40,
  "maximumWords": 85
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用线路、方向、换乘、下车四个标签口述路线，请朋友指出每个站名的角色。",
  "successCriteria": [
    "方向和换乘不混淆",
    "一次换乘",
    "站台未知保留"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：从社区乘公交4往Harbour，在Market换公交9往West End，于Garden Road下。写给朋友的指引，说明Harbour不是换乘点，站点位置需看当前标识。",
  "successCriteria": [
    "公交4方向Market换",
    "公交9方向下车站",
    "Harbour非换乘"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Take bus 4 towards Harbour and change at Market for bus 9 towards West End. Get off at Garden Road. Harbour is the first bus's direction, not the place to change. Please check the current stop signs at Market before boarding the second bus.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看材料回答：East Gate是换乘点吗？Gallery Square与Hill Park分别起什么作用？核对East Gate为首段方向，Gallery Square下车、Hill Park第二段方向。把四个站名按角色分类再复述。明天用公交迁移路线练习，站名越多越要说出towards、change at、get off at；现实站台与运行状态须以当前信息核实。"
}
```
