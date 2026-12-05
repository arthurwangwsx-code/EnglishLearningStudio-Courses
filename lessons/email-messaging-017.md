# 压缩冗长消息 · Compress a Long Message Without Losing the Decision

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-017",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "压缩冗长消息",
  "titleEnglish": "Compress a Long Message Without Losing the Decision",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "illustrated",
  "objectives": [
    "从冗长说明提取决定请求和必要依据",
    "删重复背景但保留限制与行动时间"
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
  "markdown": "虚构团队邮件编辑任务，阅读一封信息分散的消息再改成便于回答的短版本。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Find the useful message inside the long one\n\nHere is the original message: 'Hello everyone. As you know, we have discussed the resource evening several times, including at our first planning session and again after the last workshop. There have been many interesting thoughts about the welcome table, and I appreciate all the time people have spent considering them. I looked at the two layouts yesterday and thought about the comments we received earlier. I should mention that the entrance cannot be blocked, because people need space to move through it. Layout B leaves the entrance clear, whereas Layout A puts a display in that route. I think B is the one we should use, but I would like the venue contact to confirm the width before we print the signs. We need that confirmation by Thursday noon to print on Friday. Please reply in this thread. I know we all have other things to do and have already said a lot about the evening, but I wanted to set out the background again.' A shorter version should lead with the requested confirmation, preserve the entrance constraint and state what depends on the answer.\n\n原信反复感谢、回顾多次会议与思考，实质是B布置不挡入口、A有展示物占通路，建议B但要场地联系人核宽度，周四午前回同线程便于周五印标牌。压缩应先给请求，再留入口限制及其后的动作；删重复回顾不等于删约束。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/email-messaging-017.png",
  "alt": "精简表保留场地核B宽度、入口通畅约束、周四午前同线程回复、周五印标牌依赖，删重复会议历史。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "Could the venue contact confirm…把所需读者行动置前。so that或to print解释时间与后果，subject to width confirmation保留尚需核查。压缩不是只留Use B!，那会丢负责核查人、条件和截止；也不是把感谢全禁，而是避免礼貌背景挤掉请求。编辑应检查每句是否新增决策所需信息。",
  "examples": [
    {
      "english": "Could the venue contact confirm Layout B's width by Thursday noon?",
      "chinese": "场地联系人能周四午前确认B宽度吗？"
    },
    {
      "english": "B keeps the entrance clear; printing depends on width confirmation.",
      "chinese": "B保持入口通畅，印刷取决于宽度确认。"
    },
    {
      "english": "Please reply in this thread so we have one reference.",
      "chinese": "请本线程回复便于统一参考。"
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
  "prompt": "哪句精简会丢掉重要信息？",
  "choices": [
    {
      "id": "option-1",
      "text": "Please confirm B's width by Thursday noon for Friday printing"
    },
    {
      "id": "option-2",
      "text": "Use B!"
    },
    {
      "id": "option-3",
      "text": "B keeps the entrance clear; the venue still needs to confirm width"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Use B只剩命令，没有场地核宽度的条件、截止和印刷依赖，还可能把建议当成最终执行。另两句各保留了关键功能，合用可形成精简但完整的信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "最适合删减哪类文字？",
  "choices": [
    {
      "id": "option-1",
      "text": "The entrance-clear constraint"
    },
    {
      "id": "option-2",
      "text": "The Thursday reply deadline"
    },
    {
      "id": "option-3",
      "text": "Repeated accounts of earlier discussions that add no new action"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "反复会议回顾没有提供新的请求或依据，可压缩。入口限制决定布局可用性，周四截止影响周五印刷，删除它们会损害而非提高沟通质量。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "将原邮件改写为六十至一百三十五词的简明消息，开头请求场地周四午前确认B宽度，说明入口不挡与周五印刷依赖，同线程回复，可简短感谢而不重复会议史。",
  "successCriteria": [
    "请求优先",
    "约束条件时间保留",
    "背景重复删除"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello everyone, could the venue contact confirm the usable width for Layout B by Thursday noon? B is our proposed option because it keeps the entrance clear; Layout A places a display in that route. We should confirm the width before printing signs on Friday. Please reply in this thread so the team has one reference. A brief confirmation or a clear description of any remaining constraint is enough. Thanks for helping us finalise the arrangement.",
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
  "prompt": "用二十秒报邮件主旨，再说编辑时删了什么、为什么不删入口约束。",
  "successCriteria": [
    "行动主体时间齐",
    "解释删重不删限制",
    "不误读B已可执行"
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
  "prompt": "新情境：冗长课程邮件多次回顾讨论，实质需教学负责人周二三点前确认入门材料页码，以便周三印，不能删必读页。写压缩版本，保留必读约束、回复同线程、缺项要明说，不搬用场地布局信息。",
  "successCriteria": [
    "页码确认请求优先",
    "周二三点周三印",
    "必读约束缺项可报"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello, could the teaching lead confirm the pages for the introductory course pack by Tuesday at three? We plan to print on Wednesday, so the page list is the remaining input. Please keep all required reading included rather than shortening the pack by removing essential pages. Reply in this thread with the confirmed list or identify any unresolved item and expected reply time. We can omit the repeated planning history and use this message as the current reference. Thank you.",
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
  "markdown": "关表回答：短到Use B为何反而不够？删重复回顾与删入口限制有什么差别？核对丢条件与执行信息，前者无新增作用而后者决定可用性。明天精简一封虚构长信，标每句为请求、依据、约束、动作或重复。目标是让人易答且不误执行，不是字数越少就越好。"
}
```
