# 处理跨团队邮件任务 · Coordinate One Clear Cross-team Email

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-015",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "处理跨团队邮件任务",
  "titleEnglish": "Coordinate One Clear Cross-team Email",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "把跨团队分工与依赖写得可识别",
    "让同一封邮件有明确的回复对象和最终整合点"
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
  "markdown": "虚构成人学习展览制作三块介绍板，练习跨团队邮件组织，不涉及真实资料外发。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## One thread with visible responsibilities\n\nThree teams are preparing introduction panels for an adult learning exhibition. The education team owns the descriptions, the design team owns the layout and the venue team confirms where the panels can stand. Imani sends a coordination email with a short summary at the top: the descriptions are ready for checking, but panel sizes still depend on the available space. She asks education to correct wording by Tuesday noon and the venue contact to confirm usable widths by Tuesday afternoon. Design will then propose layouts on Wednesday, rather than guessing the dimensions. Replies should stay in the same thread and say which item they address. Imani will collect the decisions into one final brief, so the designer does not have to choose between conflicting messages from different teams.\n\n成人学习展览三团队：教育管描述、设计管排版、场地确认放置空间。Imani邮件先摘要：文字待核，板尺寸取决于空间。教育周二午前修文字，场地周二下午前确认可用宽度；设计据此周三提版而非猜尺寸。回复同线程说明事项，Imani汇总一份最终简报，避免设计自己从冲突邮件选。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/email-messaging-015.png",
  "alt": "展板交接表：教育周二午前核文字，场地周二下午核宽度，设计收到输入后周三提版，Imani汇总单一最终简报。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "owns在此指负责领域，不是产权转移；depends on说明尺寸依赖场地宽度。rather than guessing明确等输入原因，which item they address减少回复指代不清。one final brief设整合点，不等于团队都无权发言。跨团队邮件应把谁做什么何时、依赖和最终汇总方式放近，避免只抄送所有人却没有负责人。",
  "examples": [
    {
      "english": "Panel sizes depend on the usable space.",
      "chinese": "展板尺寸取决于可用空间。"
    },
    {
      "english": "Please say which item your reply addresses.",
      "chinese": "请说明回复针对哪个事项。"
    },
    {
      "english": "I'll collect the decisions into one final brief.",
      "chinese": "我会把决定汇总为一份最终简报。"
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
  "prompt": "设计为何不立即确定尺寸？",
  "choices": [
    {
      "id": "option-1",
      "text": "Nobody wants any panels"
    },
    {
      "id": "option-2",
      "text": "Dimensions depend on venue width confirmation"
    },
    {
      "id": "option-3",
      "text": "The education team owns all printing equipment"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "材料明确尺寸受可用空间限制，场地要周二下午给宽度，设计随后周三提版。等待输入有具体依赖，不等于没人想做，也无设备所有权信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Imani的整合作用是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "To make the designer select a preferred conflicting email"
    },
    {
      "id": "option-2",
      "text": "To stop all teams asking questions"
    },
    {
      "id": "option-3",
      "text": "To collect decisions into one final brief"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "统一简报让设计依据已整合决定，避免自行裁决冲突。它不剥夺提问，也不是把所有矛盾原样丢给设计，抄送范围不能代替清楚整合责任。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写Imani的协调邮件，摘要文字待核尺寸依赖空间，列教育与场地周二各截止、设计周三接续，回复同线程注明事项，说明你汇总最终简报。",
  "successCriteria": [
    "三方动作截止",
    "依赖不猜尺寸",
    "回复与整合点"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello all, the descriptions are ready for checking, while panel sizes depend on the available space. Education: please send wording corrections by Tuesday noon. Venue: please confirm usable widths by Tuesday afternoon. Design can then propose layouts on Wednesday using those inputs. Please reply in this thread and identify the item you address. I'll collect the decisions into one final brief so design has a consistent reference. Thanks, Imani.",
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
  "prompt": "用表给三团队交接，每位同伴复述自己的动作及前置输入；主持检查是否有人以为只要被抄送就算分工完成。",
  "successCriteria": [
    "责任到领域",
    "时序依赖明确",
    "整合人清楚"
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
  "prompt": "新情境：成人课程手册中，教学组周四午前核课程简介，行政周四下午核价格，排版周五收到两项后出样，由你Milo汇总单一简报。写协调信，回复同线程标事项，不让排版猜价格。",
  "successCriteria": [
    "教学行政排版分工",
    "周四输入周五接续",
    "Milo统一简报"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hello everyone, the course booklet needs two inputs before layout. Teaching: please check the descriptions by Thursday noon. Administration: please confirm prices by Thursday afternoon. Layout can prepare a sample on Friday after both inputs arrive, rather than guessing missing prices. Please reply in this thread and state which item you address. I'll combine the agreed information into one brief for the layout team. Thanks, Milo.",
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
  "markdown": "关表回答：抄送所有人是否自动代表有人负责整合？设计尺寸前要什么？核对不代表，需场地可用宽度。明天用课程手册写一封含三个角色的协调信，检查每个动作截止和依赖都有对应人。最终简报应反映决定而不是未经处理的冲突堆叠，不能让下游靠猜来填价格或尺寸。"
}
```
