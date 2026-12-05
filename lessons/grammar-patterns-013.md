# 第一与第二条件句 · Choose Realistic and Imagined Conditions

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-013",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "第一与第二条件句",
  "titleEnglish": "Choose Realistic and Imagined Conditions",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "区分可能未来与假设情境的条件句",
    "使用if从句与主句的常见形式"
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
  "markdown": "两位成人讨论周末市集与更远的创业想象。条件句形式表达说者视角，不直接证明客观概率。"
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
      "name": "Zoe"
    },
    {
      "id": "b",
      "name": "Imran"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "The market organiser expects dry weather on Saturday. If it stays dry, we'll put our small craft table outside near the entrance.",
      "chinese": "组织者预计晴，若保持干燥就在入口外摆小手工桌。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "And if it rains, we'll use the indoor corner they offered. That's a real alternative we can arrange this week.",
      "chinese": "若雨用已提供室内角，是本周可安排真实备选。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Exactly. We have one folding table and enough materials. If the first session goes well, we may book another date.",
      "chinese": "有一折桌足材料，首次顺利也许再订一期。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Sometimes I imagine a permanent shop. If we had a bigger budget, we could rent a studio with a display window.",
      "chinese": "有时想永久店，若预算更多可租带展示窗工作室。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "I'd like that, but we don't have that budget now. If I ran a studio, I'd offer evening classes as well.",
      "chinese": "喜欢，但现无预算；若经营工作室，还会开晚课。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Let's keep the two discussions separate: a practical plan for Saturday and a more hypothetical idea for the future.",
      "chinese": "分开周六实计划与更假设的远期想法。"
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
  "asset": "assets/diagrams/grammar-patterns-013.png",
  "alt": "条件对照：可能未来if it stays dry/we'll；真实雨天备选if it rains/we'll；目前没有的大预算假设if we had more/we could。形式表达说者视角，不测概率。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "可能未来的常见一类条件句用if加一般现在时，主句will/can/may加原形，如if it rains,we'll…；不在这种普通条件从句中机械用will rain。第二类常用if加过去形式、主句would/could，表达对现在未来较假设或不太现实的看法，而非过去故事。if I were…是常见假设表达；真实语言有其他结构，当前只比较本课两种视角。",
  "examples": [
    {
      "english": "If it rains, we'll work inside.",
      "chinese": "如果下雨，我们在室内。"
    },
    {
      "english": "If it goes well, we may book again.",
      "chinese": "顺利的话我们可能再订。"
    },
    {
      "english": "If we had more money, we could rent a studio.",
      "chinese": "预算多的话，我们就能租工作室。"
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
  "prompt": "哪句最符合周六可能雨天的具体备选？",
  "choices": [
    {
      "id": "option-1",
      "text": "If it rains, we'll use the indoor corner."
    },
    {
      "id": "option-2",
      "text": "If it rained yesterday, we will had a shop."
    },
    {
      "id": "option-3",
      "text": "If it will rain, we would rented last year."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "原文视雨天为真实可能，if现在式rains配未来安排we'll use。其他项时态结构和时间关系混乱，不能因为出现if就当自然条件句。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "If we had a bigger budget在此为何用had？",
  "choices": [
    {
      "id": "option-1",
      "text": "It proves they had that money yesterday"
    },
    {
      "id": "option-2",
      "text": "It marks a more hypothetical present/future situation"
    },
    {
      "id": "option-3",
      "text": "It guarantees they will receive the budget"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "两人目前没有那笔预算，had用过去形式表达假设距离，不是在叙述昨日拥有。此结构也不保证未来资金，视角要连上下文而非只按词形时间直译。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "为市集写一个现实计划与一个想象计划，现实含晴雨两种安排，想象含当前没有的大预算与工作室。使用两类条件句，说明想象不是已获资金的承诺。",
  "successCriteria": [
    "真实备选可行动",
    "假设形式完整",
    "不误报预算"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "If it stays dry on Saturday, we'll put our craft table outside. If it rains, we'll use the indoor corner already offered to us. If we had a bigger budget, we could rent a permanent studio and offer evening classes. We don't have that money now, so the studio is an idea rather than an agreed booking.",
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
  "prompt": "口头对比一件本周真实可能安排与一个暂不现实的想象，用if结构并说明各自条件。",
  "successCriteria": [
    "条件结果对应",
    "两类视角明确",
    "表达不当保证"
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
  "prompt": "新情境：你计划周日骑行，若风太大乘火车；若住得更近会天天骑车，但当前住远。写一段区分真实周末备选与现在居住假设，不沿用预算市集。",
  "successCriteria": [
    "骑行新情境",
    "if现在与过去形式",
    "原因视角一致"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "If the wind is too strong on Sunday, I'll take the train instead of cycling along the river. That's a practical option for this weekend. If I lived closer to work, I would cycle there every day. I live far away now, so daily cycling is a more hypothetical change, not my current routine.",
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
  "markdown": "闭图回答：真实未来条件里if后常用哪种时态？第二类had一定讲过去吗？核对一般现在时与不一定。明天给同一主题写可能安排和假设想象，再标实际证据。也问自己结果是否与条件对应；不要把假设句当资金或天气预测，形式帮助表达视角，实际可能性还要看具体信息。"
}
```
