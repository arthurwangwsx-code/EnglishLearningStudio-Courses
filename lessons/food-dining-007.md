# 说明饮食限制 · Asking About Ingredients

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-007",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "说明饮食限制",
  "titleEnglish": "Asking About Ingredients",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "清楚表达不吃的食材范围",
    "在信息不足时请求核实而非猜测"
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
  "markdown": "Vegetarian顾客Tao询问汤底。这里练习沟通饮食选择，不处理过敏诊断或保证菜品安全；真实需要应直接与提供食物的人核实。"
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
      "name": "Tao"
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
      "english": "I don't eat meat or fish. Could you tell me what's in the vegetable soup?",
      "chinese": "我不吃肉或鱼。能告诉我蔬菜汤里有什么吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "It has carrots, potatoes and beans. I'm not sure about the stock, though.",
      "chinese": "有胡萝卜、土豆和豆子。不过我不确定汤底。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Could you check whether the stock contains meat or fish? I don't want to choose it just because the name says vegetable.",
      "chinese": "能确认汤底是否含肉或鱼吗？我不想只因为名称写蔬菜就选它。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Certainly. I'll ask the kitchen before you order. Would you like me to check the bread as well?",
      "chinese": "当然。点之前我先问厨房。也要确认面包吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, please. Cheese and milk are fine for me, but no meat or fish ingredients.",
      "chinese": "要，谢谢。芝士和奶对我来说可以，但不要肉或鱼类成分。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood. I'll come back with the information, and then you can decide. I won't put the order through yet.",
      "chinese": "明白。我带着信息回来后你再决定，现在先不下单。"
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
  "explanation": "表达饮食范围要具体说I don't eat meat or fish，而不是只依赖可能被不同理解的标签。contains询问是否含某成分；I'm not sure需进一步check with the kitchen，不等于没有。before you order说明先核实再决定，暂不下单。cheese and milk are fine for me限定这位顾客自己的选择，不代表所有素食者都接受同样食物。",
  "examples": [
    {
      "english": "Does the stock contain fish?",
      "chinese": "汤底含鱼类成分吗？"
    },
    {
      "english": "Could you check with the kitchen?",
      "chinese": "可以向厨房确认吗？"
    },
    {
      "english": "Please don't place the order yet.",
      "chinese": "请先不要下单。"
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
  "prompt": "为什么不能仅看vegetable soup名称就决定？",
  "choices": [
    {
      "id": "option-1",
      "text": "The stock ingredients are not yet known"
    },
    {
      "id": "option-2",
      "text": "Every vegetable soup contains fish"
    },
    {
      "id": "option-3",
      "text": "Tao has already ordered it"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "服务员知道蔬菜但不确定汤底，所以名称不能补足成分信息。材料既没说所有蔬菜汤含鱼，也明确尚未下单，关键是先核实未知项。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "这位顾客明确可以接受什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Fish stock"
    },
    {
      "id": "option-2",
      "text": "Cheese and milk"
    },
    {
      "id": "option-3",
      "text": "Any ingredient without asking"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Tao明确说芝士和奶对自己可以，但仍排除肉与鱼。这个范围属于他个人陈述，不能扩大成接受所有成分或所有顾客的共同选择。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Tao身份写给餐厅的一条询问，说明不吃肉鱼、奶和芝士可以，询问蔬菜汤汤底及面包成分，并请在确认后再决定下单，不编造成分答案。",
  "successCriteria": [
    "范围具体",
    "汤底面包需核实",
    "未确认前不下单"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I don't eat meat or fish, but cheese and milk are fine for me. Could you check whether the vegetable soup stock or the bread contains meat or fish ingredients? Please don't place my order yet. I'd like to decide after the kitchen confirms the information.",
  "minimumWords": 35,
  "maximumWords": 80
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "练习提出两项成分问题，服务员不确定时礼貌请求向厨房核实，最后说明暂不下单。",
  "successCriteria": [
    "问题指向具体成分",
    "不把不确定当否定",
    "决定由信息确认后作出"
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
  "prompt": "新情境：你为个人口味选择不含咖啡的甜点，可以接受牛奶；甜点名称叫巧克力杯，服务员不确定其中有没有咖啡。写询问并等确认后再选，不把口味偏好称为过敏。",
  "successCriteria": [
    "不含咖啡的个人偏好",
    "奶可以",
    "核实巧克力杯而非猜测"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'd prefer a dessert without coffee, though milk is fine for me. Could you check whether the chocolate cup contains coffee? I know the name doesn't give all the ingredients. I'll wait for the information before choosing, so please don't add it to my order yet.",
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
  "markdown": "合上对话回答：服务员知道汤底成分吗？Tao是否已经下单？核对仍需问厨房、暂未下单。写出“不确定”与“确认不含”在意义上的区别。明天用一个与健康无关的个人偏好练习询问具体配料，再请求确认；不要靠菜名、外观或自己印象替餐厅回答，也不要把本课的个人选择当作医疗或食物安全结论。"
}
```
