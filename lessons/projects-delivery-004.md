# 说明当前任务状态 · Name the Current Status of a Task

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-004",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "说明当前任务状态",
  "titleEnglish": "Name the Current Status of a Task",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用done in progress not started描述当前状态",
    "将状态与具体任务范围对应"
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
  "markdown": "虚构成人活动准备检查，只描述当前事实，不以愿望代替完成。"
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
      "id": "c",
      "name": "Coordinator — Luca"
    },
    {
      "id": "a",
      "name": "Assistant — Eva"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Can you tell me the status of the book table tasks?",
      "chinese": "书桌准备任务状态怎样？"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "The book list is done. I've checked all ten titles.",
      "chinese": "书目好了，十标题全核。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "What about the labels for the table?",
      "chinese": "桌牌标签呢？"
    },
    {
      "id": "turn-04",
      "roleId": "a",
      "english": "They're in progress. I've written the names, but I still need to check the spelling.",
      "chinese": "进行中，名字写了但拼写仍需核。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "And the boxes for carrying the books?",
      "chinese": "运书盒呢？"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "Not started yet. I'll prepare those after the labels are checked.",
      "chinese": "尚未开始，标签核后备盒。"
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
  "explanation": "is done完成，in progress进行中，not started yet尚未开。I've written…but still need…说明为什么不能算标签已完。What about…?换问相关任务，those回指盒子。状态要连对象说，不能因书目一项done就把桌面准备整批全标好，下一步计划也不等于已经执行。",
  "examples": [
    {
      "english": "The book list is done.",
      "chinese": "书目完成。"
    },
    {
      "english": "The labels are in progress; spelling still needs checking.",
      "chinese": "标签进行中，拼写还核。"
    },
    {
      "english": "The boxes haven't been started yet.",
      "chinese": "盒子尚未备。"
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
  "prompt": "哪项已完成？",
  "choices": [
    {
      "id": "option-1",
      "text": "The book list with ten titles checked"
    },
    {
      "id": "option-2",
      "text": "Every label and box"
    },
    {
      "id": "option-3",
      "text": "Preparing boxes before the call"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Eva只说十标题书目已核完，标签拼写仍待核，盒子未开始。不同任务状态不能合并成整体完成，明确范围比只听done这个词更重要。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "标签为何是进行中？",
  "choices": [
    {
      "id": "option-1",
      "text": "No names have been written at all"
    },
    {
      "id": "option-2",
      "text": "Names are written but spelling still needs checking"
    },
    {
      "id": "option-3",
      "text": "All spelling is checked and printed"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她已写名但还核拼写，是有部分进展未达完成。不是全未开始，也不是已核完印好；in progress应能用具体已做与缺项说明。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写书桌准备状态短报，书目十题已核完成、标签名已写拼写待核进行中、盒未开拟核标后备。不要因一项完就说整体都好。",
  "successCriteria": [
    "三状态对象对应",
    "标签已做缺项具体",
    "计划非已完成"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The book list is done, with all ten titles checked. The labels are in progress: names are written, but spelling still needs checking. The boxes haven't been started yet. I'll prepare them after the labels are checked.",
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
  "prompt": "伙伴逐项问状态，你用三类状态及缺项答，不只每项都说快好了。",
  "successCriteria": [
    "状态词准确",
    "具体范围",
    "不以快好代事实"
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
  "prompt": "新情境：成人活动讲者名单八人已核好、介绍页写完但待核姓名、信封未开拟之后备。写三状态短报，不搬书目标签数。",
  "successCriteria": [
    "八名单完成",
    "介绍待核进行中",
    "信封未开始"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The speaker list is done, with all eight names checked. The introduction pages are in progress because the names in that text still need checking. The envelopes haven't been started yet; I'll prepare them after the pages are checked.",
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
  "markdown": "闭书回答：in progress等于没开始吗？某一项done能否说明整项目完？核对不是，也不能。明天用讲者名单介绍页信封说三状态，让伙伴指出每个状态依据。精确进展不是显得悲观，避免把已写完却未核的文本当可交付结果，合作方才能决定如何接续。"
}
```
