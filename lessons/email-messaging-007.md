# 发送礼貌提醒 · Send a Polite Reminder with a Clear Request

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-007",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "发送礼貌提醒",
  "titleEnglish": "Send a Polite Reminder with a Clear Request",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "提醒未交材料时保持具体而不指责",
    "让对方能说明困难或另提时间"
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
  "markdown": "虚构工作坊节目单收集讲者介绍，双方通过消息沟通。"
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
      "id": "p",
      "name": "Pia"
    },
    {
      "id": "o",
      "name": "Omar"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "p",
      "english": "Hi Omar, a quick reminder about the short speaker introduction for our workshop programme. We haven't received yours yet, and we plan to finish the programme tomorrow afternoon.",
      "chinese": "提醒工作坊节目单短介绍，还没收到你的，明天下午要定稿。"
    },
    {
      "id": "turn-02",
      "roleId": "o",
      "english": "Thanks for the reminder. I thought the team wanted a photograph, so I was waiting for a new one.",
      "chinese": "谢谢提醒，我以为要照片，在等新照片。"
    },
    {
      "id": "turn-03",
      "roleId": "p",
      "english": "A photograph is optional. We only need two or three sentences about your work and the session topic. Could you send those by ten tomorrow morning?",
      "chinese": "照片可选，只需两三句工作与主题，明早十点前能发吗？"
    },
    {
      "id": "turn-04",
      "roleId": "o",
      "english": "Yes, I can send the text tonight. Is an informal introduction all right?",
      "chinese": "可以今晚发，介绍口吻不那么正式行吗？"
    },
    {
      "id": "turn-05",
      "roleId": "p",
      "english": "Yes, a friendly introduction is fine. If anything delays it, please let me know so we can agree on another plan.",
      "chinese": "友好即可，若耽误请说，好另定安排。"
    },
    {
      "id": "turn-06",
      "roleId": "o",
      "english": "Understood. I'll send the text tonight without waiting for the photograph.",
      "chinese": "明白，不等照片，今晚发文字。"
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
  "explanation": "a quick reminder about…提示主题，不用you forgot猜测原因。We haven't received…yet报告己方状态，不必指责。Could you send…by…?给具体可回应请求，if anything delays it邀请沟通困难。optional与only need限定必需材料，能消除误会，不能边说照片可选边因没照片拒收介绍。",
  "examples": [
    {
      "english": "A quick reminder about your short introduction.",
      "chinese": "提醒一下你的短介绍。"
    },
    {
      "english": "We haven't received the text yet.",
      "chinese": "我们还没收到文字。"
    },
    {
      "english": "If anything delays it, please let me know.",
      "chinese": "若有耽误请告诉我。"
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
  "prompt": "Omar为何还没发？",
  "choices": [
    {
      "id": "option-1",
      "text": "He decided never to speak"
    },
    {
      "id": "option-2",
      "text": "He was waiting for a photograph he thought was needed"
    },
    {
      "id": "option-3",
      "text": "Pia had already rejected his text"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Omar解释自己误以为需要照片，等新照片；Pia随后澄清可选。材料没有他拒绝演讲或文字被拒的证据，提醒不应先把延误归因态度。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪条提醒最贴合对话？",
  "choices": [
    {
      "id": "option-1",
      "text": "You forgot again, so there is no point replying"
    },
    {
      "id": "option-2",
      "text": "Send everything whenever you like; there is no programme deadline"
    },
    {
      "id": "option-3",
      "text": "Could you send two or three sentences by ten tomorrow? A photo is optional"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "具体文字长度、明早十点和照片可选同时回应误会及节目单需要。责怪无根据，无限期也会丢失明下午定稿的实际约束，不是本题安排。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Pia的提醒消息，说明尚未收到介绍、明下午节目单定稿，请明早十点前发两三句，照片可选；若时间有困难请尽早说，避免责备对方忘记。",
  "successCriteria": [
    "状态与用途明确",
    "文字截止照片可选",
    "留困难沟通入口"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Omar, a quick reminder about your speaker introduction. We haven't received it yet, and the programme will be finalised tomorrow afternoon. Could you send two or three sentences about your work and session by ten tomorrow morning? A photograph is optional. If that time is difficult, please let me know so we can agree on another plan. Thanks, Pia.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "先提醒，伙伴解释等照片，你澄清必需与可选并确认下一次行动；不把提醒演成训话。",
  "successCriteria": [
    "先事实不猜动机",
    "解具体误会",
    "确认可兑现时间"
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
  "prompt": "新情境：读书会名单周五印，尚未收到Lee对出席的回复，请周四中午前确认来不来，不需要写长评；若未能决定请说明。写友好提醒，不假定对方必来。",
  "successCriteria": [
    "出席回复不是书评",
    "周四午前周五印",
    "允许说明未能决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Lee, a quick reminder about attendance at the reading event. We haven't received your reply, and we print the list on Friday. Could you let us know by Thursday noon whether you can come? You don't need to send a book review. If you can't decide yet, please tell us so we can discuss how to record your place. Thanks.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：we haven't received比you forgot少作了什么猜测？照片在本题是否必交？核对前者不猜对方忘记原因，照片可选。明天把提醒写成主题、事实、具体动作时间、困难入口四部分。友好不等于隐藏截止，明确也不要求责备对方或编造拖延动机。"
}
```
