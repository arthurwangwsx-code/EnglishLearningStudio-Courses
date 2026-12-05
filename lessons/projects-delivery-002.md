# 说出截止日期 · State a Deadline and What Is Due

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-002",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "说出截止日期",
  "titleEnglish": "State a Deadline and What Is Due",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "用by说明明确截止并匹配交付物",
    "区分草稿检查与最终使用的日期"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading"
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
  "markdown": "虚构成人学习活动节目单制作，日期只作本例计划。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Two deadlines for two different versions\n\nThe activity team needs a draft programme by Wednesday at noon. The organiser will check the speaker names that afternoon. The final programme is due by Friday at ten in the morning. Visitors will use it at the Saturday event. Wednesday is the draft deadline, not the final deadline. Each message should say which version is due and at what time.\n\n活动组周三午前要节目单草稿，组织者午后核讲者名；最终版周五上午十点前交，周六活动用。周三是草稿截止非最终版。消息说清哪版何时交。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "by Wednesday at noon指不迟于周三中午，is due by…说明交付截止。draft与final是不同版本，不把周六使用日当可拖到才交的时间。that afternoon回指周三午后核名，what is due与when is due要配对；只报Friday而没版次时点可能不足以协作。",
  "examples": [
    {
      "english": "The draft is due by Wednesday noon.",
      "chinese": "草稿周三午前交。"
    },
    {
      "english": "The final version is due by Friday at ten.",
      "chinese": "最终版周五十点前交。"
    },
    {
      "english": "The event is Saturday, after both deadlines.",
      "chinese": "活动周六，在两截止之后。"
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
  "prompt": "周三中午前要交什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The draft programme"
    },
    {
      "id": "option-2",
      "text": "The final programme after the event"
    },
    {
      "id": "option-3",
      "text": "Nothing until Saturday"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "课文明说draft周三午前，之后组织者核姓名，最终版周五十点。活动周六是使用时间不能取代前面制作检查交付截止，版次与日期需一起理解。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "最终版何时截止？",
  "choices": [
    {
      "id": "option-1",
      "text": "Wednesday afternoon"
    },
    {
      "id": "option-2",
      "text": "Friday at ten in the morning"
    },
    {
      "id": "option-3",
      "text": "Saturday after visitors leave"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "最终版明确周五上午十点前，周三午后是核草稿，不是最终交付。周六活动更不能当活动结束后才交的依据，顺序决定是否赶得上使用。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给团队的时间说明，含周三午前草稿、当午后核名、周五早十点前最终版、周六使用。每个时间匹配正确动作与版本，不笼统说周末前。",
  "successCriteria": [
    "两版本截止准确",
    "核名在草稿后",
    "使用日非交付日"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please send the draft programme by Wednesday noon. The organiser will check the speaker names that afternoon. The final version is due by ten on Friday morning, ready for visitors to use at Saturday's event.",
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
  "prompt": "伙伴问周六活动能否周六才开始交草稿，你用两个截止解释正确顺序。",
  "successCriteria": [
    "by读清",
    "草稿最终分开",
    "时点动作配对"
  ],
  "referenceTurnIds": []
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：成人展览标签周二下午三点前交草稿，当晚核作者名，周四午前最终版，周五布展用。写时间说明，不沿用周三周五节目单。",
  "successCriteria": [
    "周二三点草稿",
    "晚核周四午前最终",
    "周五用途"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The label draft is due by three on Tuesday afternoon. The team will check the artists' names that evening. Please send the final version by Thursday noon so it is ready for the exhibition setup on Friday.",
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
  "markdown": "闭书回答：by noon是最晚中午还是只能中午才开始？周六使用为何不等于周六才交草稿？核对最晚界限，前面还需核名与最终版。明天用展签时间表重述，先版次再截止。如果同伴仍混淆，重复整条动作时间组合，而不是只提高音量报星期。"
}
```
