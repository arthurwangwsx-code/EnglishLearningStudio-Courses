# 基础疑问句与否定句 · Ask and Answer Simple Questions

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-004",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "基础疑问句与否定句",
  "titleEnglish": "Ask and Answer Simple Questions",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "区分be问句与do does问句",
    "用don't doesn't作习惯否定"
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
  "markdown": "两位成人报名周末游泳课程，问工作日与周末空闲情况。只练语言，课程安排为虚构信息。"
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
      "name": "Tess"
    },
    {
      "id": "b",
      "name": "Marco"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Are you free on Saturday morning, Marco?",
      "chinese": "马可，你周六早上有空吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, I am. Do you go to the pool every week?",
      "chinese": "有。你每周去泳池吗？"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I do, but I don't swim on Mondays. The pool is busy then.",
      "chinese": "去，但周一不游，那天人多。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Does your sister come with you?",
      "chinese": "你姐姐和你一起吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "No, she doesn't. She works on Saturdays, and she isn't free in the morning.",
      "chinese": "不，她周六工作，早上没空。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Then let's ask about the class for two people. We don't need three places.",
      "chinese": "那问两人班级，不需要三个名额。"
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
  "explanation": "形容词free跟be，问Are you free?，否定She isn’t free。实义动词go/work的一般现在时问句用do/does，否定用don’t/doesn’t，后面动词恢复原形：Does she work? 不是Does she works? 简短回答与问题助动词一致，Yes, I am或No, she doesn’t，不能不看句型统一回答yes I do。",
  "examples": [
    {
      "english": "Are you free on Saturday?",
      "chinese": "你周六有空吗？"
    },
    {
      "english": "Does she work on Saturdays?",
      "chinese": "她周六工作吗？"
    },
    {
      "english": "She doesn't come with us.",
      "chinese": "她不和我们一起来。"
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
  "prompt": "哪句正确询问姐姐是否工作？",
  "choices": [
    {
      "id": "option-1",
      "text": "Does she works on Saturdays?"
    },
    {
      "id": "option-2",
      "text": "Does she work on Saturdays?"
    },
    {
      "id": "option-3",
      "text": "Is she work on Saturdays?"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "work是实义动词，用does提问后保留原形work，第三人称变化由does承担。直接is加work不构成本课的习惯问句，works会重复标记单数。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么只需两名额？",
  "choices": [
    {
      "id": "option-1",
      "text": "The sister is free and needs the third place"
    },
    {
      "id": "option-2",
      "text": "The pool is closed every Saturday"
    },
    {
      "id": "option-3",
      "text": "The sister works on Saturdays and doesn't join them"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "姐姐周六工作不参加，两位对话人去，所以不订三位。原文只说周一人多，没说周六关门；理解否定句须联系实际参与者。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给课程管理员写说明，你周六有空、每周去泳池但周一不去；姐姐周六工作不参加，只问两位。至少包含一个be句和一个doesn't或don't否定句。",
  "successCriteria": [
    "两位需求准确",
    "否定动词原形",
    "be句完整"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I am free on Saturday morning. I go to the pool every week, but I don't swim on Mondays. My sister works on Saturdays and doesn't join us. Could you tell me about the class for two people, please?",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "录两个问题：问朋友是否有空，问其家人是否周末工作，再给两种句型各一个简答。",
  "successCriteria": [
    "be与do区分",
    "does后原形",
    "简答助动词匹配"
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
  "prompt": "新情境：朋友周日想去摄影展，你有空但同伴周日不看展。写两问一答段落，问朋友是否准备好、是否常看展，说明只要两张票，不复用泳池日程。",
  "successCriteria": [
    "展览新情境",
    "Are与Do问题正确",
    "否定与人数一致"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Are you ready for the photo exhibition on Sunday? Do you visit exhibitions often? I am free that afternoon. My flatmate doesn't visit galleries on Sundays, so we only need two tickets. Please tell me when you want to meet.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：问free用Are还是Do？Does she后用work还是works？核对Are、work，再自己造两个不同句型。明天把主语换I、she和they，问句否定句各说一次。简答先听问题里的be或do，不靠固定yes句应付；解释不参加时保留真实时间与人数，语法服务于安排而不是只做变形。"
}
```
