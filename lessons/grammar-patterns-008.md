# 可数不可数与数量 · Ask about Quantities at a Shared Kitchen

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-008",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "可数不可数与数量",
  "titleEnglish": "Ask about Quantities at a Shared Kitchen",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "区分可数复数和不可数名词",
    "用how many how much some any描述库存"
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
  "markdown": "虚构共用厨房库存供语言练习。食物分量不是营养建议；注意不可数名词也可用容器或单位计数。"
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
      "name": "Hana"
    },
    {
      "id": "b",
      "name": "Ben"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "How many eggs do we have for tomorrow's cooking session? I can check the cupboard while you check the fridge.",
      "chinese": "明天做饭课还有多少蛋？我查柜你查冰箱。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "We have six eggs and three apples. There is some milk, but there isn't much left in the bottle.",
      "chinese": "六蛋三苹果，有些牛奶但瓶里不多。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "How much rice is in the cupboard? We don't need another bag if there is enough for the group.",
      "chinese": "柜里多少米？够就不再要一袋。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "There is one kilogram of rice. We also have two bottles of water, but we don't have any onions.",
      "chinese": "一公斤米，两瓶水，没有洋葱。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Then let's add onions and one bottle of milk to our list. We already have enough eggs for this recipe.",
      "chinese": "那列洋葱一瓶奶，这食谱蛋够。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll write the amounts with the items so nobody confuses bottles of water with the amount of rice.",
      "chinese": "把单位物品一起记，别混瓶水与米量。"
    }
  ]
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/grammar-patterns-008.png",
  "alt": "厨房库存：六个蛋，少量奶，一公斤米，两瓶水，无洋葱；how many问可数数量或容器，how much问不可数物质量。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "egg/onion可数，用how many eggs、six eggs；本例milk/rice/water作物质量不可数，用how much，不直接说three rices。容器单位可数：two bottles of water、one kilogram of rice。some常见于肯定句，any常见于一般问句和否定句，但不是永无例外；礼貌供给可用some。much多配不可数，many多配可数复数。",
  "examples": [
    {
      "english": "How many eggs do we have?",
      "chinese": "我们有多少蛋？"
    },
    {
      "english": "How much rice is there?",
      "chinese": "有多少米？"
    },
    {
      "english": "We don't have any onions.",
      "chinese": "我们没有洋葱。"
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
  "prompt": "哪句正确询问米的量？",
  "choices": [
    {
      "id": "option-1",
      "text": "How many rice are there?"
    },
    {
      "id": "option-2",
      "text": "How much rice is there?"
    },
    {
      "id": "option-3",
      "text": "How much eggs is there?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "本课rice作不可数，用how much和is；egg是可数，问个数用how many eggs。换量词不能只看东西大小，要看此处名词的计数用法。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "two bottles of water里哪个词承担数量？",
  "choices": [
    {
      "id": "option-1",
      "text": "The countable container bottles"
    },
    {
      "id": "option-2",
      "text": "Water must become waters in this phrase"
    },
    {
      "id": "option-3",
      "text": "Of always means exactly two"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "two计数的是bottles，water保持物质名词形式。容器让不可数物质可按包装数量表达，不必给water加复数，of本身也不带二的意思。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给做饭组写库存和采购说明，蛋六个、米一公斤、水两瓶、奶少、无洋葱。指出补洋葱一瓶奶而非重复买米，至少用一个how much或how many问题。",
  "successCriteria": [
    "量与单位对应",
    "可数不可数正确",
    "采购基于库存"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We have six eggs, one kilogram of rice and two bottles of water. There is a little milk, but we don't have any onions. Let's buy onions and one bottle of milk, not another bag of rice. How many onions does the recipe need for tomorrow's group?",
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
  "prompt": "看图问同伴两个数量问题，分别问物质量与容器数，再口头读回库存。",
  "successCriteria": [
    "many与much区分",
    "单位说完整",
    "数量不混物品"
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
  "prompt": "新情境：为绘画工作坊查两罐颜料、五支画笔、少量纸和无胶水。写库存并问需要多少胶水与多少支画笔，用容器或物质量清楚说明，不沿用厨房物品。",
  "successCriteria": [
    "颜料罐可数",
    "glue量不可数",
    "问题符合名词"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We have two jars of paint and five brushes for the workshop. There is some paper, but we don't have any glue. How much glue should we bring? Also, how many brushes do the new participants need? I'll keep the container counts separate from the amount of material.",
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
  "markdown": "关表回答：how many能直接接本课rice吗？two bottles中可数的是谁？核对不能与bottles。明天找三个物品，各写物质量或容器数，并造many和much问题。再问：没有洋葱怎样说？用don't have any onions。先确认词在当前语境是否可数，再选问题和单位，不要把所有液体一概不能计包装数量。"
}
```
