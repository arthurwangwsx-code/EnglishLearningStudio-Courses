# 协商变更优先级 · Discuss Which Change Comes First

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-014",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "协商变更优先级",
  "titleEnglish": "Discuss Which Change Comes First",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "按影响与依赖讨论新增需求优先级",
    "明确哪些变更进入本批及哪些留后续"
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
  "markdown": "虚构成人活动指南临近发布收到三项修改，没有普遍固定的优先级公式。"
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
      "id": "r",
      "name": "Requester — Vera"
    },
    {
      "id": "p",
      "name": "Project lead — Imran"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "r",
      "english": "Before Friday's guide release, could we correct the room number, add a new colour theme and include a two-page history of the centre? I'd like all three changes.",
      "chinese": "周五发指南前改房号、新配色、加两页中心史，都想要。"
    },
    {
      "id": "turn-02",
      "roleId": "p",
      "english": "Let's compare their effects. The room number is wrong, so correcting it affects whether visitors reach the right place. Is the colour change connected to readability or mainly a preference?",
      "chinese": "比影响：房号错会到错处；配色关可读还是偏好？"
    },
    {
      "id": "turn-03",
      "roleId": "r",
      "english": "Mainly a preference. The existing colours are readable. The history would be interesting but isn't needed to find the rooms.",
      "chinese": "主要偏好，现可读；历史有趣但找房不必。"
    },
    {
      "id": "turn-04",
      "roleId": "p",
      "english": "Then I propose correcting and checking the room number in this release. The colour theme and history can be discussed for a later version, unless you identify a concrete need that changes their urgency.",
      "chinese": "建议本批改核房号，色史放后续，除非有具体新需求改紧迫性。"
    },
    {
      "id": "turn-05",
      "roleId": "r",
      "english": "That makes sense. Please keep both later ideas in the change list rather than lose them.",
      "chinese": "合理，后续两想法留变更表别丢。"
    },
    {
      "id": "turn-06",
      "roleId": "p",
      "english": "I will. We'll record the priority decision and what is outside this release. Keeping an idea on the list doesn't mean it has a promised date yet.",
      "chinese": "记优先决定及本批外范围，留表不代表已有承诺日期。"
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
  "explanation": "compare their effects问不同变更对用途影响，mainly a preference与needed to find rooms区分本例紧要性。I propose…in this release界定本批，不是永久拒绝其余。unless new evidence…允许优先级随具体信息复议，change list记录不等于已排确定日期。讨论应有理由和范围，而非谁声音大谁先。",
  "examples": [
    {
      "english": "Correcting the room number affects whether visitors reach the right place.",
      "chinese": "改房号关系访客能否到对处。"
    },
    {
      "english": "Let's keep the other ideas for a later discussion.",
      "chinese": "其他想法留后续讨论。"
    },
    {
      "english": "A recorded idea doesn't yet have a promised delivery date.",
      "chinese": "记录想法不等于已承诺交期。"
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
  "prompt": "本例为何先改房号？",
  "choices": [
    {
      "id": "option-1",
      "text": "It affects the guide's essential location task"
    },
    {
      "id": "option-2",
      "text": "Every colour request is always unimportant in every project"
    },
    {
      "id": "option-3",
      "text": "The history has already been delivered"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "错房号直接破坏找房用途，现颜色已可读、历史非找房必需，所以本例优先。不能据此说所有配色都不重要，若可读性问题证据不同则需重新判断。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两后续想法留表表示什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "They are lost permanently"
    },
    {
      "id": "option-2",
      "text": "They are recorded for later discussion, without a promised date yet"
    },
    {
      "id": "option-3",
      "text": "They must both be released on Friday"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Imran明确保留但尚未日期承诺，避免把本批不做等同丢失，或把记入变更表误当已安排周五。优先级决定与计划交期是不同信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写优先级摘要，本批房号影响到达须改核，配色现可读偏好和历史留后续变更表但无日期承诺；若具体需求影响紧迫性可再谈，不作一切颜色永远不重要定论。",
  "successCriteria": [
    "理由连接用途",
    "本批与后续范围",
    "记录不自动承诺"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For Friday's release, we'll correct and check the room number because it affects the guide's core purpose. The current colours are readable, and the history is not needed for finding rooms, so those ideas remain in the change list for later discussion. They don't yet have promised dates. If a concrete readability or user need changes their urgency, we can revisit the priority rather than treat today's decision as a universal rule.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "伙伴坚持三项都紧急，你问各影响和依赖，再协商本批内容与后续记录，不用大声否决代替理由。",
  "successCriteria": [
    "比较有事实",
    "允许新信息",
    "范围和日期分开"
  ],
  "referenceTurnIds": [
    "turn-05",
    "turn-06"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：成人课程表发前课程日错、想换装饰图、想加教师长传记；现图不影响理解，传记非选日所需。写本批先核改日期、其他留表无承诺日期并允许具体新需求复议。",
  "successCriteria": [
    "错日核心用途",
    "装饰传记后续",
    "无普遍武断规则"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We should correct and verify the course date in this release because learners use the timetable to plan attendance. The current illustration doesn't prevent understanding, and the long biography isn't needed to choose a day. Let's retain both ideas for later review without assigning a date yet. If new evidence shows a specific learning or readability need, we'll reconsider the priority. Recording them is not the same as promising all changes now.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：本例颜色低优先是否证明所有颜色问题不重要？留变更表是否等于有交期？核对不是，也不等于。明天用课程表三修改逐项问影响，确定本批与后续记录。优先级应能解释给对方并可因新信息复议，不是把偏好说成永远无价值，或把记录写成未获资源支持的承诺。"
}
```
