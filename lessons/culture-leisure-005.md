# 安排休闲活动任务 · A Leisure Morning That Fits

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-005",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "安排休闲活动任务",
  "titleEnglish": "A Leisure Morning That Fits",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "结合时段与活动时长安排休闲",
    "保留转换时间并确认参与意愿"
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
  "markdown": "查看虚构社区周六活动板，两位朋友十点至十二点有空。活动、价格与地点都仅为教学情境。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Two activities and a short gap\n\nOn Saturday, the drawing session starts at ten and lasts one hour. The reading circle starts at eleven fifteen and lasts thirty minutes. Both are in the same community building. You and your friend are free from ten to twelve and are interested in both activities. There is a fifteen-minute gap between them. You still need to ask about places before treating the plan as booked.\n\n周六绘画十点一小时，读书圈十一点十五半小时，同楼。你们十至十二有空且两者都感兴趣，中间有十五分钟间隔。先问名额，计划不等于已报名。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/culture-leisure-005.png",
  "alt": "周六活动表：绘画十点至十一点，十五分间隔，读书圈十一点十五至四十五，同楼；两人十至十二有空但名额待查。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "starts at是开始时点，lasts是持续，finishes at是结束。a gap between them说明转换空档，both in the same building缩小移动范围但不等于不需任何过渡。free from ten to twelve说明可用区间，不表示所有课自动有位。邀请可用Would you like…?，报名在双方选择和名额确认后再说booked。",
  "examples": [
    {
      "english": "The drawing session finishes at eleven.",
      "chinese": "绘画十一点结束。"
    },
    {
      "english": "There is a fifteen-minute gap.",
      "chinese": "有十五分钟空档。"
    },
    {
      "english": "Would you like to try both, if places are available?",
      "chinese": "若有位想试两项吗？"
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
  "prompt": "两项能否在给定空闲区间内完成？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, the reading ends at eleven forty-five"
    },
    {
      "id": "option-2",
      "text": "No, drawing ends at two"
    },
    {
      "id": "option-3",
      "text": "Only if the morning lasts all night"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "十点至十一点绘画，十一点十五至四十五阅读，都在十至十二内。时间可行仍需名额与参与选择，不能把可排进去直接写成已经报名。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两项之间空档多久？",
  "choices": [
    {
      "id": "option-1",
      "text": "Thirty minutes"
    },
    {
      "id": "option-2",
      "text": "Fifteen minutes"
    },
    {
      "id": "option-3",
      "text": "One hour"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "绘画十一点结束、阅读十一点十五开始，差十五分钟。三十分钟是阅读时长，一小时是绘画时长，三种时间功能不同。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给朋友写活动邀请，根据图说明十点绘画一小时、十一点十五阅读半小时、中间十五分且十二前结束，问是否愿意并先查名额，不直接代报名。",
  "successCriteria": [
    "时长计算正确",
    "空档和同楼",
    "意愿名额先确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like to join drawing at ten for an hour, then the reading circle at eleven fifteen for thirty minutes? They are in the same building with a fifteen-minute gap, and both finish before twelve. If you want to try both, we can check places before booking.",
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
  "prompt": "看表口头邀请同伴，分别说开始、结束与空档，再问实际意愿。",
  "successCriteria": [
    "三类时间分清",
    "不替朋友接受",
    "名额未知保留"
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
  "prompt": "新情境：周日下午一点摄影一小时，二点半手工四十五分钟，同楼，你们一至四有空。写邀请并算间隔与结束，不沿用十五分钟空档。",
  "successCriteria": [
    "一点摄影二点结束",
    "半小时间隔三点十五手工结束",
    "四点前及先问位"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Would you like photography at one for an hour, followed by crafts at two thirty for forty-five minutes? We have a thirty-minute gap, and the crafts finish at three fifteen, within our one-to-four free time. Let's check places and decide together before booking either activity.",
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
  "markdown": "合上表回答：lasts thirty minutes是开始钟点吗？时间合适就等于已有名额吗？核对时长与时点不同、仍需查位。重算十一点到十一点十五，再说阅读结束时刻。明天用摄影手工数据安排，保留空档、共同意愿与确认步骤；休闲计划可以轻松清楚，不必为了凑活动把转换时间全部省掉。"
}
```
