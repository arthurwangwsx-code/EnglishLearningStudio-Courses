# 识别模糊承诺 · Clarify a Promise That Sounds Strong but Means Little

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-018",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "识别模糊承诺",
  "titleEnglish": "Clarify a Promise That Sounds Strong but Means Little",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "把优先尽快等模糊用语转成可核具体问题",
    "区分首次回应、解决方案与完成结果"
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
  "markdown": "虚构公司活动服务支持报价，问服务含义，不判断真实合同效力。"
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
      "id": "b",
      "name": "Buyer — Ada"
    },
    {
      "id": "s",
      "name": "Supplier — Ravi"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "b",
      "english": "Your offer mentions priority support and a quick response if anything goes wrong. Could you explain what those phrases mean in practical terms for our evening event?",
      "chinese": "报价说优先支持出错快回，晚间活动具体怎么理解？"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "It means we put your request ahead of standard enquiries during our staffed hours. It doesn't mean every problem can be solved immediately.",
      "chinese": "有人值班时排标准询问前，不等于每问题立即解。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "Then we need to know the staffed hours, the contact route and what counts as a response. Is it acknowledgement, a person reviewing the issue or a confirmed solution?",
      "chinese": "需知值班时间联系路，回应指收件、人看问题还是确认方案？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "The initial response is an acknowledgement and a named contact. After reviewing the details, that person explains the next action and expected update time. Our normal staffed hours end at six.",
      "chinese": "首次回是确认收到及指定人，查细节后说下动作更新时间，常规值班到六。"
    },
    {
      "id": "turn-05",
      "roleId": "b",
      "english": "Our event begins at seven, so the phrase priority alone doesn't establish support during the event. Is any evening arrangement actually available, and what would it include?",
      "chinese": "活动七点开，优先不证活动期有人；真有晚间安排吗，含什么？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "That needs a separate check. I'll reply with any available hours and scope rather than leave you with the impression that quick means guaranteed resolution whenever you call.",
      "chinese": "另查，回可用时范围，不让你误以快就是任时来电必解决。"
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
  "explanation": "what counts as a response?问定义，acknowledgement/review/solution三个结果不同。during staffed hours保留时间范围，priority相对排队位置不自含全天解决。actually available问真实能力，separate check不许先假设有晚间。澄清模糊承诺应关注会影响本用途的含义，不把所有宣传用语自动判断成欺诈或法律保证。",
  "examples": [
    {
      "english": "Does response mean acknowledgement or a reviewed solution?",
      "chinese": "回应是收件还是已评方案？"
    },
    {
      "english": "Priority during staffed hours doesn't establish evening coverage.",
      "chinese": "值班时优先不证晚间覆盖。"
    },
    {
      "english": "Please state the hours, contact route and expected next action.",
      "chinese": "请明时间联系路及预期动作。"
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
  "prompt": "本报价首次回应包括什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guaranteed instant resolution at any hour"
    },
    {
      "id": "option-2",
      "text": "Acknowledgement and a named contact"
    },
    {
      "id": "option-3",
      "text": "All evening support already confirmed"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ravi将首次回应定义为收件及联系人，后看问题再给动作更新时间。优先和快速均不自动指全天即时解决，七点活动在六点常规值班后仍需查覆盖。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么七点开场需要额外核？",
  "choices": [
    {
      "id": "option-1",
      "text": "Because priority always means nobody works"
    },
    {
      "id": "option-2",
      "text": "Because all words in a quote are legally identical"
    },
    {
      "id": "option-3",
      "text": "Because regular staffing ends at six and evening scope isn't confirmed"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "时段与用途有明确缺口，需真晚间安排及范围。不是所有优先都等于无服务，也不能在语言课擅自把不同用词判为同一法律效果。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写澄清请求，说明优先快回需定义首次回应结果、值班时联系路，活动七点但常规六点止，请核晚间真可用范围，不将快回写成任时保证解决。",
  "successCriteria": [
    "模糊词转具体",
    "回应解决区分",
    "活动时段缺口"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you define priority support for our event: staffed hours, contact route and what the first response contains? I understand it means acknowledgement and a named contact, not immediate resolution. Our event starts at seven, after normal staffing ends at six, so please check whether evening coverage is genuinely available and state its scope. We shouldn't treat quick response as a guarantee that any problem will be solved whenever we call.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "伙伴用没问题很快解决回答，你追问回应定义、时段和下一动作，让其给实用信息而非继续更强形容词。",
  "successCriteria": [
    "具体问题可答",
    "不自动控诉",
    "用途时间相关"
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
  "prompt": "新情境：打印报价说next-day service但不清从收稿还是核稿起、指初答还是成品、是否工作日。写澄清，需周五上午使用，问可承诺何结果与截止，不断言next-day一定周历日交付。",
  "successCriteria": [
    "起点结果日历定义",
    "周五用途",
    "询明非自判承诺"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you clarify next-day service: when does the period start, does day mean a working day, and is the result an acknowledgement, a checked proof or finished copies? We need usable material by Friday morning. Please confirm which result and deadline you can actually offer for our file. I don't want to assume the phrase guarantees calendar-day delivery of finished copies before the starting point and service scope are defined.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：回应是否天然等于解决？优先是否天然包含晚间？核对不等，不自含。明天用next-day问起点、日类型、具体结果及你需要的截止。识别模糊承诺不是把每个词都法律化争辩，而是让双方对本次用途所需的服务行为和时间有可检查的共同理解。"
}
```
