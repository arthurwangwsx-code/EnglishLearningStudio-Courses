# 说明食物偏好 · What Would You Like to Eat?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-003",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "说明食物偏好",
  "titleEnglish": "What Would You Like to Eat?",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "表达个人食物偏好",
    "根据双方偏好提出可接受选择"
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
  "markdown": "朋友Lily和Arun商量午餐。这一课谈口味偏好，不把不喜欢某种食物等同于医学上的过敏。"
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
      "name": "Lily"
    },
    {
      "id": "b",
      "name": "Arun"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Would you like rice or noodles for lunch?",
      "chinese": "午饭想吃米饭还是面？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I like both, but I'd like noodles today.",
      "chinese": "都喜欢，但今天想吃面。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Do you like spicy food? This noodle dish is very spicy.",
      "chinese": "你喜欢辣吗？这道面很辣。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Not very much. Is there a mild one?",
      "chinese": "不太喜欢。有口味温和的吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, the mushroom noodles are mild. I like mushrooms too.",
      "chinese": "有，蘑菇面不辣。我也喜欢蘑菇。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Great. Let's have those. I don't want a drink yet, just some water.",
      "chinese": "好，就吃那个。我暂时不想点饮料，只要水。"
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
  "explanation": "I like描述通常偏好，I'd like描述这次想要什么；喜欢米饭不代表今天一定点米饭。both表示两个都喜欢，but引出这次选择。spicy指辣味，mild表示口味较温和，不自动代表满足所有饮食限制。询问偏好可用Do you like…?，询问本次选择可用Would you like…?，回答要对应问题。",
  "examples": [
    {
      "english": "I like rice, but I'd like noodles today.",
      "chinese": "我喜欢米饭，但今天想吃面。"
    },
    {
      "english": "Do you like spicy food?",
      "chinese": "你喜欢辣的食物吗？"
    },
    {
      "english": "Is there a mild dish?",
      "chinese": "有口味温和的菜吗？"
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
  "prompt": "哪项正确区分Arun的偏好与今天选择？",
  "choices": [
    {
      "id": "option-1",
      "text": "He dislikes all rice."
    },
    {
      "id": "option-2",
      "text": "He likes both but wants noodles today."
    },
    {
      "id": "option-3",
      "text": "He always eats spicy noodles."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Arun说两者都喜欢，但今天想吃面，属于一般偏好与本次意愿的区别。材料不能支持他不喜欢米饭，也不能支持他总吃辣面。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两人为何选蘑菇面？",
  "choices": [
    {
      "id": "option-1",
      "text": "It is mild and they like mushrooms."
    },
    {
      "id": "option-2",
      "text": "It is the spiciest dish."
    },
    {
      "id": "option-3",
      "text": "It comes with a free drink."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "蘑菇面口味温和，Lily也喜欢蘑菇，符合两人的讨论。免费饮料并未提及，最辣则与Arun不太喜欢辣的偏好冲突。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Arun给朋友写午餐选择说明，先说通常米饭面条都喜欢，再说今天选口味温和的蘑菇面，饮用水即可；不要把口味偏好写成未经提及的过敏。",
  "successCriteria": [
    "like与would like区别",
    "温和蘑菇面",
    "只要水不新增医疗信息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I like both rice and noodles, but I'd like mushroom noodles today. I don't like very spicy food, so a mild dish sounds good. I'd just like some water with lunch.",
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
  "prompt": "说出两项通常食物偏好，再决定今天吃什么，并解释一个口味原因。",
  "successCriteria": [
    "通常偏好用like",
    "本次选择用would like",
    "理由与选择对应"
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
  "prompt": "新情境：你平时喜欢蛋糕和水果，但今天想要水果，不想吃太甜的甜点，饮品要茶。给朋友写选择说明，别重复面条情境，也不把偏好说成疾病。",
  "successCriteria": [
    "两种通常偏好",
    "今天水果及不太甜理由",
    "茶"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I like cake and fruit, but I'd like some fruit today. I don't want a very sweet dessert this afternoon. A cup of tea would be nice with it, please.",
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
  "markdown": "遮住材料回答：Arun不喜欢米饭吗？他今天为什么选择蘑菇面？核对他两者都喜欢，今天想吃面且不想太辣。用I like与I'd like各造一句，让两句意思不同。隔天和虚构朋友选择甜点，先听一般偏好，再问本次想要；说明口味时只表达材料给出的信息，不把“不喜欢”擅自改写成“过敏”。"
}
```
