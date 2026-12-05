# 安排城市一日游任务 · A Day Plan With Travel Time

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-010",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "安排城市一日游任务",
  "titleEnglish": "A Day Plan With Travel Time",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "结合路线图组织顺序与活动时间",
    "保留休息和未知返程信息"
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
  "markdown": "查看虚构步行游览路线，所有地点开放安排由本题给定，不是真实旅游推荐。示意图不按比例。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Leave room between the visits\n\nTwo friends begin at the station at ten. They walk north to the garden, which takes about ten minutes, and spend forty minutes there. Then they walk east for fifteen minutes to the small museum. Their museum visit starts at eleven fifteen and lasts an hour. They plan a lunch break before walking south for ten minutes to the riverside café, where they will meet Jo at one. The timetable does not give a return train, so they still need to check that separately. They do not fill the lunch break with another attraction simply because the map shows spare space.\n\n两位朋友十点从站出发，北走约十分钟到花园，停四十分钟，再东走十五分钟到小博物馆；十一点十五开始参观一小时。之后留午餐休息，再南走十分钟到河边咖啡店，一点见Jo。材料没有返程车，需另查；图上有空地不表示应再塞一个景点占午餐。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/city-transport-010.png",
  "alt": "虚构步行路线：车站左下，花园左上，博物馆右上，咖啡店右下；依次北走十分钟、东走十五分钟、南走十分钟。十点出发，博物馆十一点十五参观一小时，一点咖啡店见人，返程需另查。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "计划需把travel time与visit duration分开。spend forty minutes there说明停留四十分钟，lasts an hour说明活动一小时，walk for ten minutes说明移动。before与then组织顺序，leave room for lunch提醒保留过渡。地图显示路径不等于时刻表完整，return not listed时必须另查，不能根据正向路线推断返程班次。",
  "examples": [
    {
      "english": "We spend forty minutes at the garden.",
      "chinese": "我们在花园停留四十分钟。"
    },
    {
      "english": "The museum visit lasts an hour.",
      "chinese": "博物馆参观持续一小时。"
    },
    {
      "english": "We still need to check the return journey.",
      "chinese": "我们仍需查返程。"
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
  "prompt": "十点出发、走十分钟、花园四十分钟、再走十五分钟，何时到博物馆？",
  "choices": [
    {
      "id": "option-1",
      "text": "11:05"
    },
    {
      "id": "option-2",
      "text": "10:15"
    },
    {
      "id": "option-3",
      "text": "12:15"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "十点加十分钟到10:10，停四十到10:50，再走十五到11:05，早于11:15参观开始。行走与停留都要累计，不能只算一段。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项仍未在本题确定？",
  "choices": [
    {
      "id": "option-1",
      "text": "Meeting Jo at one"
    },
    {
      "id": "option-2",
      "text": "The return train"
    },
    {
      "id": "option-3",
      "text": "The hour-long museum visit"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "返程车次没有给出，需另外核实。Jo一点会面与博物馆一小时都已有明确计划；路线图不自动提供回程运行信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "根据图写一段当天计划，包含花园停留、十一点十五博物馆一小时、午餐与南走十分钟一点见Jo，并说明返程待查，不另添占用休息的景点。",
  "successCriteria": [
    "路线与停留正确",
    "午餐和一点会面",
    "返程未知保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We'll start at ten, walk north to the garden and spend forty minutes there. After the walk east, our museum visit begins at eleven fifteen and lasts an hour. We'll leave time for lunch, then walk south for ten minutes to meet Jo at the café at one. We still need to check the return train separately.",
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
  "prompt": "指图介绍三个移动段和两段活动，至少一次说明时间是停留还是行走。",
  "successCriteria": [
    "方向与地图一致",
    "活动移动区分",
    "未知返程主动指出"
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
  "prompt": "新情境：从展馆九点出发，走五分钟到图书角读三十分钟，再走十分钟到手工室，十点课一小时；午间休息后十二点去门口见人，返程未给。写计划并算手工室到达时间。",
  "successCriteria": [
    "九点四十五到手工室",
    "十点一小时课",
    "休息十二点见人返程待查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We leave the exhibition hall at nine, walk five minutes to the reading corner and stay for thirty minutes. Another ten-minute walk gets us to the workshop room at nine forty-five. The class starts at ten and lasts an hour. We'll keep a break before meeting at the entrance at noon. The return journey still needs checking.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上图回答：到博物馆为何是11:05而非11:15？哪个时间是活动开始而非到达？核对累计行走停留到11:05、11:15才开参观。把走路、停留、固定约定分三类，再口述顺序。明天用手工室新数据练习，保留休息与返程待查；别因为图上还有地点，就把可用过渡时间全部填满或编造未给车次。"
}
```
