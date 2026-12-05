# 回应复杂服务升级 · Escalate a Complex Issue with a Useful Handover

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-016",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "回应复杂服务升级",
  "titleEnglish": "Escalate a Complex Issue with a Useful Handover",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "说明为何需升级以及由谁接续",
    "交接已知事实与顾客影响减少重复讲述"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "listening"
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
  "markdown": "虚构成人团队工作坊场地冲突，员工权限与处理方式为故事设定。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "dialogue",
  "page": 1,
  "required": true,
  "roles": [
    {
      "id": "c",
      "name": "Customer — Mara"
    },
    {
      "id": "s",
      "name": "Staff — Elio"
    },
    {
      "id": "l",
      "name": "Service lead — Jo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Our confirmation names Room B at two, but another group is using it and their organiser has a confirmation too. My twelve colleagues are waiting, and we can't simply move to a smaller room.",
      "chinese": "我确认B室两点，另一组也有确认且在用，十二同事等，不能换更小。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I can see this affects your whole workshop. I need the service lead to resolve conflicting room confirmations; I can't reassign either group's booking myself. I'll explain the situation so you don't have to start again.",
      "chinese": "影响全工作坊，需负责人处理冲突，我不能自行重派任一组预订，会交接免重讲。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Please make clear that we need space for all twelve and the planned group activity. An empty room alone won't answer the problem.",
      "chinese": "说明需十二人及小组活动空间，不只是空房。"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "Jo, Mara's confirmation is Room B at two. Another group is currently there with its own confirmation. Twelve attendees need space for the planned activity. I haven't offered a replacement because capacity and timing need checking.",
      "chinese": "Jo，Mara确认B两点，另组持确认在内，十二人需活动空间；未提替房，容量时间需核。"
    },
    {
      "id": "turn-05",
      "roleId": "l",
      "english": "Thank you. I'll check both records and available rooms now. Mara, I'll stay responsible for the update and return within ten minutes, even if the full arrangement is not settled yet.",
      "chinese": "核两记录及可用房，我负责更新，十分钟内回即使未全定。"
    },
    {
      "id": "turn-06",
      "roleId": "c",
      "english": "That helps. If there is an alternative, please explain the space and start-time difference before asking us to accept it.",
      "chinese": "有替代请先说空间和开始时间差再问接受。"
    },
    {
      "id": "turn-07",
      "roleId": "l",
      "english": "Agreed. I'll compare those details with your requirements rather than treat any vacant room as an equivalent solution.",
      "chinese": "会按需求比较，不把任何空房视等价。"
    }
  ]
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "I need the lead to…说明升级理由和权限边界，I'll explain so you don't have to start again回应重复讲述成本。handover应含确认记录、冲突、人数、活动需求、未许方案，避免只说顾客很生气。stay responsible for the update明确接续人，within ten minutes是更新时间非自动解决保证，替代要对比实质条件。",
  "examples": [
    {
      "english": "I can't reassign either booking myself, so the service lead needs to check both.",
      "chinese": "我不能自行改派，需负责人查两记录。"
    },
    {
      "english": "I'll hand over the facts so you don't have to repeat everything.",
      "chinese": "交接事实免你重讲。"
    },
    {
      "english": "A vacant room is not automatically an equivalent solution.",
      "chinese": "空房不自动等于等价方案。"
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
  "prompt": "为什么Elio升级？",
  "choices": [
    {
      "id": "option-1",
      "text": "To make the customer repeat the story to anyone nearby"
    },
    {
      "id": "option-2",
      "text": "Conflicting confirmations require authority he does not have"
    },
    {
      "id": "option-3",
      "text": "Because any empty room automatically solves it"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "员工不能自行重派两组预订，需要负责人查冲突并有权接续。交接还要减少重复，空房要核十二人活动适配，不能把升级当甩开顾客或随便换房。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Jo接手后承诺什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Check records and return within ten minutes with an update"
    },
    {
      "id": "option-2",
      "text": "Guarantee all groups immediately share a smaller room"
    },
    {
      "id": "option-3",
      "text": "Ignore the second confirmation"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Jo负责核两记录及房，十分钟内回更新即使未全定。没有承诺强行同处小房，也不忽略另一组证据，更新时间不等于未查方案已解决。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Elio给负责人的交接，列MaraB室两点、另一确认冲突、十二人和活动空间，说明未许替房需核容量时点，留接续更新人；不以顾客愤怒替事实。",
  "successCriteria": [
    "冲突与影响具体",
    "已许未许准确",
    "权限接续清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Mara's confirmation names Room B at two, but another group is there with its own confirmation. Twelve colleagues need space for the planned group activity, so a smaller vacant room may not fit. I haven't promised a replacement or reassigned either booking. Please check both records and compare capacity and start times before offering an alternative. Mara needs a named update owner and a clear reply time so she doesn't have to repeat the issue at another desk.",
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
  "prompt": "三人练升级接力，员工用四十秒交事实，负责人先复述需求再承诺更新，顾客核有无关键信息丢失。",
  "successCriteria": [
    "不是只说情绪",
    "顾客不被迫重讲",
    "责任人时限具体"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：成人艺术团队十人预约讲师，现场另一团持同讲师同时间确认；你无权改排。写交接，十人需原活动内容、不能只换任意讲师，未许方案，负责人核资历活动匹配与时点并给更新时间。",
  "successCriteria": [
    "同讲师确认冲突",
    "十人活动匹配需求",
    "无未核替代承诺"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The art group has ten participants and a confirmation for this tutor at the scheduled time. Another group holds a conflicting confirmation. They need the planned activity, so any available tutor may not be an equivalent substitute. I haven't changed either booking or promised a replacement. Please check both records, tutor suitability and timing, then name who will update the customer and when. I'll pass on the facts so the group doesn't have to explain everything again.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：升级交接只说顾客生气够吗？负责人接手十分钟更新是否保证冲突全解决？核对不够需记录影响需求与未许方案，不保证。明天用讲师冲突做三人接力，顾客检查需求有没有传到。升级应增加可解决问题的权限和清楚责任，而不是让顾客换一个人重新排队讲述。"
}
```
