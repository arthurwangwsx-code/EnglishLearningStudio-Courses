# 点饮品与简餐

> 原创格式样课，待教学审核；当前 App 尚未接入此课程包协议。

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 1,
  "id": "food-dining-002",
  "revision": 1,
  "categoryId": "food-dining",
  "title": "点饮品与简餐",
  "titleEnglish": "Ordering a drink and a snack",
  "targetLevel": "A1",
  "minutes": 8,
  "presentation": "dialogue",
  "objectives": [
    "能用英语完成“点饮品与简餐”的基础任务"
  ],
  "skills": [
    "listening",
    "speaking",
    "vocabulary"
  ],
  "status": "draft",
  "rights": "original"
}
```

```els-block
{
  "id": "context",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "你在美国一家咖啡店点单。价格使用美元，只是本课情境，不代表通用价格。先听完整对话，再扮演顾客。"
}
```

```els-block
{
  "id": "order-dialogue",
  "type": "dialogue",
  "page": 1,
  "required": true,
  "roles": [
    {
      "id": "customer",
      "name": "Customer"
    },
    {
      "id": "barista",
      "name": "Barista"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "customer",
      "english": "Hi. Can I have a small coffee, please?",
      "chinese": "你好，请给我一小杯咖啡。"
    },
    {
      "id": "turn-02",
      "roleId": "barista",
      "english": "Of course. Would you like milk?",
      "chinese": "当然。你要加牛奶吗？"
    },
    {
      "id": "turn-03",
      "roleId": "customer",
      "english": "Yes, a little milk, please.",
      "chinese": "要的，请加一点牛奶。"
    },
    {
      "id": "turn-04",
      "roleId": "barista",
      "english": "Anything to eat?",
      "chinese": "还需要吃的吗？"
    },
    {
      "id": "turn-05",
      "roleId": "customer",
      "english": "A cheese sandwich, please.",
      "chinese": "请给我一个芝士三明治。"
    },
    {
      "id": "turn-06",
      "roleId": "barista",
      "english": "For here or to go?",
      "chinese": "在这里吃还是带走？"
    },
    {
      "id": "turn-07",
      "roleId": "customer",
      "english": "To go, please. How much is it?",
      "chinese": "请帮我打包。一共多少钱？"
    },
    {
      "id": "turn-08",
      "roleId": "barista",
      "english": "It is eight US dollars. I'll have it ready in a moment.",
      "chinese": "一共八美元。我马上准备好。"
    }
  ]
}
```

```els-block
{
  "id": "check-order",
  "type": "choice",
  "page": 1,
  "required": true,
  "prompt": "Does the customer want to eat in the café?",
  "choices": [
    {
      "id": "yes",
      "text": "Yes, for here."
    },
    {
      "id": "no",
      "text": "No, to go."
    }
  ],
  "correctChoiceId": "no",
  "explanation": "顾客说“To go, please.”，表示带走。"
}
```

```els-block
{
  "id": "your-order",
  "type": "speaking",
  "page": 1,
  "required": true,
  "prompt": "现在你来点一杯茶和一个三明治，并说明带走。",
  "successCriteria": [
    "礼貌提出饮品需求",
    "说出食物需求",
    "明确说明带走"
  ],
  "referenceTurnIds": [
    "turn-01",
    "turn-05",
    "turn-07"
  ]
}
```
