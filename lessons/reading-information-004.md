# 读取简单表格 · Use Rows and Columns in a Table

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-004",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "读取简单表格",
  "titleEnglish": "Use Rows and Columns in a Table",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "交叉定位表格行列取值",
    "读取单位与比较基础时段"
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
  "markdown": "虚构成人中心周末活动表，金额为单次英镑，不代表订阅或真实价格。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Choose One Saturday Activity\n\nThe table lists three Saturday activities at the adult centre. Drawing starts at ten, lasts one hour and costs six pounds. Gardening starts at eleven, lasts two hours and costs four pounds. Board games start at two in the afternoon, last one hour and are free. The cost is per person for one session. Materials are included. You have time from ten until twelve, so check both the start and duration before choosing.\n\n周六绘画十点起一小时六镑；园艺十一点起两小时四镑；桌游下午两点起一小时免费。价格每人单次含材料。你十至十二点有空，要同时看开始与时长。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/reading-information-004.png",
  "alt": "成人中心周六表：绘画10点1小时6英镑，园艺11点2小时4英镑，桌游14点1小时0英镑；价格为每人单次含材料。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "row行找活动，column列找Start/Hours/GBP，再在交叉处取值。一个数字要连列标题与单位：2在Hours是两小时，14:00是下午两点，不能混为价格。per person per session说明价格范围。结束时间需开始加时长，园艺十一加二为十三，虽开始在空闲内却结束超出十二。",
  "examples": [
    {
      "english": "Drawing costs six pounds per session.",
      "chinese": "绘画每次六镑。"
    },
    {
      "english": "Gardening lasts two hours.",
      "chinese": "园艺持续两小时。"
    },
    {
      "english": "It starts at eleven and ends at one.",
      "chinese": "十一点开始，一点结束。"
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
  "prompt": "十点至十二点有空，哪项完整时段合适？",
  "choices": [
    {
      "id": "option-1",
      "text": "Gardening, because it starts before twelve"
    },
    {
      "id": "option-2",
      "text": "Drawing, from ten to eleven"
    },
    {
      "id": "option-3",
      "text": "Board games, from ten to eleven"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "绘画十到十一完全在空闲内。园艺十一到十三超出，桌游十四点开始；不能只看开始时间或把同行别列数字错套活动。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "表中园艺的4指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Four people are required"
    },
    {
      "id": "option-2",
      "text": "Four hours"
    },
    {
      "id": "option-3",
      "text": "Four pounds per person for one session"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "4位于GBP列，结合表说明为每人单次英镑价格，不是人数或时长。行列交叉与单位共同定义数值，脱离标题的数字无法直接解释。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给朋友写选择建议，报绘画完整时段价格、园艺为何超空闲、桌游免费但时间不合。明确价格每人单次，不把免费当符合一切需求。",
  "successCriteria": [
    "行列单位准确",
    "结束时间计算正确",
    "建议连空闲时段"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Drawing fits our ten-to-twelve free time: it runs from ten to eleven and costs six pounds each for one session. Gardening ends at one, so it is too late. Board games are free, but they start at two in the afternoon.",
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
  "prompt": "看表回答一项开始、时长、价格，再计算其结束时间。说明你定位了哪行哪列。",
  "successCriteria": [
    "不串行列",
    "单位齐全",
    "结束时间正确"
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
  "prompt": "新情境：周日表中合唱九点两小时五欧元，陶艺十点一小时八欧元；你十点才到、十二点前离开。写合适选择与价格单位，不沿用英镑或周六活动。",
  "successCriteria": [
    "新表数据正确",
    "到离时间参与选择",
    "欧元单次明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Choose pottery on Sunday. It starts at ten, lasts one hour and costs eight euros per person for one session. You'll arrive in time and finish before twelve. Choir begins at nine, before you get there, even though it ends at eleven.",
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
  "markdown": "遮表回答：数字4没列标题能确定意义吗？活动开始在空闲内就一定完整可参加吗？核对不能与不一定。明天画新三行四列表，练先找行再找列再说单位。也问结束时间怎样算；开始加时长。读取表格不是只抄最近的数字，应让每个值与对象、单位、适用范围一起进入答案。"
}
```
