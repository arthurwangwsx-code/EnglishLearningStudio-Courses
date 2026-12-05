# 确认路线与费用 · Checking the Route Behind a Fare

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-008",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "确认路线与费用",
  "titleEnglish": "Checking the Route Behind a Fare",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "比较路线费用所包含的范围",
    "核对终点、换乘与付款条件"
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
  "markdown": "阅读虚构城市两种票价说明，不对应真实票制或收费规则。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What does the quoted price cover?\n\nPeta wants to travel from Central Square to the Harbour Museum. A fictional direct bus lists a fare of £4 and takes about thirty minutes. A metro trip to Harbour Station lists £3, but the museum is a further fifteen-minute walk from there. A shuttle from the station is available on the practice timetable for an extra £2. Peta initially calls the metro option cheaper, then notices that using the shuttle would bring that route to £5. She asks whether the £3 ticket includes only the metro journey and checks the current payment options before choosing. She also asks which museum entrance each route reaches, since the building has more than one entrance.\n\nPeta从Central广场去Harbour博物馆。虚构直达公交4英镑约三十分钟；地铁到Harbour站3，但到馆还需走十五分钟，练习时刻表有另付2的接驳。若坐接驳总计5，就不再比公交便宜。她确认3是否只含地铁、当前付款方式及各路线到哪个入口，因为博物馆有多个入口。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "fare指交通票价，extra表示另付，includes only限定包含范围。cheaper只有在比较相同起终点和服务范围时才有意义。a further fifteen-minute walk是再走十五分钟，不是全部行程只需十五分钟。which entrance核实终点细节，direct不必然意味着到你需要的每个门口；本题需询问而非猜测。",
  "examples": [
    {
      "english": "Does the fare include the shuttle?",
      "chinese": "票价包含接驳吗？"
    },
    {
      "english": "The shuttle costs an extra two pounds.",
      "chinese": "接驳另付两英镑。"
    },
    {
      "english": "Which entrance does the route reach?",
      "chinese": "这条路线到哪个入口？"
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
  "prompt": "地铁加接驳的本题票价共多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "£3"
    },
    {
      "id": "option-2",
      "text": "£4"
    },
    {
      "id": "option-3",
      "text": "£5"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "地铁3加另付接驳2共5。只比较地铁3与直达公交4，会遗漏到博物馆这一段的付费选择；步行方案又是不同服务范围。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "a further fifteen-minute walk指什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The entire trip from Central takes fifteen minutes"
    },
    {
      "id": "option-2",
      "text": "An additional walk from Harbour Station"
    },
    {
      "id": "option-3",
      "text": "A guaranteed shuttle ride"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "further表示地铁下车后还需额外步行十五分钟，不是起点到终点总时长，也不等于接驳行程。事件和时长范围都要保留。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Peta写两路线比较，说明公交4直达约三十分钟、地铁3后需步行或另付2接驳，并提出票价范围、入口与付款方式的问题，不自创地铁总行程时间。",
  "successCriteria": [
    "费用范围和5总额",
    "额外步行与未知时间",
    "三个核实问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The direct bus is £4 and takes about thirty minutes. The metro is £3, followed by a fifteen-minute walk, or £5 altogether if I add the shuttle. Could you confirm what each fare includes, which museum entrance the route reaches and the current payment options? I still need the metro journey time before comparing total travel times.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "比较两条路线时分别说费用范围、最后一段和未知信息，不只报最低票价。",
  "successCriteria": [
    "起终点一致",
    "加价计算清楚",
    "不编造总时长"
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
  "prompt": "新情境：去展览中心，直达车6含到东门，地铁4到West站，再步行二十分钟或小巴3到东门，地铁用时未给。写比较并询问总时长和票包含项。",
  "successCriteria": [
    "6与4加3为7",
    "步行是另选项",
    "地铁时间未知需问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The direct service costs £6 to the east entrance. The metro costs £4 to West Station, then I can walk for twenty minutes or pay £3 for a minibus, making £7 altogether. Could you confirm the fare coverage and the metro journey time? I can't compare complete travel times from the information given yet.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看材料回答：最低票价3是否包括到馆的所有付费选择？十五分钟是否完整地铁行程？核对接驳另付、十五分钟只是后续步行。算出地铁加接驳费用，再列两个尚未知的问题。明天换展览中心路线，先统一起终点与费用范围，再比较；缺少总行程时间时直接说不知道，不用听起来合理的数字补空。"
}
```
