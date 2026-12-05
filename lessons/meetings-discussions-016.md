# 处理多方立场冲突 · Make Conflicting Priorities Visible

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-016",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "处理多方立场冲突",
  "titleEnglish": "Make Conflicting Priorities Visible",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "区分各方立场及背后的具体约束",
    "先确认共同目标再寻找可比较的折中"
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
  "markdown": "虚构出版社讨论样书寄送。三方有不同职责，练习不把分歧归结为谁不合作。"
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
      "name": "Asha — chair"
    },
    {
      "id": "s",
      "name": "Ben — sales"
    },
    {
      "id": "o",
      "name": "Cleo — operations"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Before we choose a date, I'd like to understand what each team needs to protect. We all want reviewers to receive useful samples, but that doesn't mean our constraints are identical.",
      "chinese": "选日期前先了解各团队要保护什么；共同希望评审收到有用样书，但约束不同。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "Sales would prefer dispatch on Monday because reviewers have asked for an early look. Sending everything later could shorten their reading time, although they haven't given us a fixed deadline.",
      "chinese": "销售倾向周一寄，评审想早看；晚寄可能压缩阅读时间，但没有硬性截止。"
    },
    {
      "id": "turn-03",
      "roleId": "o",
      "english": "Operations can't promise all copies on Monday. The final packing check is scheduled for Tuesday. A partial shipment may be possible, provided we can identify which copies are ready without skipping that check.",
      "chinese": "运营无法承诺周一全寄，最终包装检查周二；可辨认合格样书且不跳检查的话也许分批。"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "So the disagreement isn't simply early versus late. Ben is protecting reading time, and Cleo is protecting a reliable dispatch process. Have I represented both concerns fairly?",
      "chinese": "分歧不只是早晚：阅读时间与可靠寄送。这样复述公平吗？"
    },
    {
      "id": "turn-05",
      "roleId": "s",
      "english": "Yes. A small checked batch for the reviewers who requested early copies might meet the immediate need. I could confirm those names today instead of treating every reviewer as equally urgent.",
      "chinese": "是。先给明确要求早看的评审寄已检小批也许可行；今天核姓名，不把全部都视作同样紧急。"
    },
    {
      "id": "turn-06",
      "roleId": "o",
      "english": "That gives us something concrete to assess. I'll check capacity for that batch, but please record it as an option until we know the quantity and inspection results.",
      "chinese": "可以具体评估容量，但数量与检查结果未明前只记选项。"
    },
    {
      "id": "turn-07",
      "roleId": "c",
      "english": "Agreed. We'll compare the partial-batch option after both checks. We haven't committed to Monday or relaxed the packing requirement.",
      "chinese": "两项核查后再比较分批选项，尚未承诺周一或放松包装要求。"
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
  "explanation": "position是表面的提案，如Monday dispatch；underlying concern是希望保护的阅读时间或检查可靠性。what needs to be protected引出原因，have I represented…fairly?让当事人纠正主持复述。might与provided保留条件，option until…区分待评估与已承诺。不以折中为名忽略硬约束，也不把没有明确截止的愿望擅自升级为刚性要求。",
  "examples": [
    {
      "english": "What constraint is your preferred date intended to protect?",
      "chinese": "偏好日期是在保护什么约束？"
    },
    {
      "english": "Have I represented both concerns fairly?",
      "chinese": "两方关切复述得公平吗？"
    },
    {
      "english": "A partial batch might work, provided every copy passes the check.",
      "chinese": "每本通过检查前提下，小批也许可行。"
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
  "prompt": "哪项准确描述目前结果？",
  "choices": [
    {
      "id": "option-1",
      "text": "A partial shipment will be assessed after quantity and inspection checks"
    },
    {
      "id": "option-2",
      "text": "All copies are confirmed for Monday without inspection"
    },
    {
      "id": "option-3",
      "text": "Reviewers have imposed a fixed deadline"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "三方只把已检小批视为可评估选项，仍需数量与检查结果。原文明确评审未给硬截止，运营也未承诺周一全寄或免检，不能把意愿写成承诺。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "主持为什么复述两方各要保护的东西？",
  "choices": [
    {
      "id": "option-1",
      "text": "To expose constraints and allow correction before comparing options"
    },
    {
      "id": "option-2",
      "text": "To prove the sales team is uncooperative"
    },
    {
      "id": "option-3",
      "text": "To remove the need for operational checks"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "主持把早晚立场转为阅读时间与寄送可靠性，邀请双方确认。这能给比较替代方案提供基础，不是给人贴标签，更不代替实际检查。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给缺席同事写会议摘要，解释共同目标、销售与运营各自约束，以及小批选项需要哪些核查；明确尚未承诺周一，避免把分歧写成某团队阻挠。",
  "successCriteria": [
    "共同目标与双方面向",
    "小批条件和负责人",
    "选项不同于承诺"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Both teams want useful samples to reach reviewers. Sales is protecting reading time; operations needs a reliable packing check. Reviewers requested an early look but set no fixed deadline. Ben will identify the people requesting early copies, and Cleo will assess a checked partial batch. That option remains conditional on quantity and inspection results. Monday dispatch has not been promised, and the packing requirement remains in place.",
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
  "prompt": "轮流扮主持、销售、运营，各说立场背后的关切；主持复述并邀请纠正，再提出有条件选项。",
  "successCriteria": [
    "不把人标签化",
    "复述允许纠正",
    "清楚区分待评估"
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
  "prompt": "新情境：成人夜校想尽早开放选课，教务须先核教室，宣传想周五宣布。写主持总结，提出先公布意向登记的选项，但未核教室不能承诺正式名额。",
  "successCriteria": [
    "解释宣传教务各自需求",
    "意向登记待评估",
    "不虚报正式名额"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We share the aim of helping learners plan early. Publicity wants a Friday announcement, while administration needs to confirm room availability before promising places. An interest-registration notice could be worth assessing, provided it clearly says that places are not yet confirmed. Let's check the wording and room status first. We have an option to explore, rather than an agreement to open formal enrolment on Friday.",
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
  "markdown": "闭书回答：各方提出的日期和要保护的约束有什么不同？小批寄送是否已经获承诺？核对立场是周一等方案，关切是阅读时间与可靠检查；小批仍待数量及检查核实。明天用夜校情境复述两方，再请对方纠正，不能把没有硬截止的早看愿望升级为必须违背检查的命令。"
}
```
