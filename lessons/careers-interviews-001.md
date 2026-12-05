# 介绍教育与工作 · Introduce Your Education and Current Work

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "careers-interviews-001",
  "revision": 2,
  "categoryId": "careers-interviews",
  "title": "介绍教育与工作",
  "titleEnglish": "Introduce Your Education and Current Work",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单过去与现在介绍学习及工作",
    "在简短回答中连接背景与当前角色"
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
  "markdown": "虚构候选人Rina面谈，经历只是练习角色。个人改写可用真实或明确虚构信息。"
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
      "id": "i",
      "name": "Interviewer — Jo"
    },
    {
      "id": "c",
      "name": "Candidate — Rina"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "i",
      "english": "Could you tell me a little about your education and work?",
      "chinese": "说点教育与工作背景？"
    },
    {
      "id": "turn-02",
      "roleId": "c",
      "english": "I studied business at college. Now I work as an assistant in a small office.",
      "chinese": "学院学商务，现在小办公室助理。"
    },
    {
      "id": "turn-03",
      "roleId": "i",
      "english": "What do you do there?",
      "chinese": "在那里做什么？"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "I answer messages, keep the meeting list and help visitors find the right room.",
      "chinese": "回消息、维护会议表、帮访客找房。"
    },
    {
      "id": "turn-05",
      "roleId": "i",
      "english": "How long have you worked with that team?",
      "chinese": "和团队多久？"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "For one year. I enjoy helping people and keeping information clear.",
      "chinese": "一年，喜欢帮人让信息清楚。"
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
  "explanation": "I studied…说已发生学习，Now I work as…说当前角色，work as后接职业。I answer/keep/help列日常，for one year说明持续时长而不是毕业年份。介绍可以短而连贯，先背景后现在具体做什么；范例人物经历不能不加区别当作使用者自己的履历。",
  "examples": [
    {
      "english": "I studied business at college.",
      "chinese": "学院学商务。"
    },
    {
      "english": "Now I work as an office assistant.",
      "chinese": "现在办公室助理。"
    },
    {
      "english": "I help visitors find the right room.",
      "chinese": "帮访客找对房间。"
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
  "prompt": "Rina目前角色是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A college building"
    },
    {
      "id": "option-2",
      "text": "An assistant in a small office"
    },
    {
      "id": "option-3",
      "text": "The interviewer named Jo"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Rina用Now I work as说明当前助理角色，college属于过去学习背景，Jo是面谈者。理解自介要按时间和说话角色区分，不把机构当职位。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "for one year说什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Time working with the current team"
    },
    {
      "id": "option-2",
      "text": "The year she was born"
    },
    {
      "id": "option-3",
      "text": "A promise to leave tomorrow"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "问题问与团队多久，回答for one year是持续一年。没有出生年份或离职安排，for接时长和具体日历年份概念不同，不能扩写未给事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以虚构Rina写背景介绍，含学院商务、现办公室助理一年、回消息会议表帮访客、喜欢帮人理清信息。若改成自己故事保持真实或标明角色。",
  "successCriteria": [
    "学习过去工作现在",
    "一年时长",
    "具体日常非空职位"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I studied business at college, and now I work as an office assistant. I've been with the team for one year. I answer messages, keep the meeting list and help visitors. I enjoy helping people find clear information.",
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
  "prompt": "扮Rina做四十秒介绍，同伴追问现在做什么和多久，不需要说不愿分享的个人信息。",
  "successCriteria": [
    "时间清楚",
    "角色具体",
    "自然回答追问"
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
  "prompt": "新情境：虚构Alex学艺术，现书店助理两年，整理书架回顾客问题，喜欢介绍故事。写自介，不沿用商务办公室一年，也别将虚构经历当自己。",
  "successCriteria": [
    "艺术与书店背景",
    "两年职责",
    "兴趣连具体任务"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I studied art, and now I work as a bookshop assistant. I've been with the shop for two years. I organise the shelves and answer customers' questions. I enjoy talking about stories and helping people find a book.",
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
  "markdown": "闭书回答：studied与now work分别指哪段时间？for one year是否给出生年份？核对过去学习与现工作，不是。明天换Alex背景做介绍，再让同伴问职责。使用范例练语言时可扮角色，改个人版本则用真实且愿分享的信息，别把清楚表达误当需要编更漂亮学历经历。"
}
```
