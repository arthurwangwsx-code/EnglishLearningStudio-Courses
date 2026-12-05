# 确认日期与人数 · Dates, Guests and Nights

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-002",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "确认日期与人数",
  "titleEnglish": "Dates, Guests and Nights",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "准确确认入住退房日期与人数",
    "根据日期计算住宿晚数"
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
  "markdown": "阅读虚构酒店确认消息。日期用于语言与夜数计算，不是真实预订。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Check the dates before you reply\n\nThe booking message says: 'Two adults, one room. Check-in: 14 May. Check-out: 17 May. Three nights.' Ina checks the dates with her travel partner. They arrive on the fourteenth and leave the room on the seventeenth. They do not need two rooms. The message does not say the arrival time, so Ina asks about check-in hours before travelling.\n\n预订消息：两成人一间，五月十四入住、十七退房，共三晚。Ina与同行者核对十四到、十七离开房间，不需两间。没写到达时间，因此出发前询问入住办理时段。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "check-in入住，check-out退房；日期from 14 to 17 May在本题对应三晚，不是把两头日期都算作住宿夜。two adults是人数，one room是房间数，两个维度不能混用。the fourteenth是十四日，the seventeenth是十七日。日期确认不自动说明几点可进房间，check-in hours需要另问。",
  "examples": [
    {
      "english": "We check in on the fourteenth of May.",
      "chinese": "我们五月十四入住。"
    },
    {
      "english": "We check out on the seventeenth.",
      "chinese": "我们十七日退房。"
    },
    {
      "english": "One room for two adults, please.",
      "chinese": "一间房，两位成人。"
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
  "prompt": "这次预订几晚几间？",
  "choices": [
    {
      "id": "option-1",
      "text": "Four nights, two rooms"
    },
    {
      "id": "option-2",
      "text": "Three nights, one room"
    },
    {
      "id": "option-3",
      "text": "Two nights, three rooms"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "14住到17离开，对应14、15、16三晚，消息还明确one room。两位成人不是两间房，夜数也不是两端日期数字相加。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项仍需询问？",
  "choices": [
    {
      "id": "option-1",
      "text": "The check-in hours"
    },
    {
      "id": "option-2",
      "text": "Whether there are two adults"
    },
    {
      "id": "option-3",
      "text": "The check-out date already written"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料已有两成人和17日退房，但没有办理入住时段。到达日期不说明具体时间，更不能由日期直接推断任何时刻都能拿到房间。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ina回复确认，两成人一间、五月十四至十七、三晚，再问可办理入住的时段，不自行加入抵达钟点或早到可进房的承诺。",
  "successCriteria": [
    "人数房数准确",
    "日期三晚一致",
    "办理时段问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm one room for two adults, checking in on 14 May and checking out on 17 May, for three nights. Could you tell us the check-in hours? We haven't confirmed our arrival time yet.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "读出预订日期与人数房数，再让同伴问一次夜数并说明计算。",
  "successCriteria": [
    "日期读法清楚",
    "房与人数分开",
    "夜数依据正确"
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
  "prompt": "新情境：虚构客房预订两位成人两间，六月二日入住、四日退房，两晚。写确认并询问退房时刻，不沿用一间或三晚的信息。",
  "successCriteria": [
    "两成人两间",
    "六月二至四两晚",
    "退房时间询问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please confirm two rooms for two adults, from 2 June to 4 June, for two nights. Could you tell us the check-out time? We would like to plan our departure after confirming that detail.",
  "minimumWords": 30,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上消息回答：五月十四到十七为何三晚？两成人是否必定两间房？核对住宿十四十五十六三夜，人数与房数独立。把日期、夜数、人数、房数分开复述。明天用六月新数据练习，最后提出一个具体钟点问题；不要把已知日期当成入住或退房小时也已确认。"
}
```
