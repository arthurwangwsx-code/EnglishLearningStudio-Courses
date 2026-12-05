# 表达压力与支持需求 · Saying What Support Would Help

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-014",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "表达压力与支持需求",
  "titleEnglish": "Saying What Support Would Help",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "表达压力体验和具体支持需求",
    "区分倾听、实际协助与专业角色"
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
  "markdown": "虚构同事讨论工作负担，只练习支持沟通，不诊断心理状态或提供治疗。无需分享真实私事。"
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
      "name": "Nico"
    },
    {
      "id": "b",
      "name": "Asha"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "I feel overwhelmed by the number of tasks this week. Could we talk privately for a few minutes?",
      "chinese": "本周任务多得让我不知所措，能私下聊几分钟吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Of course. Would you like me to listen, or would practical help with the task list be more useful?",
      "chinese": "当然，想我倾听，还是帮理任务清单更有用？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I'd appreciate both, but please don't try to label what's happening to me. I want to explain the workload first.",
      "chinese": "两者都感激，但别给我的情况贴标签，我先说明工作量。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Understood. I can listen and help make the deadlines visible. I can't make a clinical judgement, and I won't share this with others without discussing that with you.",
      "chinese": "明白，可听并理截止日，但不能临床判断，也不会没商量就转告别人。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Could you help me prepare questions for our manager about priorities? I don't need you to promise the deadlines will change.",
      "chinese": "能帮准备问经理优先级的问题吗？不用保证截止会改。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. We can list what is due, what conflicts and what decision the manager needs to make. You can choose how much personal detail to include.",
      "chinese": "可以，列截止、冲突与经理需决定什么，你选分享多少私人情况。"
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
  "explanation": "feel overwhelmed表达主观压力，不是诊断名称。Would you like me to listen or…?先问支持类型，I'd appreciate…表感谢与需求。help prepare questions是可做协助，promise deadlines will change超出同伴决定权。priorities、conflicts、due dates把具体工作问题讲清；选择私人细节范围与提出支持请求可以并存，不需要先贴医学标签。",
  "examples": [
    {
      "english": "Would listening or practical help be more useful?",
      "chinese": "倾听还是实际帮助更有用？"
    },
    {
      "english": "Could you help me ask about priorities?",
      "chinese": "能帮我准备优先级问题吗？"
    },
    {
      "english": "I can't promise a decision that belongs to the manager.",
      "chinese": "不能保证由经理作出的决定。"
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
  "prompt": "Nico实际请求什么帮助？",
  "choices": [
    {
      "id": "option-1",
      "text": "Asha should diagnose a condition"
    },
    {
      "id": "option-2",
      "text": "Listening and preparation of workload-priority questions"
    },
    {
      "id": "option-3",
      "text": "A guaranteed change to every deadline"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Nico想倾听与任务优先级问题准备，明确不要贴标签或保证改截止。同伴可支持沟通，但不能替经理决定或作临床判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项尊重分享边界？",
  "choices": [
    {
      "id": "option-1",
      "text": "Let Nico choose personal detail and discuss any sharing"
    },
    {
      "id": "option-2",
      "text": "Tell the entire team an imagined diagnosis"
    },
    {
      "id": "option-3",
      "text": "Require full private history before listening"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Asha表示先商量再转告，Nico可决定私人细节范围。倾听与理任务不要求先公开全部经历，更不能把猜测标签传给团队。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Nico写给同事的支持请求，表达本周负担、私下短谈、先听后帮列截止和优先级问题、不要保证改期限或代诊断，保留私人信息选择。",
  "successCriteria": [
    "体验与请求具体",
    "可做帮助与权限分开",
    "隐私和不贴标签"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I feel overwhelmed by this week's workload. Could we talk privately for a few minutes? I'd appreciate listening first, then help listing deadlines and questions for the manager about priorities. Please don't label the experience or promise that deadlines will change. I want practical support with the conversation and to choose how much personal information I share.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用虚构情况提出支持请求，再扮同伴问想倾听还是实际协助，不替对方诊断。",
  "successCriteria": [
    "先问支持类型",
    "可执行帮助",
    "不承诺越权结果"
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
  "prompt": "新情境：社区志愿者觉得活动准备任务多，想私下先被听见，再请同伴帮列任务冲突问负责人。写请求，不要求同伴保证取消活动或传播私人原因。",
  "successCriteria": [
    "负担体验私下",
    "任务冲突与负责人问题",
    "不保结果不乱分享"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm finding the event preparation hard to manage. Could we talk privately, with you listening first? Then I would appreciate help listing the task conflicts and questions for the event lead. I don't need a promise that the event will change. Please discuss any sharing with me first, and let me choose the personal detail I include.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：感到overwhelmed是否就是诊断？同伴能保证经理改截止吗？核对不能这样等同、决定权不同。写一个支持类型问题，再列同伴能做与不能保证各两项。明天换志愿活动，先描述体验和实际需要，允许对方听而非立刻给方案；真实心理健康需求应另寻合适专业支持，语言课不作临床评估。"
}
```
