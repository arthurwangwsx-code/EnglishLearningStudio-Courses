# 比较颜色与尺码 · The Right Colour and Size

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-002",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "比较颜色与尺码",
  "titleEnglish": "The Right Colour and Size",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问同款商品的颜色尺码",
    "分清颜色合适与大小合适"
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
  "markdown": "Eli挑选虚构商店里的T恤，红色好看但尺码不合适，需要分别确认两个条件。"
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
      "name": "Eli"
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
      "english": "I like this red T-shirt. Do you have it in medium?",
      "chinese": "我喜欢这件红T恤，有中码吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "The red one is only in small today. We have medium in blue and green.",
      "chinese": "红色今天只有小码。蓝和绿有中码。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Can I see the blue one, please?",
      "chinese": "可以看看蓝色的吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Here you are. The changing room is over there if you'd like to try it on.",
      "chinese": "给你，想试穿的话更衣室在那边。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. This medium fits well. The small red one is too tight for me.",
      "chinese": "谢谢。这件中码合适，红色小码对我太紧。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Would you like the blue medium, then?",
      "chinese": "那你想要蓝色中码吗？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Yes, please. Just one T-shirt.",
      "chinese": "是的，只要一件。"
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
  "explanation": "Do you have it in medium?询问同款中码，in也可接颜色。the blue one中的one替代单数商品，避免重复T-shirt。fits well说穿着合适，too tight表示太紧，不等于颜色不喜欢。先听库存范围，再选择同时符合条件的商品；喜欢红色不代表红色中码在店里确实有货。",
  "examples": [
    {
      "english": "Do you have this in medium?",
      "chinese": "这款有中码吗？"
    },
    {
      "english": "Can I see the blue one?",
      "chinese": "能看看蓝色那件吗？"
    },
    {
      "english": "This fits well, but that one is too tight.",
      "chinese": "这件合身，但那件太紧。"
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
  "prompt": "红色今天有什么尺码？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only small"
    },
    {
      "id": "option-2",
      "text": "Only medium"
    },
    {
      "id": "option-3",
      "text": "Every size"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "店员明确说red only in small today，红色中码没有被提供。中码可选蓝绿，不能因为Eli喜欢红色就推断红色中码存在。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Eli最终选哪件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Green small"
    },
    {
      "id": "option-2",
      "text": "Red medium"
    },
    {
      "id": "option-3",
      "text": "Blue medium"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Eli试后说蓝色中码合身，并确认只要一件。红色小码太紧，红色中码无货，绿色虽有中码但并不是最终选择。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Eli给朋友说明购物结果：原本喜欢红色，但只剩小码且太紧，最后选蓝色中码且合身。写一小段，区分喜欢颜色与实际买到的商品。",
  "successCriteria": [
    "红色仅小码",
    "太紧原因",
    "蓝色中码合身"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I liked the red T-shirt, but it was only available in small and was too tight for me. I chose one blue T-shirt in medium. It fits well.",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "练习询问一种颜色和一个尺码，若没货则看替代选项，并说明合身情况。",
  "successCriteria": [
    "颜色尺码都确认",
    "one指代清楚",
    "选择与库存一致"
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
  "prompt": "新情境：你要大号黄色笔记本，但黄色只有小号；大号有白色和灰色，你选择灰色一本。写给同伴说明原需求、库存限制与最终选择，不使用衣服合身词。",
  "successCriteria": [
    "黄色仅小号",
    "大号灰色一本",
    "需求与结果区分"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I wanted a large yellow notebook, but the yellow one was only available in small. There were large white and grey notebooks. I chose one large grey notebook instead.",
  "minimumWords": 25,
  "maximumWords": 50
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "遮住材料回答：Eli喜欢红色，为什么没选红色？中码有哪些颜色？核对红色仅小码且太紧，蓝和绿有中码。用one替换一个重复商品名，再用too加形容词表达不合适。明天换笔记本而非衣服，核对颜色、尺寸与数量三项；别把“想买”当作“有货”，也别把颜色选择与物品实际大小混在一起。"
}
```
