# 购买车票 · A Return Ticket, Please

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-003",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "购买车票",
  "titleEnglish": "A Return Ticket, Please",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "说明目的地、单程往返与人数",
    "核对适用日期和出行信息"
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
  "markdown": "在虚构地区线路售票处，Rae买当天往返票。票价与适用条件只是本题情境，不代表真实运输规则。"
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
      "name": "Rae"
    },
    {
      "id": "b",
      "name": "Clerk"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could I have a ticket to Brookfield, please?",
      "chinese": "我想买去Brookfield的票。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Single or return? And how many people are travelling?",
      "chinese": "单程还是往返？几个人？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "A return for one adult. I'm coming back this evening.",
      "chinese": "一位成人往返，今天晚上回来。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "For this local service, the same-day return is eight pounds. Is today the date you need?",
      "chinese": "这条本地线路当日往返八英镑。要今天的吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, today. Which departure should I look for?",
      "chinese": "对，今天。我应该看哪一班出发？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "The next listed service is at ten twenty. Please check the board for the current platform.",
      "chinese": "下班列的是十点二十。当前站台请看显示板。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thank you. One adult return today, eight pounds.",
      "chinese": "谢谢，今天一位成人往返八英镑。"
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
  "explanation": "single单程，return往返；for one adult说明一位成人，this evening说明回程时间需求。same-day return限定本题同日往返，不能推为任何线路都相同。departure指发车信息，platform指站台。listed service是表列班次，当前站台需另查；复述时同时核对目的地、人数、日期和票种。",
  "examples": [
    {
      "english": "A return for one adult, please.",
      "chinese": "一位成人往返。"
    },
    {
      "english": "I'm coming back this evening.",
      "chinese": "我今天晚上回来。"
    },
    {
      "english": "Where can I check the current platform?",
      "chinese": "哪里查看当前站台？"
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
  "prompt": "Rae需要什么票？",
  "choices": [
    {
      "id": "option-1",
      "text": "One adult same-day return"
    },
    {
      "id": "option-2",
      "text": "Two single tickets for two adults"
    },
    {
      "id": "option-3",
      "text": "A return for next week"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Rae说一位成人今天晚上回来，并确认今天的同日往返票。不能把return理解成两位乘客，也不能把日期推后到下周。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "站台信息应该从哪里核对？",
  "choices": [
    {
      "id": "option-1",
      "text": "An invented number from the ticket price"
    },
    {
      "id": "option-2",
      "text": "The current board"
    },
    {
      "id": "option-3",
      "text": "The word 'return' alone"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "售票员明确请她看显示板获取当前站台，未提供号码。八英镑是价格，return是票种，二者都不能转换成站台编号。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Rae一次说清购票需求，包含去Brookfield、今天一位成人往返、晚间返回，再询问当前站台查看位置。不要虚构回程具体班次或站台号码。",
  "successCriteria": [
    "目的地人数票种日期",
    "晚间返回",
    "当前站台核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I have a same-day return to Brookfield for one adult, please? I'm travelling today and coming back this evening. Where can I check the current platform for the next service?",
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
  "prompt": "演练购票，售票员问single or return后说明回程需求，再复述日期和人数。",
  "successCriteria": [
    "票种与需求一致",
    "日期人数完整",
    "不编造站台"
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
  "prompt": "新情境：你和朋友两位成人今天去Lakeview，今天不回来。写单程购票需求，并问哪里查看出发时间，不套用本地往返八英镑规则。",
  "successCriteria": [
    "两成人单程Lakeview",
    "今天不返回",
    "询问出发信息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could we have two single tickets to Lakeview for today, please? We are two adults and are not coming back today. Where can we check the next departure time before we travel?",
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
  "markdown": "不看对话回答：return表示两位乘客吗？八英镑能告诉你站台吗？核对往返与人数不同、价格不提供站台。写一次单程与一次当日往返请求，各保留人数和日期。明天换目的地角色扮演，听到条件后复述核对；真实票种、时效和站台应查看实际服务信息，本题数字仅用于英语练习。"
}
```
