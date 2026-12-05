# 解释路线风险与备选 · A Route Plan With Clear Triggers

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-017",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "解释路线风险与备选",
  "titleEnglish": "A Route Plan With Clear Triggers",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "paged",
  "objectives": [
    "识别行程依赖与可验证不确定项",
    "用明确触发条件启动备选"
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
  "markdown": "阅读虚构活动交通方案。这里的风险指时间与服务不确定性，不提供真实道路或紧急安全指导。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Do not wait until the connection is missed\n\nAn event team plans to reach the venue by six. Their preferred route uses a train that is listed to arrive at Junction at five ten, followed by a connecting bus at five twenty. The transfer normally takes eight minutes in this fictional station layout, leaving only two minutes beyond that estimate. The team recognises that a small train delay or a longer transfer could remove the margin. Rather than describe the connection as guaranteed, they check whether a later bus would still meet the venue deadline and whether a direct service is available from the starting point. They set a review time before leaving: if the train's current arrival estimate moves beyond five twelve, or if the transfer route is unavailable, the coordinator will check the direct option before accepting a booking. A trigger starts a check, not an automatic promise that a replacement exists. The coordinator will tell everyone which route is actually confirmed and avoid sending different unverified plans to different members.\n\n团队六点前到会场，首选火车表列五点十分到Junction接五点二十公交，换乘通常八分钟，只比估计多两分钟。小延误或走得久就可能失去余量。他们查晚一班是否仍来得及、起点有无直达，出发前定复查：当前预计到达若晚于五点十二或换乘路不可用，协调员查直达再接受预约。触发只是启动查询，不保证替代存在。最终全组只收到同一份确认路线。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "margin表示余量，dependency表示某一步依赖前一步。if…moves beyond…定义可观察触发，不是模糊“有问题再说”。would still meet the deadline核实备选结果，check before accepting保留状态。trigger a review不等于guarantee a replacement。汇报要说明已确认路线、未确认备选和统一更新渠道，不能为了显得有预案就编造服务可用。",
  "examples": [
    {
      "english": "The transfer leaves only a small margin.",
      "chinese": "换乘只留很小余量。"
    },
    {
      "english": "If the estimate moves beyond five twelve, we'll review the direct option.",
      "chinese": "若预计晚于五点十二，复查直达选项。"
    },
    {
      "english": "A trigger starts a check; it does not confirm availability.",
      "chinese": "触发会启动核实，不代表可用性已确认。"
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
  "prompt": "首选换乘在通常八分钟之外有多少余量？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two minutes"
    },
    {
      "id": "option-2",
      "text": "Ten minutes"
    },
    {
      "id": "option-3",
      "text": "Eight hours"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "五点十分到五点二十有十分钟，减通常八分钟只剩两分钟。不能把整段十分钟当余量，也不能忘记完成换乘本身所需时间。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "触发备选检查意味着什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A replacement service automatically exists"
    },
    {
      "id": "option-2",
      "text": "The coordinator should check the direct option before booking"
    },
    {
      "id": "option-3",
      "text": "The group should receive conflicting rumours"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "条件触发查询而非确认可用，仍需查服务并接受预约后统一通知。预案不是对替代存在的保证，也不应造成各成员持有互相冲突的未核实计划。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替协调员写路线说明，算出两分钟余量，说明五点十二后或通道不可用的触发，查直达与晚班是否合六点期限，统一发确认信息，不把备选假定已预约。",
  "successCriteria": [
    "余量计算",
    "触发条件明确",
    "备选核实与统一状态"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our listed train arrival at five ten gives ten minutes before the five-twenty bus, but the usual transfer takes eight, leaving only two minutes of margin. Before departure, we'll check later services against the six o'clock deadline. If the arrival estimate moves beyond five twelve or the transfer route is unavailable, I'll review the direct option. That begins a check, not a confirmed replacement. Everyone will receive the same confirmed route update.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "解释一项有依赖的出行计划，列一个量化余量、一个触发条件及一个核实备选动作。",
  "successCriteria": [
    "不将表列当保证",
    "触发可观察",
    "状态与通知一致"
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
  "prompt": "新情境：展品预计两点送达，布置需三十分钟，三点开门。若预计晚于两点半就查简化展示，但是否可行还需负责人确认。写风险与触发，不说一定能用备用完成。",
  "successCriteria": [
    "半小时余量",
    "两点半触发",
    "简化方案需负责人确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "If the delivery arrives at two, the thirty-minute setup leaves half an hour before the three o'clock opening. If the estimate moves beyond two thirty, we'll ask the event lead to review a simpler display. That trigger does not prove the alternative is workable; its scope still needs confirmation. We'll share one agreed setup plan with the team once the lead has checked the current information.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：十分钟换乘窗口是否有十分钟余量？触发是否等于替代已经存在？核对扣八分钟只余两分钟、触发先核实。给一个预案写清条件、负责人、动作和确认渠道。明天换展品送达，计算工作时长与截止之间余量；不要把“准备了备选名字”当作备选已可执行，也别在信息改变时给不同人发互相矛盾的方案。"
}
```
