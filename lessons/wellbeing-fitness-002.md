# 表达简单身体感受 · Saying How You Feel

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-002",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "表达简单身体感受",
  "titleEnglish": "Saying How You Feel",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单形容词描述当下感受",
    "表达休息或沟通需求而不猜原因"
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
  "markdown": "虚构同事间的感受表达，不提供诊断或治疗建议。学习者可以用虚构回答。"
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
      "name": "Mila"
    },
    {
      "id": "b",
      "name": "Rory"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "How are you feeling this morning?",
      "chinese": "今早感觉怎么样？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I feel tired, and I'm a little cold in this room.",
      "chinese": "觉得累，在这房间有点冷。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Would you like to sit somewhere else while we talk?",
      "chinese": "聊的时候想换个地方坐吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes, please. I'd like a quiet seat, but I don't want to explain personal details now.",
      "chinese": "好，想安静位置，但现在不想说私人细节。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That's okay. We can keep the conversation short.",
      "chinese": "可以，我们可以简短聊。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Thank you. I can tell you how I feel, but I don't know the reason. Please don't guess for me.",
      "chinese": "谢谢，能说感受，但不知道原因，请不要替我猜。"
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
  "explanation": "I feel后接tired、cold等感受形容词，a little表示有点，不是医学程度量表。I'd like a quiet seat提出具体环境需要，don't want to explain划分享范围。feel tired描述当下体验，不证明某种病因；I don't know the reason明确不确定。回应可先接受对方边界，再协商谈话长度，不强迫对方提供私人解释。",
  "examples": [
    {
      "english": "I feel tired this morning.",
      "chinese": "我今早觉得累。"
    },
    {
      "english": "I'm a little cold in this room.",
      "chinese": "我在这个房间有点冷。"
    },
    {
      "english": "I'd like a quiet seat, please.",
      "chinese": "我想要安静的座位。"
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
  "prompt": "Rory明确说了什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A confirmed medical cause"
    },
    {
      "id": "option-2",
      "text": "Feeling tired and a little cold"
    },
    {
      "id": "option-3",
      "text": "Being ready to discuss every private detail"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Rory报告累和有点冷，不知道原因，也不想当时细讲私人情况。感受是已表达内容，病因与全面披露都没有得到确认。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Mila怎样回应边界？",
  "choices": [
    {
      "id": "option-1",
      "text": "Insists on a diagnosis"
    },
    {
      "id": "option-2",
      "text": "Accepts a shorter conversation"
    },
    {
      "id": "option-3",
      "text": "Tells everyone Rory's imagined history"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Mila同意简短谈话，不要求私人详情，也没有代诊断或公开猜测。尊重边界与提供实际交流调整可以同时进行。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Rory身份写给同事的短消息，说今早累、房间有点冷，想安静位置并简短谈话，不愿讲私人细节且原因未知，不把感受改成病名。",
  "successCriteria": [
    "感受明确",
    "环境与谈话请求",
    "边界与原因未知"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I feel tired this morning, and I'm a little cold in this room. I'd like a quiet seat and a short conversation, please. I don't want to discuss private details now, and I don't know the reason for the feeling.",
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
  "prompt": "用虚构身份说一个当下感受和一个具体交流请求，再练习礼貌保留原因。",
  "successCriteria": [
    "I feel加形容词",
    "请求可理解",
    "不编病因"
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
  "prompt": "新情境：你在热闹活动中觉得有点紧张，想先旁观、不马上自我介绍，不想讲原因。写请求，仍然感谢邀请，不把紧张诊断为某种疾病。",
  "successCriteria": [
    "有点紧张",
    "先看不马上介绍",
    "无需私人原因"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I feel a little nervous in this busy room. Could I watch first and introduce myself later? Thank you for inviting me. I'd rather not explain personal reasons right now, but I would still like to join the activity.",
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
  "markdown": "不看对话回答：Rory知道原因吗？他必须解释私人细节才能请求安静座位吗？核对不知道、不必。用I feel说感受，用I'd like说请求，把两句功能分开。明天换活动场景练习，允许虚构人物回答；课堂不诊断感受，真实健康需要应通过合适现实支持处理，不由同伴猜测病因。"
}
```
