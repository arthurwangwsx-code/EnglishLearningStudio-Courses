# 处理错过末班车任务 · After Missing the Last Listed Bus

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-015",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "处理错过末班车任务",
  "titleEnglish": "After Missing the Last Listed Bus",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "在原计划失效后按当前信息筛选备选",
    "区分旧广告、现有信息与确认安排"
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
  "markdown": "虚构晚间出行任务，给定地点与服务均为故事数据。它不是现实紧急求助或人身安全处置指南。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Check what is available now\n\nAt ten twenty, a notice at the community venue says the last listed bus left at ten ten. The reception desk is staffed until eleven. A poster advertises a later shuttle, but the poster is dated last month and the receptionist says its current operation has not been confirmed. A taxi booking desk can check availability and quote a price, but no vehicle is booked yet. Lee needs to tell a friend that the original bus plan has failed, ask reception about current options, and confirm a meeting point before accepting any booking. He does not assume the old poster is a live timetable or tell his friend that a taxi is on the way merely because he has asked about one. He keeps the next update tied to an actual confirmation, rather than inventing an arrival time.\n\n十点二十，场馆通知末班列出的公交十点十分已走。前台有人到十一点，旧海报说有晚接驳，但日期上月、当前未确认。接车服务柜台可查车辆与报价，尚未订车。Lee应告诉朋友原公交计划失败，问当前选项，接受预约前确认会面点，不把旧海报当实时、不把询问当车已来，有确认再更新。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/city-transport-015.png",
  "alt": "十点二十备选表：末班列车十点十分已走；前台服务到十一点；接驳旧海报当前未确认；接车柜台可查车辆报价但尚未预约。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "missed the last listed bus说明错过本题列出的末班，不能推断所有交通都不存在。dated last month指信息日期，不证明当前运行；current operation unconfirmed需要再查。has asked about与has booked不同，on the way需要实际确认。出行更新可说I'm checking alternatives，再在确认后说具体安排，避免用猜测安抚朋友。",
  "examples": [
    {
      "english": "I've missed the last listed bus.",
      "chinese": "我错过列出的末班公交。"
    },
    {
      "english": "The poster may be out of date; I'll check.",
      "chinese": "海报可能过期，我会核实。"
    },
    {
      "english": "I've asked about a taxi, but it isn't booked yet.",
      "chinese": "我已询问接车，但尚未订好。"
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
  "prompt": "旧接驳海报能否证明现在仍有车？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, any poster is a live timetable"
    },
    {
      "id": "option-2",
      "text": "No, current operation is unconfirmed"
    },
    {
      "id": "option-3",
      "text": "It proves every taxi is unavailable"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "海报日期是上个月，前台明确当前运行未确认，只能进一步询问。过期可能不等于确定停运，更不涉及所有其他交通；状态必须保持未知。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪条给朋友的更新准确？",
  "choices": [
    {
      "id": "option-1",
      "text": "A taxi is definitely on its way already"
    },
    {
      "id": "option-2",
      "text": "The original bus was missed, and I'm checking current alternatives"
    },
    {
      "id": "option-3",
      "text": "I will arrive at an invented exact time"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "已知是错过原公交、正在查备选，车辆还未预约，也没有到达时间。消息应陈述实际进度，而不是把询问提前写成已派车。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Lee写给朋友的更新，说明十点十分末班已错过、前台到十一点、旧接驳待核实和接车尚未订，请等确认后下一次更新，不编造抵达时间。",
  "successCriteria": [
    "原计划失效事实",
    "备选状态与前台时段",
    "确认后更新"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've missed the last listed bus, which left at ten ten. Reception is staffed until eleven, so I'm asking about current alternatives. The shuttle poster is from last month and hasn't been confirmed, and I've only asked the taxi desk to check availability and price. No booking is accepted yet. I'll update you once I have a confirmed arrangement and meeting point.",
  "minimumWords": 50,
  "maximumWords": 110
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表说明每个信息的时效和状态，再提出两个能使下一步明确的问题。",
  "successCriteria": [
    "旧信息不当实时",
    "询问非预订",
    "不承诺未知到达"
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
  "prompt": "新情境：活动材料末班取件车四点已走，现四点十五，仓库柜台五点下班；旧海报有晚取件但未查，另一服务可报价未预约。写给团队当前情况和核实步骤，不把人出行情境机械照搬。",
  "successCriteria": [
    "四点已走现时和柜台截止",
    "旧信息与新报价状态",
    "确认后再报交付"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The last listed collection left at four, and it is now four fifteen. The warehouse desk is open until five, so I'll ask about current options there. The late-collection poster may be outdated, and another service has only offered to check a quote, not accepted a booking. I'll confirm availability, the collection point and price before reporting a new delivery plan to the team.",
  "minimumWords": 50,
  "maximumWords": 110
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上表回答：旧海报过期是否一定代表停运？问过接车是否等于车已在路上？核对都是不同状态，需当前确认。给每条信息标“已知、未知、旧记录、已接受”中的适当状态。明天用材料取件场景核对截止、联系人与预约，更新只依据确认事实；真实紧急或安全问题应另用适当现实帮助，本题只训练信息与语言判断。"
}
```
