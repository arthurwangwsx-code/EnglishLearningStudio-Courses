# 介绍参会人 · Introducing People Around the Table

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-002",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "介绍参会人",
  "titleEnglish": "Introducing People Around the Table",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "介绍参会者与本次参与目的",
    "正确转接话轮并使用姓名"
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
  "markdown": "三位虚构同事首次见面。只使用合成姓名与岗位，不需要真实参会名单。"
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
      "name": "Em"
    },
    {
      "id": "b",
      "name": "Davi"
    },
    {
      "id": "c",
      "name": "Lena"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Before we begin, this is Lena from the writing team. She is joining our visitor-guide meeting today.",
      "chinese": "开始前介绍写作组Lena，今天参加访客指南会。"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "Hello, everyone. I write the short instructions for visitors. I'm here to understand your questions.",
      "chinese": "大家好，写访客短指引，来了解问题。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Davi, could you introduce yourself?",
      "chinese": "Davi请自我介绍？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I'm Davi from support. I collect visitor questions and help the team see what is unclear.",
      "chinese": "我是支持组Davi，收访客问题，帮找不清处。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Nice to meet you, Davi. We can use your questions when we write the guide.",
      "chinese": "很高兴认识，可用你的问题写指南。"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "Great. I will keep today's discussion on time. Now everyone knows who is here and why.",
      "chinese": "好，我负责控时，现在大家知谁来为何来。"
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
  "explanation": "This is…from…介绍别人，I'm…from…介绍自己。I'm here to…说明本次目的，日常岗位与这次参与原因可以分开。could you introduce yourself邀请接话，Nice to meet you回应。三角色时使用姓名避免you不清，不需要替他人补未经说明的权力；Em控时并不由此获得所有任务决定权。",
  "examples": [
    {
      "english": "This is Lena from the writing team.",
      "chinese": "这位是写作组Lena。"
    },
    {
      "english": "I'm here to understand your questions.",
      "chinese": "来了解你们的问题。"
    },
    {
      "english": "Davi, could you introduce yourself?",
      "chinese": "Davi请介绍自己？"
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
  "prompt": "Lena为什么参加这次会？",
  "choices": [
    {
      "id": "option-1",
      "text": "To understand visitor questions for her writing"
    },
    {
      "id": "option-2",
      "text": "To approve every team budget"
    },
    {
      "id": "option-3",
      "text": "To replace all support staff"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Lena写短指引，来了解问题以用于指南。材料没有预算批准或替换人员，介绍参会者时要保留明确岗位与当次目的，不扩展权力。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Em最后说负责什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Keeping the discussion on time"
    },
    {
      "id": "option-2",
      "text": "Writing every visitor question alone"
    },
    {
      "id": "option-3",
      "text": "Being the only person who may speak"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Em说明控时职责，并且已邀请另外两人介绍发言。主持并不等于独占话轮或包办其他人的任务，角色信息需按文本理解。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "你是Em，写开场介绍两位参会者，Lena写指引来了解问题、Davi支持组收问题，你控时。邀请Lena先说，不加入真实姓名或未给职权。",
  "successCriteria": [
    "两人岗位目的",
    "主持控时",
    "明确交话轮"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Welcome. Lena from the writing team is here to understand visitor questions for the guide. Davi from support collects those questions and identifies unclear points. I will keep our discussion on time. Lena, could you introduce yourself first? Then Davi can speak.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "一人演三角或三人分别练介绍，使用姓名交接话轮而不是只说you。",
  "successCriteria": [
    "姓名角色不混",
    "参与目的具体",
    "轮次有邀请"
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
  "prompt": "新情境：社区展览会，Jo负责场地、Mira写展签来了解房间安排，你负责记录，先请Jo介绍。写开场，不沿用访客指南岗位。",
  "successCriteria": [
    "Jo场地Mira展签目的",
    "本人记录",
    "请Jo先讲"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "This is Jo, who arranges the venue. Mira writes the exhibition labels and is here to understand the room plan. I will take notes today. Jo, could you introduce yourself and tell us about the space first? Then Mira can ask her questions.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上对话回答：from说明团队还是本次目的？Lena和Davi各做什么？核对团队，写指引与收问题。用I'm here to补目的，再用姓名邀请另一人。明天换展览会议，区分岗位、此次目的与主持任务；介绍清楚不需要真实名单，也不要把主持控时误当成所有决定都由他一人作出。"
}
```
