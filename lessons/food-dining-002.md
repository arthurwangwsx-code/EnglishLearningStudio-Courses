# 点饮品与简餐 · A Drink and Something to Eat

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-002",
  "revision": 3,
  "categoryId": "food-dining",
  "title": "点饮品与简餐",
  "titleEnglish": "A Drink and Something to Eat",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用礼貌短句点饮品和简餐",
    "核对大小、冷热与堂食打包"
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
  "markdown": "Niko在咖啡店点午餐。服务员通过简短问题确认选项，顾客最后复述，避免漏掉细节。"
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
      "name": "Niko"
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
      "english": "Could I have a tea and a cheese sandwich, please?",
      "chinese": "我想要一杯茶和一个芝士三明治。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Of course. Small or large tea?",
      "chinese": "当然。茶要小杯还是大杯？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Small, please. And no milk, thank you.",
      "chinese": "小杯，谢谢。不加奶。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Would you like the sandwich hot or cold?",
      "chinese": "三明治要热的还是冷的？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Cold, please. Can I eat here?",
      "chinese": "冷的。我可以在这里吃吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. There is a table by the window. So, one small tea without milk and one cold cheese sandwich?",
      "chinese": "可以，窗边有桌子。确认一下，一杯小茶不加奶，一个冷芝士三明治？"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "That's right. Thank you.",
      "chinese": "对，谢谢。"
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
  "explanation": "Could I have…please?可礼貌点单，不需要把每句都写成I want。选项问题Small or large?回答所选项即可；without milk和no milk都能表达不加奶。hot与cold形容食物温度，eat here表示堂食，to take away表示打包。最后That's right确认复述内容，只在细节都正确时使用。",
  "examples": [
    {
      "english": "Could I have a small tea, please?",
      "chinese": "我想要一小杯茶。"
    },
    {
      "english": "Without milk, please.",
      "chinese": "请不要加奶。"
    },
    {
      "english": "I'd like to eat here.",
      "chinese": "我想堂食。"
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
  "prompt": "Niko的茶是哪种？",
  "choices": [
    {
      "id": "option-1",
      "text": "Large with milk"
    },
    {
      "id": "option-2",
      "text": "Small without milk"
    },
    {
      "id": "option-3",
      "text": "Small with milk"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Niko先选small，再说no milk，服务员最终用small tea without milk复述。要同时核对杯型和加奶选项，不能只记其中一个。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项是最终点单？",
  "choices": [
    {
      "id": "option-1",
      "text": "A hot chicken sandwich to take away"
    },
    {
      "id": "option-2",
      "text": "Only a tea"
    },
    {
      "id": "option-3",
      "text": "A cold cheese sandwich to eat here"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "他要冷芝士三明治，并询问能否堂食；窗边有桌子后确认订单。鸡肉、热食和打包都不是这次最终选择。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Niko的身份写一段一次说清的点单，包含小杯茶、不加奶、冷芝士三明治和堂食，再礼貌结束。不要把服务员提供的其他选项也一起点上。",
  "successCriteria": [
    "小杯茶不加奶",
    "冷芝士三明治",
    "堂食礼貌表达"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I have a small tea without milk and a cold cheese sandwich, please? I'd like to eat here, at the table by the window. Thank you.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练点单并回答服务员关于大小和堂食打包的两个问题，最后复述一次。",
  "successCriteria": [
    "礼貌提出订单",
    "两项选项明确",
    "复述与选择一致"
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
  "prompt": "新情境：你在早餐摊要大杯咖啡加奶、一份热鸡蛋吐司，全部打包。写一段简短点单，内容要与Niko的冷热、饮品和用餐地点不同。",
  "successCriteria": [
    "大咖啡加奶",
    "热鸡蛋吐司",
    "打包"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could I have a large coffee with milk and some hot egg toast, please? I'd like everything to take away. Thank you very much for your help.",
  "minimumWords": 20,
  "maximumWords": 45
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：Niko要大杯还是小杯？三明治是热的还是冷的？核对小杯、冷的，再补充不加奶和堂食两个细节。用without与with分别说一个订单。明天换一个早餐场景，完成提出订单、回答选项、核对复述三轮；如果服务员复述有误，先礼貌更正，不要为了结束对话就说That's right。"
}
```
