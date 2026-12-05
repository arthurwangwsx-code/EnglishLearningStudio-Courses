# 试穿并描述需求 · Describing the Fit You Need

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-006",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "试穿并描述需求",
  "titleEnglish": "Describing the Fit You Need",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "试穿时描述松紧长度与用途",
    "请求一个对应问题的替代款"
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
  "markdown": "Maya试穿一件虚构商店外套。她清楚说明实际使用需求，而不是只说不合适。"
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
      "name": "Maya"
    },
    {
      "id": "b",
      "name": "Assistant"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could I try this jacket in medium? I want something I can wear over a jumper.",
      "chinese": "能试中码外套吗？我想能套在毛衣外穿。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Certainly. The changing room is on the right. Let me know how it fits.",
      "chinese": "当然，更衣室在右边。试后告诉我合身情况。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The sleeves are the right length, but it feels tight across the shoulders when I move my arms.",
      "chinese": "袖子长度合适，但抬胳膊时肩部紧。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Would you like to try a large in the same style? It may give you more room.",
      "chinese": "要试同款大码吗？空间可能更多。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, please. Do you also have a shorter style? I don't want the body to be much longer.",
      "chinese": "要。也有短些的款式吗？我不想衣身长太多。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "There is a shorter jacket on the next rail. You can compare it with the large before deciding.",
      "chinese": "旁边衣架有短款，可与大码比较后再决定。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thanks. I'll check the shoulder space and length separately.",
      "chinese": "谢谢，我分别核对肩部空间和长度。"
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
  "explanation": "描述试穿问题可用tight across the shoulders、the right length等具体搭配。room在这里表示活动空间，不是房间；more room与larger size有关但并不保证所有部位都合适。before deciding说明还在比较，may give保留可能性。需求分成空间和长度两部分，替代款也分别检查，避免把“大一码”直接当作解决所有问题。",
  "examples": [
    {
      "english": "It feels tight across the shoulders.",
      "chinese": "肩部感觉紧。"
    },
    {
      "english": "The sleeves are the right length.",
      "chinese": "袖长合适。"
    },
    {
      "english": "Could I compare it with a shorter style?",
      "chinese": "可以和短款比较吗？"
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
  "prompt": "中码外套的问题是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The sleeves are too short"
    },
    {
      "id": "option-2",
      "text": "The shoulders feel tight when she moves"
    },
    {
      "id": "option-3",
      "text": "The colour is unavailable"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Maya说袖长合适，但活动时肩部紧，必须把不同部位分开理解。材料没有说袖子短，也没有提颜色缺货。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么还看短款？",
  "choices": [
    {
      "id": "option-1",
      "text": "She wants more space without much extra body length"
    },
    {
      "id": "option-2",
      "text": "She has already bought every size"
    },
    {
      "id": "option-3",
      "text": "She wants the longest jacket possible"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "她想增加肩部空间，却不希望衣身变长太多，因此比较短款。试大码是一个选项，不等于已经确定购买或追求最长款式。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Maya向店员总结需求：毛衣外穿、袖长已合适、肩紧、想比较大码和短款，最后说明会分别检查空间与长度，不把尚未试过的衣服写成已经合身。",
  "successCriteria": [
    "用途与具体问题",
    "两种替代比较",
    "保留试穿后决定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I need a jacket to wear over a jumper. The medium has the right sleeve length, but it feels tight across my shoulders when I move. Could I compare the large with the shorter style? I'd like more room without much extra body length, so I'll check both before deciding.",
  "minimumWords": 40,
  "maximumWords": 80
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用三个具体条件描述试穿需求，再请求一个可能合适的替代并说明还需比较。",
  "successCriteria": [
    "至少两个部位或尺寸",
    "说明用途",
    "不把可能当保证"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你试背包，需要放文件夹，现款宽度足够但太高，想比较同宽短款和另一种横式款。写给店员的需求，不使用衣服肩部或袖长词。",
  "successCriteria": [
    "文件夹用途",
    "宽够但太高",
    "两款待比较"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I need a bag for my document folder. This one is wide enough, but it is too tall for what I want. Could I compare a shorter bag of the same width with the horizontal style? I'd like to check that the folder fits before choosing either one.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：Maya的袖长是否有问题？大码一定解决全部问题吗？核对袖长合适、还需检查衣身长度。把“不合适”展开成部位、程度、用途三项信息。明天换背包比较，分别检查宽度和高度，再请求替代；对尚未试的选项使用may或I'd like to check，不把店员建议误写为已经验证的结果。"
}
```
