# 说明工作日程 · Describe a Simple Working Day

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-003",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "说明工作日程",
  "titleEnglish": "Describe a Simple Working Day",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "按时间介绍日程而不堆无序事项",
    "用at与from…to说明时点和时段"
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
  "markdown": "虚构展览助理介绍周一安排，便于同事找合适的沟通时间。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## When you can find me on Monday\n\nOn Monday, I start at nine. From nine to ten, I check the exhibition labels at my desk. At ten thirty, I meet the guide team in Room B. After lunch, I help at reception from one to three. I finish at four. If you need to discuss a label, the first hour is the best time to find me at my desk.\n\n周一九点开始，九至十点桌边核展签，十点半B室见导览组，午后一至三点前台帮忙，四点结束。要谈展签，第一小时最适合桌边找。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "at接具体时点，from…to给起止，after lunch是顺序背景不必虚构午餐几点。On Monday给日期范围，at my desk与in Room B表位置。日程汇报应把时间和动作配对，也可说明何时便于找人；没列出的空档不能直接当作对所有人的可预约承诺。",
  "examples": [
    {
      "english": "I start at nine on Monday.",
      "chinese": "周一九点开始。"
    },
    {
      "english": "From one to three, I help at reception.",
      "chinese": "一至三点前台帮忙。"
    },
    {
      "english": "At ten thirty, I meet the guide team in Room B.",
      "chinese": "十点半B室见导览组。"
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
  "prompt": "何时最适合桌边谈展签？",
  "choices": [
    {
      "id": "option-1",
      "text": "From nine to ten"
    },
    {
      "id": "option-2",
      "text": "From one to three at reception"
    },
    {
      "id": "option-3",
      "text": "After four when work has finished"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "课文直接说第一小时在桌边核展签最合适，即九至十点。午后在前台，四点已结束，不能因为这些时段也出现就忽略地点与任务。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "from one to three给什么信息？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only a room number"
    },
    {
      "id": "option-2",
      "text": "A start and end time"
    },
    {
      "id": "option-3",
      "text": "The name of the guide team"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "from…to这里给一至三点时段，帮助读者把前台工作与时间配对。不是房间或团队名称，判断要看紧邻动词及时间表达而非只认数字。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同事写周一日程，包含九点开工、九至十核展签、十点半B室导览会、午后一至三前台、四点结束，并指出谈展签适合第一小时。",
  "successCriteria": [
    "时间动作配对",
    "地点清楚",
    "沟通窗口有依据"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "On Monday, I start at nine and check labels at my desk until ten. I meet the guide team in Room B at ten thirty. After lunch, I'm at reception from one to three. I finish at four. Please discuss labels with me in the first hour.",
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
  "prompt": "口头介绍日程，伙伴问一点在哪、谈展签何时好，用完整句回答。",
  "successCriteria": [
    "顺序清楚",
    "时点时段区分",
    "不乱填空档"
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
  "prompt": "新情境：周三你八点半开始，八点半至九点半准备讲义，十点A室培训，午后二至四点答疑，四点半结束。写简短日程，不补未给出的午餐时间。",
  "successCriteria": [
    "新时点对应任务",
    "A室准确",
    "未知不乱补"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "On Wednesday, I start at eight thirty and prepare workbooks until nine thirty. At ten, I lead training in Room A. After lunch, I answer questions from two to four. I finish at four thirty. The first hour is for workbook preparation.",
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
  "markdown": "闭书回答：at ten thirty与from one to three有何不同？未列日程空档是否自动可预约？核对前者时点后者时段，不自动。明天把周三安排按时间重建，再与同伴核地点。用日程帮助别人找到你，不靠把未知午餐或空档写成精确时间来制造完整感。"
}
```
