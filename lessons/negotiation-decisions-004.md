# 提出一个替代选择 · Suggest One Relevant Alternative

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-004",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "提出一个替代选择",
  "titleEnglish": "Suggest One Relevant Alternative",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "用简单表达提出与需求相关的备选",
    "先核可调整条件而不替对方决定"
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
  "markdown": "虚构成人读书活动场地讨论，房间和时段只在故事中可用。"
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
      "name": "Ari"
    },
    {
      "id": "b",
      "name": "Bo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Room A is not available on Saturday. We need space for eight adults.",
      "chinese": "周六A室不可，要八成人空间。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "How about Room C? It has space for ten and is available that afternoon.",
      "chinese": "C室呢，容十，午后可。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Does it have a table for our books? That is important for the activity.",
      "chinese": "有放书桌吗，活动必需。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Yes, it has a large table. Would you like to consider that room?",
      "chinese": "有大桌，想考虑吗？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Yes, Room C sounds suitable. Let's check the afternoon time before we choose.",
      "chinese": "看似合适，选前核午后具体时间。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Good idea. This is an alternative to check, not a confirmed booking yet.",
      "chinese": "好，是待核备选非已订。"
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
  "explanation": "How about…?简短提替代，has space for ten说明容量，Would you like to consider…?给对方选择。sounds suitable是初步判断，before we choose仍需具体时点。相关备选要保八人及书桌等用途，不是任何空房都行；available afternoon也不自动等于顾客已同意预订。",
  "examples": [
    {
      "english": "How about Room C?",
      "chinese": "C室怎么样？"
    },
    {
      "english": "It has space for ten and a large table.",
      "chinese": "容十且有大桌。"
    },
    {
      "english": "Let's check the time before we choose.",
      "chinese": "选前核时间。"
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
  "prompt": "C室为什么值得考虑？",
  "choices": [
    {
      "id": "option-1",
      "text": "It ignores the need for eight people"
    },
    {
      "id": "option-2",
      "text": "It has enough space and the needed table"
    },
    {
      "id": "option-3",
      "text": "It is already booked by Ari"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "C容十足八且有大桌，回应具体用途，午后时点还核。可考虑不代表已经预订，不能把提出替代当对方已选择，或忽视人数需求。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "下一步是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Check the specific afternoon time before choosing"
    },
    {
      "id": "option-2",
      "text": "Call it a final booking without asking"
    },
    {
      "id": "option-3",
      "text": "Remove the book table because it is unimportant"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ari明确要核午后时点再选，书桌已说重要不能删。前面容量桌面适合只是部分条件，最终选择还要时间符合，而非流程一提就完成。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "提出C室替代，说明十人容量大桌适合八人读书活动，请对方考虑，核午后具体时点后再选，当前不说已订。",
  "successCriteria": [
    "替代理由相关",
    "邀请选择",
    "时间核后再定"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "How about Room C for the reading event? It has space for ten and a large table, so it may suit eight adults with books. Would you like to consider it? Let's check the afternoon time before choosing; nothing is booked yet.",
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
  "prompt": "伙伴提出一个原选项不可用，你先复述必须需求，再给一个具体备选和待核点。",
  "successCriteria": [
    "不乱给选项",
    "有相关依据",
    "不代替决定"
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
  "prompt": "新情境：成人写作活动周日B室不可，需六人和白板；D室容八有白板、上午可，具体时点待核。写替代建议，不沿用十人大桌。",
  "successCriteria": [
    "六人八容量白板",
    "周日上午具体待核",
    "建议非预订"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "How about Room D on Sunday morning? It has space for eight and a whiteboard, so it may suit our six-person writing activity. Shall we check the exact morning time before deciding? This is an option to consider, not a booking yet.",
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
  "markdown": "闭书回答：备选相关性只看有没有空房吗？听起来合适等于已预订吗？核对还需人数桌子用途，不等。明天换六人写作白板提出一个备选，补具体时点核查。提出选择应减少对方判断负担，给简短理由和未知点，而不是把任意替代说得与原需求完全一样。"
}
```
