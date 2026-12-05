# 提出有针对性的反问 · Ask a Follow-up That Reveals the Role's Priorities

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "careers-interviews-014",
  "revision": 2,
  "categoryId": "careers-interviews",
  "title": "提出有针对性的反问",
  "titleEnglish": "Ask a Follow-up That Reveals the Role's Priorities",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "根据职位信息提出有针对性的反问",
    "听取回答后追问预期成果与协作边界"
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
  "markdown": "虚构候选人问小公司项目助理角色，不提供真实雇主评价或求职成功技巧保证。"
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
      "id": "c",
      "name": "Candidate — Nora"
    },
    {
      "id": "i",
      "name": "Interviewer — Hamid"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "The role description mentions coordinating updates between design and customer service. What would be the most important thing for a new assistant to understand in the first few weeks?",
      "chinese": "职位说设计客服间协调更新，新人前几周最该懂什么？"
    },
    {
      "id": "turn-02",
      "roleId": "i",
      "english": "How each team marks the current version and who can confirm a customer-facing change. New assistants need that context before distributing updates.",
      "chinese": "各队怎么标当前版及谁能确认面客变更，转发更新前需懂。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Could you give an example of an update that needs both teams involved? I'd like to understand the handover rather than assume all messages can simply be forwarded.",
      "chinese": "举两队都参与的更新？想懂交接非默认所有消息直接转。"
    },
    {
      "id": "turn-04",
      "roleId": "i",
      "english": "If a service date changes on a customer leaflet, service confirms the date and design updates the file. The assistant tracks the agreed input and makes sure both teams refer to the same final version.",
      "chinese": "传单服务日改，客服核日设计改文件，助理跟约定输入保双方同最终版。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "How would you know the assistant is doing that well after the first month?",
      "chinese": "一月后怎样知道助理做得好？"
    },
    {
      "id": "turn-06",
      "roleId": "i",
      "english": "We'd review sample handovers for clear ownership, source and next action, and ask the teams whether they can follow them without reconstructing the conversation.",
      "chinese": "看样例交接有清人源动作，问团队能否不用重拼对话就跟。"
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
  "explanation": "The description mentions…把问题连所给岗位信息，what matters in first weeks?问近期优先。Could you give an example…?让抽象协调具体化，How would you know…?问观察标准。追问应听答案后深化而非机械题库；不同团队权限边界可问，不把转发消息误当所有协调能力。",
  "examples": [
    {
      "english": "What should a new assistant understand before distributing updates?",
      "chinese": "新人转发前需懂什么？"
    },
    {
      "english": "Could you give an example involving both teams?",
      "chinese": "给两队共同例子吗？"
    },
    {
      "english": "How would you review good handovers after the first month?",
      "chinese": "一月后如何评好交接？"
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
  "prompt": "Nora的反问为何针对岗位？",
  "choices": [
    {
      "id": "option-1",
      "text": "It refers to the stated design-service coordination task"
    },
    {
      "id": "option-2",
      "text": "It ignores the role and asks unrelated trivia"
    },
    {
      "id": "option-3",
      "text": "It assumes every message can be forwarded without checking"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "她引用职位中的跨设计客服协调，再问新人理解、具体例与做得好标准。不是无关问题，也主动澄清不能只转消息，体现听取角色任务而非背题。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "服务日期变更中谁核日期？",
  "choices": [
    {
      "id": "option-1",
      "text": "The assistant invents one alone"
    },
    {
      "id": "option-2",
      "text": "Customer service confirms the date; design updates the file"
    },
    {
      "id": "option-3",
      "text": "Nobody checks because design software opens"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Hamid明确客服核事实、设计改文件、助理跟输入同版，三方不同职责。文件能开不等日期正确，助理也未被授权凭空决定面客日期。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写三个与岗位描述相关的反问：新人先懂何上下文、两队协同具体例、一个月后好交接如何评；承接对方回答，不问无关趣闻或预设只转消息。",
  "successCriteria": [
    "引用协调任务",
    "例子深化理解",
    "预期成果观察"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The description mentions coordinating design and service updates. What context should a new assistant learn before distributing them? Could you give a recent example involving both teams, including who confirms the input and who changes the file? After the first month, how would you review whether the assistant's handovers are clear? Those answers would help me understand both daily responsibility and the result the role is meant to support.",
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
  "prompt": "伙伴扮雇主给角色描述，你根据一条任务作两层追问，最后复述对方说的职责和评价点。",
  "successCriteria": [
    "问题随答调整",
    "真正了解角色",
    "不是表演术语"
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
  "prompt": "新情境：虚构书店活动助理描述含讲者与店员协调，问新人先懂什么、举时间变更协同例、首月怎样评通知交接清楚。写针对性反问，不套设计软件话题。",
  "successCriteria": [
    "书店具体任务",
    "时间变更例",
    "首月可观察结果"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The role includes coordinating speakers and shop staff. What should a new assistant understand first about that process? Could you describe a timetable change and explain who confirms it, who tells the speakers and how staff receive the current version? At the first-month review, how would you judge whether those handovers are clear? I'd like to understand the practical priorities rather than assume coordination only means passing messages along.",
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
  "markdown": "闭书回答：针对性反问与背一串漂亮问题有什么不同？协调更新是否只转发就够？核对前者连岗位与答案继续，不一定还需上下文责任源版。明天用书店讲者协调提两层问，伙伴应能看出你从上一回答学到了什么。面谈反问是获得决策相关信息，不保证任何特定雇主因此给更高评价。"
}
```
