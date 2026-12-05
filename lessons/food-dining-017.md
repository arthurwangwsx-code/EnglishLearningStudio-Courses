# 理解餐厅隐含推荐 · What Does the Recommendation Imply?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-017",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "理解餐厅隐含推荐",
  "titleEnglish": "What Does the Recommendation Imply?",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "从服务用语识别可能暗示",
    "把推测转成可核实的明确问题"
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
  "markdown": "餐厅服务员向晚到顾客推荐菜品。对话练习隐含意思与澄清，不把服务推荐自动解读成推销动机。"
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
      "name": "Ari"
    },
    {
      "id": "b",
      "name": "Server"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "We're deciding between the baked dish and the noodle bowl. Is there anything we should know before ordering?",
      "chinese": "我们在烤菜和面碗之间选择，点之前有什么需要知道的吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "The baked dish is lovely if you're happy to take your time. The noodle bowl is usually a quicker option this evening.",
      "chinese": "如果愿意慢慢等，烤菜很好；今晚面碗通常更快。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "When you say 'take your time', do you mean the baked dish has a longer wait? We need to leave in about forty minutes.",
      "chinese": "你说慢慢来，是指烤菜要等更久吗？我们大约四十分钟后需要走。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes, that's what I meant. The kitchen currently estimates twenty-five minutes for it, compared with around ten for the noodles, though those times could change.",
      "chinese": "是的。厨房目前估计烤菜二十五分钟，面约十分钟，但可能变化。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thanks for explaining. That makes the noodles more practical for us. Are you recommending them because of the timing, or are there other differences we should consider?",
      "chinese": "谢谢说明。面更适合我们的时间。你是因为速度推荐，还是还有别的差别？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Mainly the timing. I can describe the ingredients and portion sizes separately if that would help. I wouldn't want the quicker option to be mistaken for a guarantee about every other preference.",
      "chinese": "主要是时间。如果有帮助，我可另说成分和份量。不希望更快被误认为满足所有其他偏好的保证。"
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
  "explanation": "服务语中的if you're happy to take your time可能温和提示等待较久，但应询问而非当作确定暗示。When you say…do you mean…?把推测放到对方可确认的位置。compared with连接比较，currently estimates保留当前估计。mainly the timing限定推荐理由，不能从速度推出味道、成分或份量都更适合。",
  "examples": [
    {
      "english": "When you say 'take your time', do you mean a longer wait?",
      "chinese": "你说慢慢来，是指等候更久吗？"
    },
    {
      "english": "Is that mainly because of the timing?",
      "chinese": "主要是因为时间吗？"
    },
    {
      "english": "Could you describe the other differences separately?",
      "chinese": "能分别说明其他差别吗？"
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
  "prompt": "take your time在这次对话中经确认指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The baked dish may take longer"
    },
    {
      "id": "option-2",
      "text": "Guests must stay all night"
    },
    {
      "id": "option-3",
      "text": "The noodles are free"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ari提出澄清，服务员确认是在提示烤菜等待较久。这个意思来自当前语境与后续确认，并非该短语在所有场合都固定表示同一件事。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "能从更快推出哪项结论？",
  "choices": [
    {
      "id": "option-1",
      "text": "It meets every dietary preference"
    },
    {
      "id": "option-2",
      "text": "It is the practical timing option here"
    },
    {
      "id": "option-3",
      "text": "It has guaranteed larger portions"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "服务员明确主要因为时间推荐，适合四十分钟后离开的限制。成分与份量需另外说明，速度不构成对其他偏好的保证。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ari写点单前的问题，引用服务员含蓄说法并核实等待，说明四十分钟限制，再询问推荐是否主要基于速度，以及成分份量的独立信息；不要指责对方动机。",
  "successCriteria": [
    "澄清暗示",
    "说明时间限制",
    "推荐理由与其他条件分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "When you say the baked dish suits people who can take their time, do you mean it has a longer wait? We need to leave in about forty minutes, so could you confirm the current estimates for both dishes? If the noodles are your recommendation mainly because they are quicker, could you describe their ingredients and portion size separately before we decide?",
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
  "prompt": "听到含蓄推荐后先解释你的推测，再请对方确认，最后询问一个不能从推荐中直接推出的信息。",
  "successCriteria": [
    "推测不是断言",
    "问题具体可回答",
    "不揣测销售动机"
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
  "prompt": "新情境：打印店说精装适合“时间宽裕”的人，简装今天通常更快。你明天下午要交，写澄清制作时间、推荐理由与纸张尺寸问题，不从更快推断质量或规格。",
  "successCriteria": [
    "核实时间暗示",
    "明天下午期限",
    "纸张尺寸另问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "When you say hardback binding is better if we have plenty of time, do you mean it takes longer to produce? I need the copies by tomorrow afternoon, so could you confirm the current completion estimates? If you recommend the simpler binding mainly for speed, please also explain the available paper sizes. I don't want to assume that a quicker option automatically matches the required format.",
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
  "markdown": "回忆：Ari如何确认take your time的意思？快的菜是否必定符合全部偏好？核对用When you say…do you mean…澄清，速度只是一项条件。写一个有限推测，再把它变成问题。第二天在非餐饮服务中练习，分别询问时间、规格和推荐理由；保留当前估计的限制，不把礼貌暗示当成永远固定的词典含义或不良动机证据。"
}
```
