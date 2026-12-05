# 讨论电影角色 · Talking About a Character's Choices

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-007",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "讨论电影角色",
  "titleEnglish": "Talking About a Character's Choices",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "用行为证据解释角色印象",
    "允许角色变化而不只贴标签"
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
  "markdown": "电影The Paper Bridge与人物均为原创虚构，课堂只讨论给出的剧情，不引用真实电影台词。"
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
      "name": "Owen"
    },
    {
      "id": "b",
      "name": "Pia"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "What did you think of Ria in our fictional film, The Paper Bridge? At first, she hardly spoke to the neighbours.",
      "chinese": "对虚构片The Paper Bridge里的Ria怎么看？开头几乎不和邻居说话。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I thought she was shy, but later she stood in front of everyone to explain her bridge model.",
      "chinese": "起初觉得害羞，后来却当众讲桥模型。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Yes. She practised with her brother before that scene, so the change didn't happen without any preparation.",
      "chinese": "对，之前和弟弟练过，所以变化有准备。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I liked that detail. She wasn't simply a different person at the end; she still looked nervous, but chose to speak.",
      "chinese": "喜欢这个细节，结尾不是彻底变人，仍紧张但选择开口。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Would you call her brave, then?",
      "chinese": "那会说她勇敢吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "In that scene, yes, because she acted despite feeling nervous. I would explain the action rather than say she is always brave in every situation.",
      "chinese": "那场可以，因紧张仍行动；用行为解释，不说任何时候都勇敢。"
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
  "explanation": "At first…later…组织角色变化，because提供行为依据。seemed shy是初印象，不是永久标签；still… but…可同时表达紧张与行动。In that scene限定评价范围，despite feeling nervous说明克服感受行动，不等于never nervous。讨论人物时先引用给出的细节，再说解释，避免把一个场景扩大成所有情境的性格保证。",
  "examples": [
    {
      "english": "At first she hardly spoke, but later she presented her model.",
      "chinese": "起初少说，后来展示模型。"
    },
    {
      "english": "She still looked nervous, but chose to speak.",
      "chinese": "仍显紧张但选择讲话。"
    },
    {
      "english": "I call that action brave because she spoke despite her nerves.",
      "chinese": "因她紧张仍讲，我称那行动勇敢。"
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
  "prompt": "哪项让角色变化更有依据？",
  "choices": [
    {
      "id": "option-1",
      "text": "She practised with her brother before presenting"
    },
    {
      "id": "option-2",
      "text": "She never prepared anything"
    },
    {
      "id": "option-3",
      "text": "The film says every neighbour has the same personality"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "对话指出她事前与弟弟练习，铺垫后来当众展示。不是没有准备，也没有给全体邻居同一性格；细节帮助解释变化而不凭空贴标签。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Pia对勇敢的判断范围是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every moment of Ria's life"
    },
    {
      "id": "option-2",
      "text": "That scene, based on speaking while nervous"
    },
    {
      "id": "option-3",
      "text": "A proven fact about all shy people"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Pia说in that scene并给行为理由，明确不推广所有情况。虚构角色某次行动也不能证明所有害羞者的表现，评价需要保留对象与场景。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Pia写角色评论，按起初、练习、展示顺序说明，评价那次行动勇敢但仍紧张，不说所有时候都一样或添加未给剧情。",
  "successCriteria": [
    "变化有铺垫",
    "紧张与行动并存",
    "评价场景限定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "At first, Ria seemed shy because she hardly spoke to the neighbours. She then practised with her brother before presenting the model. In the presentation scene, she still looked nervous but chose to speak. I found that action brave, rather than assume she became fearless or behaves the same way in every situation.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "选一个原创虚构角色，用一项行为支持印象，再说一个你不能从该行为推出的结论。",
  "successCriteria": [
    "依据具体",
    "允许复杂变化",
    "不全称贴标签"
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
  "prompt": "新情境：虚构故事中Sam起初不愿分享工具，后来先问借用用途再借出。你认为那次变得愿合作，但不等于永远无条件借。写行为与有限评价，不复述桥模型。",
  "successCriteria": [
    "起初和后来行为",
    "询问用途细节",
    "合作评价有限"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "At first, Sam kept the tools to himself. Later, he asked what the other person needed them for and agreed to lend one. I saw that action as more cooperative because he listened and made a choice. It doesn't mean he must lend every tool without conditions in every situation.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：Ria上台前做过什么？勇敢是否等于完全不紧张？核对与弟弟练习、不等于。写一条行为和一条解释，再用in that scene限定。明天换工具借用角色，讨论行动如何支持观点，不让性格词代替证据；本片是原创虚构，没有必要添加真实演员或未提供情节。"
}
```
