# 解释交通延误 · Explaining a Delay Without Inventing a Cause

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-011",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "解释交通延误",
  "titleEnglish": "Explaining a Delay Without Inventing a Cause",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "准确转述延误通知与当前估计",
    "区分已知影响、未知原因和后续承诺"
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
  "markdown": "阅读虚构线路通知及同事消息。所有车次和时间是教学数据，不对应实际运行。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A useful update to a colleague\n\nAt nine ten, a station notice says the nine-twenty service to Lake Road is delayed, with a revised estimated departure of nine forty. The notice does not give a cause or a revised arrival time. Noor is due to meet a colleague at ten. She writes, 'My train is delayed. The current estimate is departure at nine forty, but I don't yet have a confirmed arrival time. I may miss our ten o'clock start. Please begin the document review without me if needed; I'll send another update when more information is available.' She does not say the train has been cancelled, blame a cause not in the notice, or promise she will arrive at a time she cannot verify.\n\n九点十分通知：九点二十开往Lake Road的车延误，现估九点四十出发，没给原因或新到达时间。Noor原约十点同事见面，说明当前估计与未知到达，可能错过开头，请需要时先审文件，有新信息再更新。她不把延误改成取消、不编原因或保证无法核实的到达。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "is delayed是延误，is cancelled是取消，不能互换。revised estimated departure同时说明修改、估计与出发事件；没有arrival time就不能自己补到达。may miss承认可能影响，please begin without me给协作建议，when more information is available定义下次更新条件。可靠消息不必假装知道一切，而要把事实、影响和下一步说清楚。",
  "examples": [
    {
      "english": "The current estimate is departure at nine forty.",
      "chinese": "当前预计九点四十出发。"
    },
    {
      "english": "I don't yet have a confirmed arrival time.",
      "chinese": "我还没有确认到达时间。"
    },
    {
      "english": "I'll update you when more information is available.",
      "chinese": "有更多信息时我再更新。"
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
  "prompt": "通知确认了哪项？",
  "choices": [
    {
      "id": "option-1",
      "text": "The service is delayed with a revised departure estimate"
    },
    {
      "id": "option-2",
      "text": "A specific cause and arrival time"
    },
    {
      "id": "option-3",
      "text": "The service is cancelled"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "通知只说明延误及新预计出发九点四十，未说原因、到达或取消。转述不应把没有给出的细节加进去，即使它们听起来可能合理。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Noor如何帮助同事继续工作？",
  "choices": [
    {
      "id": "option-1",
      "text": "Promises an unverified exact arrival"
    },
    {
      "id": "option-2",
      "text": "Suggests starting the document review if needed"
    },
    {
      "id": "option-3",
      "text": "Says everyone must cancel the day"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Noor让同事需要时先审文件，并会有信息再更新。她没有核实到达时刻，不能保证精确抵达，也未把一次延误扩大为全天取消。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Noor写给同事的简短更新，保留九点二十车延误、现估九点四十出发、到达未知和十点可能迟到，提出先开始文件审阅及更新条件，不编原因。",
  "successCriteria": [
    "出发估计与到达未知",
    "十点影响",
    "协作与再更新"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The nine-twenty service to Lake Road is delayed. Its current estimated departure is nine forty, but there is no confirmed arrival time yet, so I may miss our ten o'clock start. Please begin the document review without me if needed. I'll send another update when the station provides more information rather than promise an arrival time I can't verify.",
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
  "prompt": "用四句转述一条虚构延误：事实、估计、对约定的影响、下一更新。",
  "successCriteria": [
    "延误不改取消",
    "不猜原因",
    "给具体协作安排"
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
  "prompt": "新情境：展品送货原两点、现预计三点发出，到达未知，你们四点布展可能受影响。写给团队说明并建议先整理标签，有新送达信息再更改计划，不把发出时间当到达。",
  "successCriteria": [
    "三点发出非到达",
    "四点可能受影响",
    "先标签及信息更新"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The display delivery has been delayed. It was originally due at two, and the supplier now estimates dispatch at three, not arrival. We don't yet have a confirmed arrival time, so our four o'clock setup may be affected. Please organise the labels first if useful. I'll update the plan when we receive reliable delivery information.",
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
  "markdown": "不看通知回答：九点四十是发车还是到达？延误是否就是取消？核对预计发车、两者不同。把消息里的原因未知与影响可能分别说清，再加一个可执行协作建议。明天换配送更新，不把dispatch写成arrival；当缺少信息时直接标明，并说明何时更新，比编造令人安心却无法验证的精确承诺更有用。"
}
```
