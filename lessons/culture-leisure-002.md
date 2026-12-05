# 说出星期与活动时间 · Days of the Week and Club Times

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-002",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "说出星期与活动时间",
  "titleEnglish": "Days of the Week and Club Times",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "准确说出活动星期和开始时间",
    "区分每周安排与本周例外"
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
  "markdown": "阅读虚构社区活动板，时间不是现实课程表。注意一项临时变动。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## This week's club board\n\nThe reading club usually meets on Tuesday at six. This week, it meets on Wednesday at the same time because the room is not available on Tuesday. The drawing group meets on Saturday at ten in the morning. It has not changed. Mei wants to read with the club, so she writes 'Wednesday, six in the evening' in her diary for this week.\n\n读书会通常周二六点，本周房间周二不可用，改周三同时间。绘画组周六上午十点，没变。Mei想读书，本周日记记周三晚六。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "on接星期，at接钟点；in the morning与in the evening标早晚。usually说明常态，this week说明当前例外，at the same time是钟点没改，不是星期也没改。has not changed只适用绘画组，不能扩到整张活动板。记录约定时把活动名、星期、钟点和例外范围一起保留。",
  "examples": [
    {
      "english": "We usually meet on Tuesday at six.",
      "chinese": "通常周二六点见。"
    },
    {
      "english": "This week, we meet on Wednesday instead.",
      "chinese": "本周改周三。"
    },
    {
      "english": "The drawing group is at ten in the morning.",
      "chinese": "绘画组上午十点。"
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
  "prompt": "Mei本周读书会应记什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Tuesday ten in the morning"
    },
    {
      "id": "option-2",
      "text": "Wednesday six in the evening"
    },
    {
      "id": "option-3",
      "text": "Saturday six in the evening"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "本周例外改周三，但钟点仍六点，Mei明确记晚间。周二是通常安排，周六十点属绘画，不能用其他行的信息混成新时间。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项没改变？",
  "choices": [
    {
      "id": "option-1",
      "text": "The drawing group on Saturday morning"
    },
    {
      "id": "option-2",
      "text": "The reading club's day this week"
    },
    {
      "id": "option-3",
      "text": "Every booking in the town"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "绘画组周六上午十点不变，读书会星期有改。has not changed的对象是一项活动，不是全城所有约定，范围应按句中主语理解。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给想读书的朋友写本周提醒，先说常态周二晚六，再说本周周三同钟点及原因，最后注明绘画周六上午十点未变，不把两个活动合在一个时间。",
  "successCriteria": [
    "常态与例外",
    "房间原因",
    "绘画另列"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The reading club usually meets on Tuesday at six in the evening. This week it is on Wednesday at six because the room isn't available on Tuesday. The drawing group is still on Saturday at ten in the morning.",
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
  "prompt": "读一个通常时段，再宣布本周只改星期不改钟点，请同伴复述。",
  "successCriteria": [
    "on与at区别",
    "早晚清楚",
    "例外只属对应活动"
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
  "prompt": "新情境：音乐组通常周五七点晚，本周改周四六点晚；电影组周日三点下午未改。写提醒，星期与钟点都核对，不沿用读书会同时间规则。",
  "successCriteria": [
    "音乐周五七改周四六",
    "电影周日下午三不变",
    "两种变化不漏"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The music group usually meets on Friday at seven in the evening. This week it changes to Thursday at six in the evening. Both the day and the time change. The film group is still on Sunday at three in the afternoon.",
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
  "markdown": "不看活动板回答：same time在本题是否也表示same day？哪组没改？核对钟点相同但星期改，绘画组未改。把常态与本周各写一行再读给朋友。明天用音乐组新数据练习，检查星期和钟点两个字段，别因为一项没改就忽略另一项，也不把活动板当真实课程安排。"
}
```
