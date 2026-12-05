# 询问团队工作方式 · Ask How the Team Works

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "careers-interviews-008",
  "revision": 2,
  "categoryId": "careers-interviews",
  "title": "询问团队工作方式",
  "titleEnglish": "Ask How the Team Works",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "询问团队交接沟通及任务安排方式",
    "从对方回答中追问具体实例"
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
  "markdown": "虚构候选人了解小公司服务团队日常，不假设某一种方式适合所有团队。"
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
      "name": "Candidate — Eva"
    },
    {
      "id": "i",
      "name": "Interviewer — Malik"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Could you tell me how the service team organises daily work? I'm interested in how people know which tasks need attention.",
      "chinese": "服务队日常怎么组织，大家如何知道该关注任务？"
    },
    {
      "id": "turn-02",
      "roleId": "i",
      "english": "We have a short morning check-in, then keep a shared task list. Urgent customer issues are assigned by the shift lead.",
      "chinese": "早短会后共享任务表，急客户问题班负责人分。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "How do you hand work over when the next shift starts? For example, what happens to a request that isn't resolved yet?",
      "chinese": "换班如何交，没解决请求怎么办？"
    },
    {
      "id": "turn-04",
      "roleId": "i",
      "english": "The current owner writes the latest facts and next action in the case note, and the lead names the next owner. We don't just leave a message saying still in progress.",
      "chinese": "现负责人案记最新事实下动作，班长点下一人，不只留仍处理中。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "That helps me understand the role. How does a new team member learn that handover process?",
      "chinese": "了解了，新人怎样学交接？"
    },
    {
      "id": "turn-06",
      "roleId": "i",
      "english": "They practise with a colleague using sample cases before handling a shift independently.",
      "chinese": "和同事用样例练再独立。"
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
  "explanation": "Could you tell me how…?嵌入句陈述语序，How do you…?直接问组织动作。For example…用未解决请求追问比泛问团队好吗更具体。what happens to…?问流程，new member learns…问支持。反问是了解真实工作方式，不用为显懂而先假设所有团队都该每日同样开会。",
  "examples": [
    {
      "english": "How does the team organise daily work?",
      "chinese": "团队如何组织日常？"
    },
    {
      "english": "What happens to an unresolved request at handover?",
      "chinese": "交接未解决请求怎么办？"
    },
    {
      "english": "How do new members learn the process?",
      "chinese": "新人怎样学流程？"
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
  "prompt": "谁分派紧急客户事项？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every visitor independently"
    },
    {
      "id": "option-2",
      "text": "The shift lead"
    },
    {
      "id": "option-3",
      "text": "An unnamed person who never receives updates"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Malik说急客户问题由班负责人分，日常表与早会提供其他任务信息。不能因共享清单就推人人随意派急单，回答已给具体角色。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Eva的具体追问有什么作用？",
  "choices": [
    {
      "id": "option-1",
      "text": "It reveals how an unresolved request passes to the next shift"
    },
    {
      "id": "option-2",
      "text": "It guarantees every team uses exactly this process"
    },
    {
      "id": "option-3",
      "text": "It replaces the need to listen to the answer"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "以未决请求为例让交接实际行为可见，随后再问新人如何学。它只了解本团队，不建立普遍规则，也不能提出好问题后不听答案就算完成沟通。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写候选人的三个针对性问题，问日常如何安排、未解决请求换班如何交、怎样支持新人学；各有真实工作对象，不只问氛围好不好或预设必须采用某流程。",
  "successCriteria": [
    "日常安排具体",
    "未决交接例子",
    "新人支持问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "How does the team organise daily tasks and decide which customer issues are urgent? At a shift change, what happens to an unresolved request, and who owns the next action? I would also like to know how a new member learns that process before working independently. These details would help me understand the role's everyday responsibilities.",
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
  "prompt": "伙伴扮面谈者给部分答案，你根据答案追问一个具体例子，不机械背完问题清单。",
  "successCriteria": [
    "听答再追问",
    "问题相关",
    "不假设普遍最佳"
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
  "prompt": "新情境：了解小设计团队，问谁定每周优先、客户意见怎么交给下一设计者、新人如何了解当前项目。写三问，不用服务队换班措辞代替实际设计任务。",
  "successCriteria": [
    "每周优先角色",
    "客户意见交接",
    "新人项目上下文"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Who agrees the design team's priorities each week? When a customer sends comments, how are the current version and next action passed to another designer? I would also like to know how new members learn the context of an ongoing project. A small example of that handover would help me understand how the team works in practice.",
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
  "markdown": "闭书回答：问团队好不好与问未决交接有何信息差别？提出问题后为何要据答案再追问？核对后者给具体工作方式，追问让未清点可见。明天换设计队问优先意见交接和新人支持。面谈反问是相互了解，问题应能影响你对岗位的理解，不是只为展示背得出漂亮问题。"
}
```
