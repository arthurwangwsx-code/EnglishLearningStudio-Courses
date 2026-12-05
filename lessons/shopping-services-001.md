# 询问商品位置 · Finding What You Need

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-001",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "询问商品位置",
  "titleEnglish": "Finding What You Need",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "询问日用品在店内的位置",
    "复述楼层与相邻区域核对路线"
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
  "markdown": "Ada在虚构商店寻找信封。店员给出简短位置，顾客复述确认，不需要知道真实店铺布局。"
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
      "name": "Ada"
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
      "english": "Excuse me, where can I find envelopes?",
      "chinese": "请问信封在哪里？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "They're upstairs, next to the notebooks.",
      "chinese": "在楼上，笔记本旁边。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Are they on the first floor?",
      "chinese": "在一楼那层吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes. Take the stairs beside the lift. The paper section is on your left.",
      "chinese": "对，走电梯旁的楼梯。纸品区在左边。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Thank you. I need small envelopes, not large ones.",
      "chinese": "谢谢，我要小信封，不要大的。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Both sizes are there. Look on the lower shelf, beside the blue notebooks.",
      "chinese": "两种都有。看下面架子，蓝色笔记本旁边。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "So, upstairs on the left, next to the notebooks. Thanks!",
      "chinese": "就是楼上左边、笔记本旁边。谢谢！"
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
  "explanation": "Where can I find…?用于询问商品位置，回答常含楼层和参照物。next to表示紧邻，on your left表示在你的左边，lower shelf指较低层架子。first floor在不同地区楼层用法可能不同，本对话已经用upstairs共同确认；实际交流可再问楼层标记，不要只凭中文楼层翻译猜路线。",
  "examples": [
    {
      "english": "Where can I find envelopes?",
      "chinese": "信封在哪里？"
    },
    {
      "english": "They're next to the notebooks.",
      "chinese": "在笔记本旁边。"
    },
    {
      "english": "Is that upstairs?",
      "chinese": "是在楼上吗？"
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
  "prompt": "信封靠近哪类商品？",
  "choices": [
    {
      "id": "option-1",
      "text": "Notebooks"
    },
    {
      "id": "option-2",
      "text": "Kitchen bowls"
    },
    {
      "id": "option-3",
      "text": "Coats"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "店员两次用notebooks作参照，最后还说明蓝色笔记本旁的低层架子。厨房碗和外套都未出现在路线中，不能按商品印象随意补位置。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Ada最后确认了什么路线？",
  "choices": [
    {
      "id": "option-1",
      "text": "Downstairs on the right"
    },
    {
      "id": "option-2",
      "text": "Upstairs on the left"
    },
    {
      "id": "option-3",
      "text": "Outside by the door"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Ada复述楼上左边，与店员的upstairs和on your left一致。问句里出现first floor后又有upstairs确认，因此本题按对话共同确定的位置判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Ada身份写一条给同行朋友的消息，说明小信封在楼上左边纸品区，靠蓝色笔记本的低层架子。不要加入对话没有提供的收银台或出口路线。",
  "successCriteria": [
    "楼上左边",
    "蓝色笔记本旁",
    "小信封低层架"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The small envelopes are upstairs, on the left in the paper section. Look on the lower shelf next to the blue notebooks. Both sizes are there, so check the size.",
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
  "prompt": "向虚构店员询问一件商品，听到两个位置词后复述确认；可用自己画的简单布局。",
  "successCriteria": [
    "礼貌询问",
    "参照物具体",
    "有复述核对"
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
  "prompt": "新情境：社区图书角的地图在楼下右边旅行书旁的高层架，你要大幅地图。写给朋友的找物指引，与商店信封的楼层和方向不同。",
  "successCriteria": [
    "楼下右边",
    "旅行书旁高层架",
    "大幅地图"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The large maps are downstairs, on the right. Look on the upper shelf next to the travel books. Please check that you take a large map, not a small one.",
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
  "markdown": "不看对话回答：信封在楼上还是楼下？蓝色物品是什么？核对楼上、蓝色笔记本。再用next to与on your left各造一句。明天画一个虚构商店或图书角，用两句位置和一个参照物让朋友找物；遇到楼层说法不确定时补问upstairs或downstairs及楼层标记，不把自己熟悉的编号习惯当成双方已经确认的信息。"
}
```
