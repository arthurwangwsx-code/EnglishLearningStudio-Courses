# 回应不熟悉的问题 · Respond When a Question Goes Beyond Your Evidence

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-014",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "回应不熟悉的问题",
  "titleEnglish": "Respond When a Question Goes Beyond Your Evidence",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "承认问题价值同时界定自己掌握的范围",
    "给相关的已知信息并安排查证而不转移话题"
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
  "markdown": "虚构成人学习项目汇报。问及未测的学习成效时，不以报名数量冒充效果证据。"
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
      "id": "a",
      "name": "Audience — Jo"
    },
    {
      "id": "p",
      "name": "Presenter — Malik"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "You showed that twenty adults completed the workshop series. Can we say the series improved their confidence in workplace discussions?",
      "chinese": "二十成人完成系列，可说提升职场讨论信心吗？"
    },
    {
      "id": "turn-02",
      "roleId": "p",
      "english": "That's an important question. My figures cover completion, not a before-and-after measure of confidence. I can't establish that improvement from the attendance record alone.",
      "chinese": "重要问题，我数据是完成非前后信心测量，仅出席不能确定提升。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Did participants give any feedback that might help us understand their experience?",
      "chinese": "有反馈能帮助了解体验吗？"
    },
    {
      "id": "turn-04",
      "roleId": "p",
      "english": "Yes, we collected comments about which activities they found useful. I can share that summary, with the limitation that comments describe reported experience rather than prove an effect caused by the series.",
      "chinese": "有活动有用性的意见可分享，但是自述体验，不证明系列造成效果。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "What would you need to answer the confidence question more directly?",
      "chinese": "要更直接回答信心问题需什么？"
    },
    {
      "id": "turn-06",
      "roleId": "p",
      "english": "I'd need to check what measures were planned and what information was actually collected. I'll ask the evaluation lead and update the group by Friday, separating available findings from questions that remain unanswered.",
      "chinese": "需核计划测什么实际收什么，问评估负责人周五前更新，分已有发现与未答。"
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
  "explanation": "My figures cover X, not Y解释证据范围而非回避问题。I can't establish…from…alone限定推断，reported experience不同于caused effect。I can share…with the limitation给相关已知信息但不换成夸大答案。follow up应明确谁何时；不能只说好问题就跳过，或拿完成数替代被问的信心变化。",
  "examples": [
    {
      "english": "The figures cover completion, not a change in confidence.",
      "chinese": "数值是完成情况，不是信心变化。"
    },
    {
      "english": "Comments describe reported experience rather than establish a caused effect.",
      "chinese": "评论描述自述体验，不确立因果效果。"
    },
    {
      "english": "I'll check with the evaluation lead and update you by Friday.",
      "chinese": "问评估负责人，周五前更新。"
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
  "prompt": "二十人完成能单独证明信心提升吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, completion always measures confidence"
    },
    {
      "id": "option-2",
      "text": "No, completion and confidence change are different measures"
    },
    {
      "id": "option-3",
      "text": "Yes, if the speaker sounds certain"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Malik明确完成记录不是前后信心测量，两个问题所需证据不同。演讲语气不能弥补测量缺失，也不能把出席数字改称因果效果。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "怎样既有帮助又不夸大？",
  "choices": [
    {
      "id": "option-1",
      "text": "Share relevant feedback with its limits and check the evaluation evidence"
    },
    {
      "id": "option-2",
      "text": "Refuse every question not on the slide"
    },
    {
      "id": "option-3",
      "text": "Replace the question with a claim of proven success"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "他可提供活动体验意见，同时说明自述并非因果，后问评估负责人。全部拒问不必要，用成功口号替代则正好隐去原问题的证据边界。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Malik写问答回复，认可问题，说明二十完成不证信心变化，可分享体验反馈但非因果，需问评估负责人核测量与数据，周五前区分已知未知更新。",
  "successCriteria": [
    "问题被直接回应",
    "完成体验效果分开",
    "跟进具体"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "That's important, but the twenty completions don't measure a change in confidence. I can share participants' comments about useful activities, with the limitation that these describe reported experience rather than establish an effect caused by the series. To answer the confidence question, I'll check planned measures and collected information with the evaluation lead. I'll update the group by Friday, distinguishing available findings from unanswered questions.",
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
  "prompt": "伙伴挑战是不是回避成效，你直接说明缺哪类证据，再给可提供信息与跟进，不无限重复不确定。",
  "successCriteria": [
    "不转移问题",
    "证据范围准确",
    "有帮助的下一步"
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
  "prompt": "新情境：三十人参加阅读夜，有人问是否因此读得更快，你只有出席与喜欢环节的评论。写回应，不能拿喜欢等于速度提高；向研究协调人核是否收前后读速资料，周二前更新。",
  "successCriteria": [
    "出席喜好不等于速度",
    "已知评论有限",
    "核资料与周二更新"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The thirty attendees show participation, not a change in reading speed. We have comments about favourite activities, which can describe experience but don't establish faster reading caused by the event. I'll ask the research coordinator whether any before-and-after speed information was collected and update the group by Tuesday. We can share the feedback now while keeping that different question open, rather than treating popularity as a speed result.",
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
  "markdown": "闭书回答：完成数、自述体验、效果证明能互换吗？承认范围后能否仍给有用信息？核对不能，可给带限制的相关反馈及查证安排。明天用阅读夜问答，不回避速度问题也不拿喜欢作答案。给证据范围是为了准确回应，不是用一串不确定措辞让所有评价都永远无法进行。"
}
```
