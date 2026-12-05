# 完成基础听辨任务 · Complete a Basic Listening Confirmation

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-005",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "完成基础听辨任务",
  "titleEnglish": "Complete a Basic Listening Confirmation",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "整合房间字母、时间与人数听辨",
    "复述关键细节并针对不清处请求重说"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "pronunciation",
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
  "markdown": "第一次播放时暂不看台词，记录三个关键信息；再核对并练确认。文本可回看，不能把看答案当已完成独立听辨。"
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
      "id": "h",
      "name": "Host — Eve"
    },
    {
      "id": "g",
      "name": "Guest — Kai"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "h",
      "english": "The small meeting is in Room D at two thirty. We expect fifteen people.",
      "chinese": "D室两点半，十五人。"
    },
    {
      "id": "turn-02",
      "roleId": "g",
      "english": "Could you repeat the room letter and the number of people? I heard the time, but not those two details clearly.",
      "chinese": "房间字母人数再说？时间听清，那两项没清。"
    },
    {
      "id": "turn-03",
      "roleId": "h",
      "english": "Room D, the letter D. Fifteen people: one, five.",
      "chinese": "D字母，十五一五。"
    },
    {
      "id": "turn-04",
      "roleId": "g",
      "english": "Thank you. So it's D, not B, and fifteen, not fifty. The time is two thirty.",
      "chinese": "D非B，十五非五十，时间两点半。"
    },
    {
      "id": "turn-05",
      "roleId": "h",
      "english": "That's correct. Please give me the whole message once more so we can check it together.",
      "chinese": "对，再整体复述共核。"
    },
    {
      "id": "turn-06",
      "roleId": "g",
      "english": "Room D at two thirty for fifteen people. I've checked the unclear parts rather than change the details I already heard.",
      "chinese": "D两点半十五人，核未清没乱改已清。"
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
  "explanation": "Could you repeat the room letter and number?聚焦未清项，I heard the time but…说明已掌握部分，不必每次全部从头。D not B/fifteen not fifty排近音，whole message once more将三细节重新组合。听辨可用暂不看文本和回看核对两阶段，后者是学习反馈不是独立听力表现的证据；录音回听不冒称声学评分。",
  "examples": [
    {
      "english": "Could you repeat the room letter and number of people?",
      "chinese": "房间字母人数再说？"
    },
    {
      "english": "Fifteen, one five, not fifty.",
      "chinese": "十五一五，非五十。"
    },
    {
      "english": "Room D at two thirty for fifteen people.",
      "chinese": "D室两点半十五人。"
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
  "prompt": "最后确认的三个细节是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Room B, three thirty, fifty people"
    },
    {
      "id": "option-2",
      "text": "Room D, two thirty, fifteen people"
    },
    {
      "id": "option-3",
      "text": "Room D, five thirty, thirty people"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "结尾整体读回D、两点半、十五，前面也逐位一五。做综合听辨要合三字段，不能只一项正确就把另一近音或时间放进最终消息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Kai的澄清方式有什么优点？",
  "choices": [
    {
      "id": "option-1",
      "text": "It asks specifically for unclear parts and then checks the whole message"
    },
    {
      "id": "option-2",
      "text": "It pretends every detail was already understood"
    },
    {
      "id": "option-3",
      "text": "It changes the time even though that part was clear"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "他说时间清楚，只问字母人数后整体核，避免重复负担及乱改已知。承认未听清能支持准确行动，比假装全懂或凭猜改其他字段更有效。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写完整确认消息，D室两点半十五一五非五十，说明你已就字母人数追问而时间原已清。自然完整小段，不只列三个答案。",
  "successCriteria": [
    "三个字段准确",
    "近音澄清具体",
    "已知不乱改"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've confirmed the meeting is in Room D at two thirty for fifteen people, one five, not fifty. The time was clear, so I asked specifically about the letter and headcount, then read the whole message back to check it.",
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
  "prompt": "先不看台词听后口头报三项，再回看改错并录一段整体确认。听不清时练有针对性的重说请求，而非一律猜。",
  "successCriteria": [
    "先听后核分阶段",
    "细节完整",
    "澄清可帮助行动"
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
  "prompt": "新情境：会议B室十点半十四人一四，你时间已清但怕字母与人数误听。写确认，B非D、十四非四十，并说明问哪两项，不复用原D两点半十五。",
  "successCriteria": [
    "B十点半十四",
    "一四非四十",
    "针对未清请求"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The meeting is in Room B at ten thirty for fourteen people, one four, not forty. I heard the time clearly but checked the room letter and headcount. Thank you for confirming B rather than D; I'll pass on the complete corrected details.",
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
  "markdown": "闭书回答：本例时间已清还须随便改吗？看台词后答对是否同独立听对？核对不应改，不同阶段。明天换B十点半十四先听记三字段，未清具体问，再回看和录整体确认。听辨目标是可靠理解与复述，不是为了少问一句保持假流畅，也不把文字识别输出当真正发音质量评分。"
}
```
