# 过去时讲述经历 · Tell a Finished Story in the Past

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-006",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "过去时讲述经历",
  "titleEnglish": "Tell a Finished Story in the Past",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "用一般过去时讲有明确过去时间的经历",
    "用did问句和didn't否定复述事件"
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
  "markdown": "朋友谈上周六的城市自行车活动。注意规则动词与went、took等常见不规则过去式。"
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
      "name": "Lena"
    },
    {
      "id": "b",
      "name": "Rob"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "How was your bike ride last Saturday? Did you go all the way to the lake?",
      "chinese": "上周六骑行怎样？去到湖边了吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, we went there in the morning. We took the quiet path beside the river and stopped at a small bridge.",
      "chinese": "去了，上午走河旁安静小路，在小桥停。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Did you take lunch with you, or did you buy something near the lake?",
      "chinese": "带午饭还是湖边买？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I packed sandwiches, but Mia bought soup at the cafe. We didn't stay outside for lunch because it rained.",
      "chinese": "我装了三明治，米娅买汤，下雨没户外吃。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That sounds like a good day despite the rain. What happened after lunch?",
      "chinese": "尽管下雨也不错，午后呢？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "We visited the little museum and returned by train. I enjoyed the ride, and I learned a new route home.",
      "chinese": "参观小馆，火车回，喜欢骑行也学新回家路。"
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
  "explanation": "last Saturday把经历放在已结束的过去，用went/took/stopped等过去式。规则动词常-ed，不规则需结合语境记，如go→went。did提问或didn’t否定后用原形：Did you take? We didn’t stay。was/were是be自己的过去式，How was…?不再加did。讲故事可用after lunch等顺序词，不能把每个过去式都机械改成-ed。",
  "examples": [
    {
      "english": "We went to the lake last Saturday.",
      "chinese": "上周六我们去了湖边。"
    },
    {
      "english": "Did you take lunch with you?",
      "chinese": "你带午饭了吗？"
    },
    {
      "english": "We didn't stay outside.",
      "chinese": "我们没待在外面。"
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
  "prompt": "哪句正确询问是否乘火车回家？",
  "choices": [
    {
      "id": "option-1",
      "text": "Did you returned by train?"
    },
    {
      "id": "option-2",
      "text": "Did you return by train?"
    },
    {
      "id": "option-3",
      "text": "Do you returned by train?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "过去问句由did表达过去，后面return用原形，不能重复用returned。do returned时态结构不一致；原文也明确午后乘火车返回。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么他们没在户外吃午饭？",
  "choices": [
    {
      "id": "option-1",
      "text": "They forgot all their food"
    },
    {
      "id": "option-2",
      "text": "The museum had no cafe"
    },
    {
      "id": "option-3",
      "text": "It rained"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Rob说没在外面吃是because it rained，带食物与买汤都有发生。没有证据说忘带或博物馆无咖啡馆，理解因果后再用过去否定复述。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "按上午路线、午餐变化、午后活动顺序写这次上周六经历，至少含三个过去动词和一个didn't句。区分谁带食物谁买汤，不只把所有动词加ed。",
  "successCriteria": [
    "过去时间一致",
    "规则不规则正确",
    "因果顺序完整"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Last Saturday we went to the lake along the river path and stopped at a bridge. I took sandwiches, while Mia bought soup. We didn't eat outside because it rained. After lunch, we visited the museum and returned by train. The trip taught me a new route home.",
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
  "prompt": "用三个时间提示录一段上周末虚构经历，再问伙伴Did you…? 回听问句后的动词是否原形。",
  "successCriteria": [
    "经历有先后",
    "过去式可理解",
    "did后原形"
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
  "prompt": "新情境：你昨天参加修理咖啡馆，带旧灯、学换灯泡，没买新灯，之后步行回家。写经历并向朋友提一个过去问句，不沿用湖边行程。",
  "successCriteria": [
    "修理活动新故事",
    "过去否定正确",
    "问题可回答"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Yesterday I took an old lamp to the repair cafe. A volunteer showed me how to change the bulb, and I tested it there. I didn't buy a new lamp because the old one worked again. I walked home feeling pleased. Did you repair anything useful last weekend?",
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
  "markdown": "离开对话回答：did后用take还是took？last Saturday为什么用过去时？核对原形take与结束的过去时间。明天不看例句讲一件昨天小事，含went、一个规则动词和didn't句，再录一个Did you…?问题。先核事件是否已结束，再核每个动词；不要因想表达过去就给did后的动词再加过去词尾。"
}
```
