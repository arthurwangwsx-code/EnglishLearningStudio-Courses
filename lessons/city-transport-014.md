# 比较通勤方案 · Comparing a Commute That You Can Keep

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-014",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "比较通勤方案",
  "titleEnglish": "Comparing a Commute That You Can Keep",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "比较日常通勤中的全程与可靠性",
    "明确个人偏好和备选触发条件"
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
  "markdown": "阅读虚构人物Mika的通勤记录。时长与费用是本故事数据，不评价真实线路或提供道路安全指导。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The fastest figure is not the whole journey\n\nMika is choosing a commute for a new work schedule. The train ride itself is twelve minutes, but walking to the station, waiting and walking at the other end bring the usual door-to-door journey to about thirty-five minutes. A direct bus takes around forty minutes from home to work and costs less in the fictional fare list. Mika can usually read on the bus, which she values, but evening traffic sometimes makes the journey longer. She has not kept enough records to claim an exact average. She plans to try both options during her actual shift times for two weeks and record departure and arrival. She also checks the last service for evenings when work runs late, instead of assuming that the morning route remains available all night.\n\nMika新班次需选通勤。火车乘车仅十二分钟，但加步行等车与末端步行，全程通常约三十五；直达公交门到门约四十且题中更便宜，可阅读她很看重，但晚高峰可能更久。记录不足不能声称精确平均。她计划按实际班次两周试两种，记录出发到达；并查加班时末班，不假定早晨路线整夜可用。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "ride time是乘车段，door-to-door journey是门到门，比较前需统一范围。usually around表示通常大概，exact average需要足够记录，不能由印象生成。value reading说明个人偏好，不代表所有旅客都看重。when work runs late引出备选场景，last service与首班或日间班次不同，应明确核实。",
  "examples": [
    {
      "english": "The train ride is short, but the full journey takes longer.",
      "chinese": "乘车段短，但全程更久。"
    },
    {
      "english": "I value being able to read on the bus.",
      "chinese": "我看重在公交上能阅读。"
    },
    {
      "english": "I'll check the last service in case work runs late.",
      "chinese": "我会查末班，以防工作晚结束。"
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
  "prompt": "为什么不能直接比较火车12分钟与公交40分钟？",
  "choices": [
    {
      "id": "option-1",
      "text": "The figures cover different journey scopes"
    },
    {
      "id": "option-2",
      "text": "Twelve always means forty"
    },
    {
      "id": "option-3",
      "text": "Mika has already measured every trip"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "12只指火车车上时间，40是公交门到门，两者范围不同。火车全程约35才更接近同范围比较，且Mika尚未有足够精确记录。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两周试行的目的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To prove every commuter prefers reading"
    },
    {
      "id": "option-2",
      "text": "To compare actual shift-time journeys using records"
    },
    {
      "id": "option-3",
      "text": "To assume evening services run all night"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她按真实班次记录出发到达，从个人日常实际比较，而不是证明所有人偏好。晚间服务另查，不能通过白天体验推断整夜运行。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mika写比较计划，区分火车乘车12与全程35、公交全程40及费用阅读优点，说明尚无精确平均，试两周并查晚班备选，不给虚假统计。",
  "successCriteria": [
    "时间范围一致",
    "偏好和不确定性",
    "两周记录及末班核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The train ride is twelve minutes, but my usual full journey is about thirty-five. The direct bus is around forty minutes door to door and costs less, and I value time to read. Traffic may affect evenings, so I won't claim an exact average yet. I'll record both options at my shift times for two weeks and check late services before choosing a regular plan.",
  "minimumWords": 50,
  "maximumWords": 110
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用相同门到门范围比较两个虚构通勤方式，再说明个人偏好与一个需要备用的情境。",
  "successCriteria": [
    "范围与单位统一",
    "不编平均值",
    "备选触发清楚"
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
  "prompt": "新情境：去晚间课程，快车车上八分钟但门到门二十八，步行全程三十二且免费，你喜欢散步但结束后天晚需另查返程安排。写试行记录建议，不将单段八分钟当完整优势。",
  "successCriteria": [
    "8与28区别32同范围",
    "个人散步偏好",
    "实际时段记录返程核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The express ride is eight minutes, but the complete trip is about twenty-eight, compared with a thirty-two-minute walk. Walking has no fare and I enjoy it, though that preference may not suit everyone. I'd record the full journeys at the actual class times and check the return arrangements after the evening session before making a regular plan.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：十二分钟和三十五分钟各覆盖哪段？Mika能否给精确平均？核对乘车与门到门、记录不足不能。把两条路线的起终点范围写一致，再比较偏好与限制。明天换晚课出行，用记录而非印象评估，并询问晚间返程；不要把白天某班可用或单段很快推断为任何时间的全程可靠方案。"
}
```
