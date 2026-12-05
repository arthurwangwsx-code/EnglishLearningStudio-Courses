# 看懂交通标志 · Reading Signs in a Station

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-002",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "看懂交通标志",
  "titleEnglish": "Reading Signs in a Station",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "识别站内常见功能与方向标识",
    "根据信息选择需要询问的地点"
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
  "markdown": "阅读虚构车站标识说明。这里只解释常见英语文字，不制定交通法规或真实站点通行规则。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Before you choose a way\n\nAt Maple Station, the sign 'Tickets' points to the counter on the left. 'Exit' points to the street door. A blue sign says 'Lift' beside the stairs. The door marked 'Staff only' is not the way to the platforms. If you need help, go to 'Information'. Do not guess the platform from the nearest open door.\n\nMaple站Tickets指左侧售票柜台，Exit指街道出口，楼梯旁蓝牌写Lift。Staff only门不是去站台的路。需要帮助去Information，不根据最近敞开的门猜站台。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "站内文字Tickets指购票相关位置，Exit表示出口，Lift表示电梯，Information表示咨询，Staff only限定仅员工。箭头给方向，文字给功能，需要一起看。the way to…指通往某处的路。出现不确定通道时可问Does this lead to the platforms?，不能把门开着当作允许通行或正确方向的证明。",
  "examples": [
    {
      "english": "Where is the ticket counter?",
      "chinese": "售票柜台在哪？"
    },
    {
      "english": "Does this lead to the platforms?",
      "chinese": "这里通往站台吗？"
    },
    {
      "english": "I'll ask at Information.",
      "chinese": "我到咨询处问。"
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
  "prompt": "想买票，材料中应去哪里？",
  "choices": [
    {
      "id": "option-1",
      "text": "The left-hand ticket counter"
    },
    {
      "id": "option-2",
      "text": "The staff-only door"
    },
    {
      "id": "option-3",
      "text": "The street exit"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Tickets标识指左侧柜台，符合购票需要。员工门与街道出口各有其他功能，不能因看见门或箭头就不看文字直接选择。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "不知道站台路线时应怎样做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Choose the nearest open door"
    },
    {
      "id": "option-2",
      "text": "Ask at Information"
    },
    {
      "id": "option-3",
      "text": "Assume Exit means platform"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "材料建议到Information咨询，未知路线需要核实。出口不是站台，最近敞开门也不能证明正确，标识功能和方向都需要理解。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给第一次来Maple站的朋友写短提醒，说明左侧买票、楼梯旁电梯、咨询位置与员工门不能当站台路线。不要编造具体站台编号。",
  "successCriteria": [
    "Tickets与Lift位置",
    "Information求助",
    "不虚构站台或误走员工门"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The ticket counter is on the left. The lift is beside the stairs. If you don't know the way to the platforms, ask at Information. The staff-only door is not the platform route.",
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
  "prompt": "读出五个功能标识，分别说明你什么时候需要找它，再问一次站台路线。",
  "successCriteria": [
    "功能解释准确",
    "不把出口当站台",
    "有礼貌咨询问题"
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
  "prompt": "新情境：虚构展馆入口牌写Tickets右侧、Lift大厅后、Information入口旁、Staff only后台。写给朋友的指引，区分购票、求助和后台，不使用车站站台内容。",
  "successCriteria": [
    "右侧票务",
    "入口咨询大厅后电梯",
    "后台仅员工"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Buy your ticket at the counter on the right. Information is beside the entrance, and the lift is at the back of the hall. The staff-only door leads backstage, not to the public exhibition.",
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
  "markdown": "遮住材料回答：Lift与Exit各是什么功能？Information能帮助解决什么问题？核对电梯、出口以及询问路线。把五个标识分别配到虚构站内地点，再用一句问句核实未知通道。明天换展馆布局，看文字与方向共同判断；标识练习不代替真实现场提示，遇到不确定地点应直接向现场人员询问。"
}
```
