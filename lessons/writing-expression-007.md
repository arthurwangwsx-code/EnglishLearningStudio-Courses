# 表达一个简单建议 · Give a Simple Suggestion with a Reason

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "writing-expression-007",
  "revision": 2,
  "categoryId": "writing-expression",
  "title": "表达一个简单建议",
  "titleEnglish": "Give a Simple Suggestion with a Reason",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "提出具体可执行建议",
    "用because解释并尊重不同偏好"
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
  "markdown": "虚构成人阅读小组为新人选择起步活动。建议是语言练习，不替对方决定个人兴趣。"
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
      "name": "Ivo"
    },
    {
      "id": "b",
      "name": "June"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I want to join the reading group, but a whole novel feels too much for my first week. What could I start with?",
      "chinese": "想加入但首周整小说太多，从何开始？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "You could try the short-story session because the text is only six pages. The group discusses one story each week.",
      "chinese": "可试短篇，文本六页，每周一篇。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "That sounds manageable. I also worry about speaking in a big group, even when I've read the text carefully.",
      "chinese": "可行，也担心大组说话即使细读。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Why not bring one question in a notebook? It gives you a starting point. You can also listen during the first discussion.",
      "chinese": "何不带一个问题笔记，有起点，首次也可听。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I'll try that. I don't need to answer every question on my first visit, and I can decide later whether the group suits me.",
      "chinese": "试，不必首访全答，后判断是否合适。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Exactly. My suggestion is a small first step, not a promise that everyone will enjoy the same activity.",
      "chinese": "对，小起步，非保证人人喜同活动。"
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
  "explanation": "You could加原形与Why not加原形可温和建议，because连与问题相关的理由。建议应具体：try short session/bring one question，而不是只说be better。可补if it suits you或选择空间，别把个人偏好写成所有人必受益保证。短段先回应对方实际困难，再建议、理由和下一步，语气友善不等于含糊。",
  "examples": [
    {
      "english": "You could try a short-story session.",
      "chinese": "可试短篇活动。"
    },
    {
      "english": "Why not bring one question?",
      "chinese": "何不带一问题？"
    },
    {
      "english": "It may help because it gives you a starting point.",
      "chinese": "或有帮助，因为给起点。"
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
  "prompt": "哪建议最直接回应首周整小说太多？",
  "choices": [
    {
      "id": "option-1",
      "text": "Read several longer novels immediately"
    },
    {
      "id": "option-2",
      "text": "Try the six-page short-story session"
    },
    {
      "id": "option-3",
      "text": "Stop every kind of reading forever"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "六页短篇是与阅读量困难相关的小步骤，另两项扩大负担或极端放弃。建议的质量看是否回应具体需要，不只套could就算合适。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪句温和且结构正确？",
  "choices": [
    {
      "id": "option-1",
      "text": "You could to brings a question."
    },
    {
      "id": "option-2",
      "text": "Why not you bringing every answer?"
    },
    {
      "id": "option-3",
      "text": "You could bring one question because it gives you a starting point."
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "could后bring原形，because给与开口困难相关理由，具体可执行。to brings重复错误，另一句结构不自然且把一问题改成所有答案，偏离需要。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给阅读新人写友善建议，回应整小说太多和大组开口担心，提出短篇与带一个问题并解释。给对方尝试后选择空间，不保证人人喜欢或必须全部回答。",
  "successCriteria": [
    "两困难被回应",
    "建议理由相连",
    "语气有选择"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "You could begin with the short-story session because the text is only six pages. Why not bring one question in a notebook? It can give you a starting point when you want to speak. You don't need to answer everything on your first visit, and you can decide later whether the group suits you.",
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
  "prompt": "模拟给朋友一项建议及理由，再补一句允许其选择或调整的回应，避免指令式堆should。",
  "successCriteria": [
    "问题匹配",
    "理由具体",
    "尊重偏好"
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
  "prompt": "新情境：朋友想种植物但阳台小、经验少。建议从一小盆开始、用标签记浇水日期，说明便于观察并可再决定增加。只练建议语言，不给具体植物照护频率。",
  "successCriteria": [
    "阳台新困难",
    "小步骤可行",
    "不编通用浇水规则"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "You could start with one small pot because your balcony has limited space. Why not use a label to note the dates when you water it? That may help you observe what happens without buying many plants at once. After trying it, you can decide whether to add another pot.",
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
  "markdown": "合对话回答：could后需to吗？建议理由应与谁的困难对应？核对不需与对方具体困难。明天写一个新问题、一个小建议、一个because理由和一句选择空间。也问自己是否把可能帮助写成必然保证；建议可以明确但不替对方决定喜好。让收件人知道能尝试哪一步，比抽象说多努力更有用。"
}
```
