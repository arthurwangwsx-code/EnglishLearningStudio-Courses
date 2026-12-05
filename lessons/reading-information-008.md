# 区分事实与意见 · Separate Facts from Opinions

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-008",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "区分事实与意见",
  "titleEnglish": "Separate Facts from Opinions",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "区分可核实陈述与个人评价",
    "识别评价中包含的事实依据"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading",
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
  "markdown": "两位成人阅读虚构咖啡馆简评，练事实和意见区分。事实陈述仍可能需要来源核实，不因语气肯定就自动真实。"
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
      "name": "Nell"
    },
    {
      "id": "b",
      "name": "Omar"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "This review says the cafe opens at eight and has twelve tables. Those are claims we can check with the cafe.",
      "chinese": "评论说八点开、十二桌，可向店核。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "It also says it is the nicest cafe in town. That's the writer's opinion, not a count we can verify in the same way.",
      "chinese": "还说全镇最好，是评价，非同样能数。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The writer calls the room peaceful because there was no music during her visit. The missing music is one observation; peaceful is her response.",
      "chinese": "因当次无音乐称安宁，前是观察后是感受。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Another visitor might like music and judge it differently. We shouldn't treat one person's preference as everyone's experience.",
      "chinese": "有人喜欢音乐会评价不同，别当人人体验。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "So we can keep the opening time separate from the rating, and check whether the time is still current.",
      "chinese": "将时间评分分开，再查时间是否现行。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. A factual claim can be wrong or outdated too. Calling it factual describes the kind of claim, not proof that it is true.",
      "chinese": "事实型也会错过时，分类不是证明真。"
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
  "explanation": "opens at eight/twelve tables属可核实事实型陈述；nicest、peaceful常含个人评价。because后的观察可支持评价，但不把评价变成人人同意。fact claim与verified fact要区分：可查不代表已经查对，时效也会变。阅读时可用the writer thinks/says标观点归属，再把数值、观察与感受分别摘要。",
  "examples": [
    {
      "english": "The writer thinks it is the nicest cafe.",
      "chinese": "作者认为它是最好咖啡馆。"
    },
    {
      "english": "The review says it opens at eight.",
      "chinese": "评论说八点开。"
    },
    {
      "english": "We should check whether that time is current.",
      "chinese": "应核时间是否仍有效。"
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
  "prompt": "哪项主要是意见？",
  "choices": [
    {
      "id": "option-1",
      "text": "The cafe has twelve tables"
    },
    {
      "id": "option-2",
      "text": "The cafe opens at eight"
    },
    {
      "id": "option-3",
      "text": "It is the nicest cafe in town"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "nicest是对全镇优劣的评价，受偏好影响；桌数和开门点可核。事实型也需验证，但与评价不同，不能因都出现在评论里就全当客观结论。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "事实型陈述意味着什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "It can be checked, but may still be wrong or outdated"
    },
    {
      "id": "option-2",
      "text": "It is automatically verified forever"
    },
    {
      "id": "option-3",
      "text": "Everyone must like the place"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "可核实描述声明类型，未证明真实性或永远有效。对话特别要求查时间现行，喜好也不能由时间桌数直接推出，分类和核验应分开。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写评论摘要，分别列时间桌数的可查声明、无音乐的当次观察、作者安宁与最好评价，并提出核时间。不要把作者观点改成普遍事实或全盘否定观察。",
  "successCriteria": [
    "事实意见分开",
    "来源归属清楚",
    "时效需核"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The review says the cafe opens at eight and has twelve tables; those claims can be checked. The writer heard no music during her visit and found the room peaceful. Calling it the nicest cafe is her opinion. I'll confirm the current opening time before planning a visit.",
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
  "prompt": "录两个可核实陈述和一个个人意见，用the writer thinks标归属，再说明哪项仍需核实。",
  "successCriteria": [
    "类型区分",
    "观点不冒普遍",
    "验证状态清楚"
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
  "prompt": "新情境：书评说小说二百页、去年出版、结局最感人。写摘要区分可查信息与评价，并说明个人感受可不同，不沿用咖啡馆星级或桌数。",
  "successCriteria": [
    "书评新内容",
    "事实仍可核",
    "评价归作者"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The review says the novel has two hundred pages and was published last year. I can check those details against the book information. The claim that its ending is the most moving is the reviewer's opinion. Other readers may respond differently, so I'll keep that judgement separate from the publication details.",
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
  "markdown": "闭文回答：最好咖啡馆属于哪类？可核实声明是否已经证明真？核对个人评价与没有。明天读一条虚构评论，用两栏分数值观察和评价，标作者与日期。也问同一评论能否同时有事实和意见；可以，不能整段贴一个标签就停止阅读。核实与分类分开，才能既不照单全收也不无理由否定。"
}
```
