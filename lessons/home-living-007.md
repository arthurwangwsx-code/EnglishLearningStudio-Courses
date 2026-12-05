# 比较租房条件 · Which Flat Fits?

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-007",
  "revision": 2,
  "categoryId": "home-living",
  "title": "比较租房条件",
  "titleEnglish": "Which Flat Fits?",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "比较费用与通勤条件",
    "根据明确需求选择而非只看单一优点"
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
  "markdown": "Mina比较两套虚构房源。所列价格仅用于英语练习，不能代表真实市场或合同费用。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Mina's shortlist\n\nMina can spend up to £900 a month on rent before bills. Oak Flat costs £860. It is quieter and larger than Pine Flat, but the bus journey to her workplace takes forty minutes. Pine Flat costs £820, and she can walk to work in fifteen minutes. However, it faces a busy road. Neither price includes electricity. Mina works early shifts and needs to sleep before ten. She wants to visit Pine Flat in the evening before deciding how noisy it is.\n\nMina的月租预算上限是900英镑，另付账单。Oak月租860，更安静、更大，但公交上班需40分钟。Pine月租820，步行上班15分钟，但朝向繁忙道路。两者均不含电费。Mina上早班，需要十点前入睡；她想晚上去Pine看看噪声后再决定。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "比较两个对象时可用quieter than、larger than、cheaper than，注意than后跟比较对象。but和however引出取舍，不能只读优点而忽略转折。up to £900表示不超过900的租金预算，before bills表示账单另算。Neither price includes…说明两者都不包含；更便宜不代表全部支出必定更低。",
  "examples": [
    {
      "english": "Oak is larger than Pine.",
      "chinese": "Oak比Pine更大。"
    },
    {
      "english": "Pine is cheaper, but it faces a busy road.",
      "chinese": "Pine更便宜，但朝向繁忙道路。"
    },
    {
      "english": "Neither price includes electricity.",
      "chinese": "两个价格都不含电费。"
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
  "prompt": "Mina还需要确认Pine的什么信息？",
  "choices": [
    {
      "id": "option-1",
      "text": "Whether evening noise affects sleep"
    },
    {
      "id": "option-2",
      "text": "Whether its rent is £820"
    },
    {
      "id": "option-3",
      "text": "Whether it is larger than Oak"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Pine朝向繁忙道路，而Mina早班需要早睡，因此她计划晚上了解噪声。租金已明确，原文还说Oak更大，并非需要猜测Pine是否更大。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项比较有依据？",
  "choices": [
    {
      "id": "option-1",
      "text": "Oak has the shorter journey."
    },
    {
      "id": "option-2",
      "text": "Pine is cheaper before bills."
    },
    {
      "id": "option-3",
      "text": "Both prices include electricity."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Pine的820低于Oak的860，这是另计账单前的租金比较。Oak通勤更长，两个价格都不含电费，不能将租金数字当成所有费用。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给Mina写建议，比较两套房的租金和通勤，再说明为何先确认晚间噪声。你可以建议看房，但不能断言Pine一定安静或给出材料没有的电费金额。",
  "successCriteria": [
    "租金比较正确",
    "通勤比较正确",
    "保留噪声待确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Pine is cheaper than Oak, and the walk to work is much shorter. However, it faces a busy road. Because you need to sleep early, visit it in the evening before choosing. Remember that electricity costs extra in both flats.",
  "minimumWords": 35,
  "maximumWords": 70
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用一分钟比较两种居住选择，先说两个可量化差别，再说一项需要确认的信息。",
  "successCriteria": [
    "至少两个比较句",
    "指出个人需求",
    "区分事实与未知"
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
  "prompt": "新情境：社区课A收费30、步行十分钟、晚上八点结束；B收费20、坐车四十分钟、九点半结束。你需九点前到家。用英语比较并建议下一步确认的信息，不沿用房租情境。",
  "successCriteria": [
    "费用和结束时间比较",
    "考虑九点回家",
    "不假设未知回程时长"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Course B is cheaper, but it finishes at nine thirty, which is too late for you. Course A ends earlier and is closer. I would check how long the walk home takes before booking Course A, so you can be home before nine.",
  "minimumWords": 35,
  "maximumWords": 70
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆两套房：哪套租金低？哪套更安静？分别是Pine和Oak。为什么还不能只根据租金选择？说明早睡、通勤和额外账单中的两个因素。再写一句含than的比较和一句含however的取舍。隔一天换成课程或交通选项，用两个事实加一个待确认问题作决定；不要把更便宜自动理解为更合适，也不要替材料补上不存在的费用。"
}
```
