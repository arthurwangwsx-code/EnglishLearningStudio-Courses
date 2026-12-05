# 询问健身课程 · Asking About a Fitness Class

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-008",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "询问健身课程",
  "titleEnglish": "Asking About a Fitness Class",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "询问课程安排及具体参与形式",
    "区分初学者标签与个人适配判断"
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
  "markdown": "虚构社区课程咨询，不提供训练处方或保证活动适合所有人。个人健康适配疑问应向适当专业人员核实。"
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
      "name": "Leah"
    },
    {
      "id": "b",
      "name": "Class Coordinator"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could you tell me about the beginner movement class? I'm interested, but I want to understand the format before booking.",
      "chinese": "能介绍初学者活动课吗？想先了解形式再订。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "It meets on Mondays at six for forty-five minutes. The instructor explains activities and offers ways to ask about participation.",
      "chinese": "周一六点四十五分钟，教练说明活动与询问参与的方式。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Does 'beginner' tell me everything about the movements or pace? I don't want to assume the label means it fits my needs.",
      "chinese": "初学者标签说明所有动作节奏吗？不想假定一定适合我。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "No. I can describe the class and arrange a conversation with the instructor about the format, but I can't make an individual medical judgement.",
      "chinese": "不能。我可说明并约教练谈形式，但不能作个人医学判断。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please explain whether I can observe first, how to ask about alternatives and the booking cost before I decide.",
      "chinese": "请说明可否先旁观、如何问替代参与方式及费用，再决定。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll check those details and send them. Asking about the class doesn't register you automatically.",
      "chinese": "会查后发你，询问不会自动报名。"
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
  "explanation": "format是活动形式，pace是节奏，observe first是先旁观。beginner是课程标签，不自动等于适合每个个体。Could you explain whether…?可问不同参与方式，before I decide说明还在考虑。coordinator可解释安排，不应替个人做medical judgement。询问费用、时长与联系教练是不同核实问题，不能用“初级”一个词全部代答。",
  "examples": [
    {
      "english": "What is the format and pace of the class?",
      "chinese": "课程形式和节奏怎样？"
    },
    {
      "english": "Can I observe before deciding?",
      "chinese": "可以决定前先旁观吗？"
    },
    {
      "english": "I'm enquiring, not registering yet.",
      "chinese": "我在咨询，还未报名。"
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
  "prompt": "课程已知时间是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Monday at six for forty-five minutes"
    },
    {
      "id": "option-2",
      "text": "Every day for any duration"
    },
    {
      "id": "option-3",
      "text": "Monday at forty-five o'clock"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "周一六点开始，四十五分钟时长，不能把时长当钟点或扩大为每天。具体时段已知，但参与方式和费用还需查询。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "beginner标签能否代替个人适配核实？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, it guarantees identical suitability"
    },
    {
      "id": "option-2",
      "text": "No, format and individual needs still need relevant questions"
    },
    {
      "id": "option-3",
      "text": "It proves the class has no instructor"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Leah与协调员都明确标签不说明所有动作节奏或个体适用性。它不构成医疗判断，也不证明没有教练，需要针对实际问题询问。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Leah写咨询，复述周一六点四十五分钟，问形式节奏、能否旁观、参与替代与费用，说明未报名，不要求协调员保证医学适合性。",
  "successCriteria": [
    "时间时长",
    "具体形式参与费用问题",
    "咨询非注册非医疗保证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand the beginner class is on Monday at six and lasts forty-five minutes. Before deciding, could you explain its format and pace, whether I can observe first, how to discuss participation alternatives and the booking cost? I'm asking for class information, not an individual medical judgement, and I haven't registered yet.",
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
  "prompt": "模拟课程咨询，问两个形式问题和一个报名条件，再说清自己尚未决定。",
  "successCriteria": [
    "不依标签下结论",
    "问题可由组织者回答",
    "医学疑问另向合适专业方"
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
  "prompt": "新情境：你想上“零基础陶艺”，周四六点半一小时，需问工具操作形式、可否旁观、材料费用，未报名。写咨询，不把零基础当所有人都无需核实的保证。",
  "successCriteria": [
    "周四六点半一小时",
    "操作旁观材料问题",
    "询问未注册"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand the introductory pottery class meets on Thursday at six thirty for an hour. Could you describe how tools are used, whether observing first is possible and what the materials cost? The beginner label doesn't answer all my questions. Please send the information before I decide; this enquiry is not a registration.",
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
  "markdown": "回忆：六点与四十五分钟各是什么？问过课程是否已经报名？核对开始点与时长、只是咨询。列形式、参与、费用三类问题，再说明谁能回答。明天换陶艺课程，保留初学者标签的范围限制；本课不规定运动强度或保证个人安全适配，真实健康问题应找合适专业方，不由语言题给出结论。"
}
```
