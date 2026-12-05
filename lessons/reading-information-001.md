# 读懂个人资料卡 · Find Facts on a Profile Card

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-001",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "读懂个人资料卡",
  "titleEnglish": "Find Facts on a Profile Card",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "定位资料卡里的姓名角色与时间",
    "区分明示信息和未提供的私人细节"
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
  "markdown": "虚构社区中心志愿者资料卡，不含真实个人联系方式。先用字段查找信息，再核短文。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Meet Our Saturday Host\n\nName: Eva Lin. Role: Saturday welcome host. Place: Oak Community Centre, Room Three. Time: Saturdays, nine to twelve. Eva helps new visitors find their activity rooms. She speaks English and Mandarin. Her favourite activity is the monthly book club. Please ask at the main desk if you need help on another day. The card does not give Eva's home address or private phone number.\n\nEva Lin是周六接待员，在橡树社区中心三号室，周六九到十二点。她帮新人找活动室，会英语和普通话，喜欢每月读书会。其他日子请问总台。卡上没她住址私人电话。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/reading-information-001.png",
  "alt": "虚构志愿者卡：Eva Lin，周六接待，三号室，周六九至十二点，英语与普通话。无住址或私人电话。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "资料卡用field字段压缩事实，先按问题找Name/Role/Time再读对应值，比逐词从头译更快。Saturdays复数表示固定周六，nine to twelve给时段。speaks English只说明语言能力，不等于出生地或国籍。读不到的信息回答not given，不按姓名或语言猜私人住址；信息查找也要保留字段与值的关系。",
  "examples": [
    {
      "english": "Her role is Saturday welcome host.",
      "chinese": "她的角色是周六接待员。"
    },
    {
      "english": "She is there from nine to twelve.",
      "chinese": "她九到十二点在那里。"
    },
    {
      "english": "Her home address is not given.",
      "chinese": "未提供她的住址。"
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
  "prompt": "想找Eva的接待时段，最直接看哪个字段？",
  "choices": [
    {
      "id": "option-1",
      "text": "Favourite activity"
    },
    {
      "id": "option-2",
      "text": "Time"
    },
    {
      "id": "option-3",
      "text": "Name"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "问题问何时接待，应定位Time而非姓名或喜好。本卡时段为周六九至十二，字段和数值要一起读，不能只因出现book club就答每月。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "卡片提供了哪项？",
  "choices": [
    {
      "id": "option-1",
      "text": "Eva's private phone number"
    },
    {
      "id": "option-2",
      "text": "Eva's nationality"
    },
    {
      "id": "option-3",
      "text": "The languages Eva speaks"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "正文明确英语与普通话，未给私人电话或国籍。会某种语言不能推出国籍，读资料卡应区分可直接定位的信息和读者额外猜测。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给第一次来中心的朋友写简短说明，含Eva角色、房间、日期时段及其他日子问谁。只用资料卡事实，不补她的私人电话或住址。",
  "successCriteria": [
    "字段信息准确",
    "时间地点完整",
    "不补未给资料"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Eva Lin is the Saturday welcome host in Room Three at Oak Community Centre. She helps visitors from nine to twelve on Saturdays. If you visit on another day, ask at the main desk. Her private contact details aren't on the card.",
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
  "prompt": "看卡回答谁、在哪、何时三个问题，然后说一项卡上没提供的信息。",
  "successCriteria": [
    "定位字段正确",
    "答句完整",
    "未知不猜"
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
  "prompt": "新情境：资料卡写Leo Park、周二电脑帮助员、二号室、十四到十六点，会英语西班牙语。给朋友写何时找他与地点，并说明不能由语言判断国籍。",
  "successCriteria": [
    "新卡字段不混",
    "时段准确",
    "国籍不推测"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Leo Park gives computer help in Room Two on Tuesdays from two to four. He speaks English and Spanish, but the card doesn't state his nationality. Use the time and room fields to plan your visit instead of guessing personal details.",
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
  "markdown": "关卡回答：查时段看哪个字段？会普通话能推出国籍吗？核对Time与不能。明天给虚构人物写五字段卡，再只按问题定位对应值。也问自己卡没给电话时能否猜一个；不能，回答未提供。查找不是记住全部词，而是让问题、字段、事实正确对应，并把没有证据的私人推断留在答案之外。"
}
```
