# 安排跨时区沟通 · A Meeting Across Two Listed Time Offsets

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-009",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "安排跨时区沟通",
  "titleEnglish": "A Meeting Across Two Listed Time Offsets",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "根据明确日期与UTC偏移核对会议时间",
    "把双方可用性与时区转换分开"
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
  "markdown": "只使用本题合成日历明确给出的UTC偏移，不对应某城市实际夏令时或现行时区。真实会议需核日历日期与当前偏移。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## One meeting, two local clock times\n\nFor a fictional meeting on 12 April, the calendar explicitly lists Team A at UTC+00 and Team B at UTC+08. A proposed nine o'clock morning meeting for A is therefore five in the afternoon for B on the same listed date. The conversion alone does not show whether everyone is free. Team B says its members can attend until five thirty, so the organiser proposes a twenty-minute meeting ending at five twenty for B. Before sending a final invitation, the organiser asks both teams to confirm the date, local start and duration. No city name is used to assume an offset, and this exercise does not claim the same offsets apply to every real date or place.\n\n合成4月12会议日历明示A UTC+00、B UTC+08，A早九就是B同日晚五。换算不等于都有空，B到五点半可用，拟二十分钟B五点二十结束。发最终邀请前核日期、本地开始和时长，不按城市猜偏移，也不称所有日期地点一样。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "UTC+08比UTC+00本题钟点快八小时，09:00加八为17:00，同日；这里仅按已列偏移计算。local time是各自本地钟点，same date保留日期，duration是时长。until five thirty是可用界限，二十分钟会到17:20。转换正确不代表已获参会同意，真实日历偏移需逐次核，不用本题替代现实夏令时查询。",
  "examples": [
    {
      "english": "Nine at UTC+00 is seventeen hundred at the listed UTC+08.",
      "chinese": "所列偏移下九点对应十七点。"
    },
    {
      "english": "Could you confirm the date and your local start time?",
      "chinese": "能核日期与本地开始吗？"
    },
    {
      "english": "A twenty-minute meeting would finish at five twenty for Team B.",
      "chinese": "二十分钟会对B五点二十结束。"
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
  "prompt": "按本题偏移A09:00对应B什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "17:00 on the same listed date"
    },
    {
      "id": "option-2",
      "text": "09:00 everywhere"
    },
    {
      "id": "option-3",
      "text": "01:00 the previous day"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "UTC+08比UTC+00快八小时，9加8得17，未跨午夜仍同日。这里只按明确偏移算，不推出所有地点钟点相同或别的现实日期固定相差。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "17:00二十分钟会结束后到17:30界限还剩多久？",
  "choices": [
    {
      "id": "option-1",
      "text": "Ten minutes"
    },
    {
      "id": "option-2",
      "text": "Thirty minutes"
    },
    {
      "id": "option-3",
      "text": "Eight hours"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "会议17:20结束，到17:30尚十分钟。二十分钟是时长，八小时是两偏移差，不是可用余量；仍需双方确认参加。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给两团队的拟邀请，明确本题4月12、A09:00UTC+00与B17:00UTC+08、二十分钟结束对应A09:20/B17:20，请确认可用，不根据现实城市或夏令时猜测。",
  "successCriteria": [
    "日期偏移本地时间准确",
    "时长结束点",
    "提议待可用性回复"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the fictional 12 April meeting, I propose 09:00 at the listed UTC+00 for Team A and 17:00 at UTC+08 for Team B, on the same date. The meeting would last twenty minutes, ending at 09:20 and 17:20 respectively. Please confirm the date, your local time and availability before I send the final invitation.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "使用本题两个明确偏移报同一会议时间，再问本地时间与可用性，不引用真实城市。",
  "successCriteria": [
    "加八小时正确",
    "日期和时长不漏",
    "换算非同意"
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
  "prompt": "新情境：合成5月3日日历C为UTC+02、D为UTC+05，拟C10:00、三十分钟，D可至14:00。换算D开始结束并写确认请求，只按给定偏移不推现实城市规则。",
  "successCriteria": [
    "D13:00–13:30同日",
    "C10:00–10:30",
    "可用性需确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the fictional 3 May calendar, C is listed at UTC+02 and D at UTC+05, a three-hour difference. I propose 10:00 for C and 13:00 for D on the same date. A thirty-minute meeting ends at 10:30 and 13:30, before D's stated 14:00 limit. Please confirm your local time and availability; these are the exercise's given offsets, not assumptions about real cities.",
  "minimumWords": 50,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上日历回答：换算17:00就证明B有空吗？城市名字能代替本题明确偏移吗？核对不能、真实还需核日期偏移。算09加8与17加20分钟，再说十分钟余量。明天用UTC+02与+05新数据，先求差再算本地钟点，保留日期与确认问题；本课不提供任何真实地区当前时区或夏令时规则。"
}
```
