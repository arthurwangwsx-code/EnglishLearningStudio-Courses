# 询问当地文化习俗 · Asking About Local Expectations

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-014",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "询问当地文化习俗",
  "titleEnglish": "Asking About Local Expectations",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "在不熟悉情境中礼貌询问具体做法",
    "接受回答范围和个人选择"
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
  "markdown": "旅客访问虚构社区文化空间。对话不宣称任何真实地区或民族统一习俗，只说明该场所当日安排。"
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
      "name": "Nell"
    },
    {
      "id": "b",
      "name": "Host"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Thank you for inviting me to the community tea event. Is there anything I should know about how today's visit works?",
      "chinese": "谢谢邀请茶会。今天来访有什么需要知道的做法吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "For this room, we ask visitors to leave outdoor shoes on the rack and use the seating area. I can show you where.",
      "chinese": "这个房间请访客把外鞋放架上，在座位区活动，我可指给你。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you. If that arrangement doesn't work for someone, is there a person they can speak with?",
      "chinese": "谢谢，如果有人不适合这样安排，可以和谁聊？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes, please ask me. We can discuss the practical needs privately rather than expect everyone to explain in front of the group.",
      "chinese": "可以问我，私下谈实际需求，不要求当众解释。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "May I take photographs during the event, or should I ask first? I don't want to assume an invitation includes that permission.",
      "chinese": "活动可以拍照还是先问？不想把被邀请当成含拍照同意。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Please ask before photographing people or their work. These are today's arrangements here, not something I can claim applies to every community space.",
      "chinese": "拍人或作品前请问。这是今天本场安排，不代表所有社区空间。"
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
  "explanation": "Is there anything I should know…?开放询问具体期待，不预设“你们文化都这样”。For this room和today限定回答范围，practical needs privately保留私人协商空间。May I…?请求许可，invitation不自动等于拍照等所有权限。not something I can claim applies everywhere避免把一个场所做法泛化为地区或群体通则。",
  "examples": [
    {
      "english": "How does today's visit work?",
      "chinese": "今天来访怎样安排？"
    },
    {
      "english": "Who can I speak with about practical needs?",
      "chinese": "实际需求可与谁讨论？"
    },
    {
      "english": "May I take a photo, or should I ask each person first?",
      "chinese": "可以拍照吗，还是先问各人？"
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
  "prompt": "主持人的鞋架安排适用范围是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every place in every country"
    },
    {
      "id": "option-2",
      "text": "This room's visit arrangement"
    },
    {
      "id": "option-3",
      "text": "A universal rule from Nell's nationality"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "主持人明确for this room、today here，不代表所有场所。来访语言应理解具体范围，不能从一次经验推广成某国或某群体都如此。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "被邀请参加是否自动取得拍照许可？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, all permissions are included"
    },
    {
      "id": "option-2",
      "text": "No, ask before photographing people or their work"
    },
    {
      "id": "option-3",
      "text": "Only if someone refuses to explain private needs"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Nell主动区分邀请与拍照，主持人要求先问。私人需求是否公开与拍照许可无关，不能把参与一项活动解释成对所有附带行为的同意。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Nell写活动前询问，感谢邀请、问当日流程与具体做法、询问不适合某安排时的私下联系人，并请求拍照前许可规则，不要求对方代表整个文化回答。",
  "successCriteria": [
    "开放而具体",
    "实际需求私下",
    "拍照单独许可"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for inviting me. Could you explain how today's visit works and any arrangements for this particular room? If someone needs a different practical arrangement, who can they speak with privately? Please also let me know how to ask permission before photographing people or their work. I don't want to assume that the invitation includes that permission or that one venue's practice applies everywhere.",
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
  "prompt": "向虚构主持人提出三个不带刻板预设的问题，并在回答后复述适用范围。",
  "successCriteria": [
    "不用所有人都等概括",
    "允许私下讨论需求",
    "许可具体"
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
  "prompt": "新情境：你参加共享画室开放日，想问今日工具使用流程、不适合站立时私下向谁问、作品可否拍照。写感谢和询问，不推断所有艺术空间规则相同。",
  "successCriteria": [
    "工具流程具体",
    "实际需求联系人",
    "作品拍照另问与范围"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for welcoming me to the studio open day. How will tool use be organised today? If someone needs a seated arrangement, who can they speak with privately? Could you also explain whether visitors should ask each artist before photographing work? I understand that these are arrangements for this event, rather than rules I should assume every art space follows.",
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
  "markdown": "回忆：一个房间的安排能代表所有文化空间吗？活动邀请是否包括作品拍照许可？核对都不能自动推定。把一个带刻板印象的问句改为今天本场的具体问题。明天换画室开放日，用流程、实际需求、许可三方面提问；保留对方不代表整个群体的范围，也保留参与者不公开私人解释的选择。"
}
```
