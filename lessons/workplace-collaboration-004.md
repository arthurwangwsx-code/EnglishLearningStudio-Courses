# 确认上班时间 · Checking Your Start Time

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-004",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "确认上班时间",
  "titleEnglish": "Checking Your Start Time",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "核对通常工作时段与首日例外",
    "区分集合时间与日常班表"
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
  "markdown": "虚构团队班表，用于日程沟通，不陈述劳动法律、薪酬或真实公司制度。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A first-day exception\n\nThe design team's usual hours in this story are nine to five, Monday to Thursday. On Friday, the team starts at eight thirty and finishes at four thirty. New colleague Jo has a first-day welcome on Monday at nine fifteen, but should arrive at reception at nine. The welcome time is not a later start for every Monday. Jo asks for a written copy of the schedule to check the details.\n\n本故事设计组周一至四通常九至五，周五八点半至四点半。Jo首日周一九点十五欢迎会，但九点到接待；欢迎会不代表每周一可晚到。Jo索书面表核对。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "usual hours表示本故事通常班表，first-day welcome是一次安排。arrive at nine与welcome at nine fifteen对应到场和活动两个事件。Monday to Thursday是星期范围，on Friday引例外，finishes at说明结束。不要从一次欢迎会推出永久改班，也不把虚构时间当实际劳动标准；涉及自己的工作应核实际安排。",
  "examples": [
    {
      "english": "Our usual hours are nine to five in this schedule.",
      "chinese": "此表通常九至五。"
    },
    {
      "english": "Please arrive at nine for the nine-fifteen welcome.",
      "chinese": "九点到参加九点十五欢迎。"
    },
    {
      "english": "Friday starts earlier than the other listed days.",
      "chinese": "本表周五比另列日早。"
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
  "prompt": "Jo首日几点到接待处？",
  "choices": [
    {
      "id": "option-1",
      "text": "Nine"
    },
    {
      "id": "option-2",
      "text": "Nine fifteen"
    },
    {
      "id": "option-3",
      "text": "Every Friday at five"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "九点到场、九点十五欢迎，两者不同。欢迎活动的钟点不能取代到场要求，周五另有通常时段也不对应这次周一报到。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周五何时结束？",
  "choices": [
    {
      "id": "option-1",
      "text": "Five thirty"
    },
    {
      "id": "option-2",
      "text": "Four thirty"
    },
    {
      "id": "option-3",
      "text": "Nine fifteen"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "周五明确八点半至四点半，不应套周一至四五点结束。九点十五是首日欢迎会，也不是任何一天的结束时刻。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Jo写班表确认，复述周一至四九至五、周五八点半至四点半、首日周一九点到九点十五欢迎，询问有变动如何通知，不作法律或薪酬推论。",
  "successCriteria": [
    "常态与周五例外",
    "首日到场活动分开",
    "变动联络问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm the usual nine-to-five hours from Monday to Thursday and eight thirty to four thirty on Friday. On my first Monday, I'll arrive at reception at nine for the nine-fifteen welcome. How will you tell me if this schedule changes?",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "读一份合成班表，分别说常态、星期例外和一次首日活动，再请同伴复述。",
  "successCriteria": [
    "三个范围不混用",
    "开始结束明确",
    "不推真实制度"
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
  "prompt": "新情境：虚构志愿队通常周末十至四，本周六说明会十点半但需十点十五到，周日不变。写确认，不能把本周六到场时间推成每周常态。",
  "successCriteria": [
    "通常十至四",
    "本周六十点十五到十点半会",
    "周日不变"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The volunteer schedule is usually ten to four at weekends. This Saturday, I'll arrive at ten fifteen for the ten-thirty introduction. I understand that is a one-day arrangement, not a new time for every weekend. Sunday stays unchanged. Please confirm those details.",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看班表回答：欢迎会九点十五等于Jo九点十五才到吗？首日活动是否每周常态？核对九点到、不是。把星期范围、一次例外、到场和活动各写清楚。明天换志愿队表格，保留书面核对问题；本故事只训练工作时间语言，不代表真实劳动法、工资计算或任何雇主承诺。"
}
```
