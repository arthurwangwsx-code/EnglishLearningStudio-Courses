# 完成服务跟进任务 · Follow Up on a Service Issue

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-010",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "完成服务跟进任务",
  "titleEnglish": "Follow Up on a Service Issue",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "主动说明已做核查与待完成事项",
    "给顾客清楚的下一次更新安排及核验任务"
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
  "markdown": "虚构成人课程材料缺页问题跟进，状态为故事设定，不访问真实用户文档。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A follow-up that closes the information gap\n\nA customer reported that a course pack ended at page six although the task referred to page eight. The assistant has now checked the sent file and found that the wrong version was attached. A complete ten-page pack has been located, but the replacement has not yet been sent. The assistant will send it by four today and ask the customer to check that page eight is visible. The issue should not be described as resolved until the replacement reaches the customer and the relevant page can be opened. A useful follow-up says what was found, what will happen next and when the customer will hear more.\n\n顾客报资料到六但任务指八，员工现查已发附件确错版，找到完整十页但尚未发；今天四点前发，请顾客核八页可见。替换到顾客并可开相关页前不能称解决。跟进说明发现、下一步、何时消息。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/customers-service-010.png",
  "alt": "缺页跟进表：已核错附件，找到十页全版尚未发，今天十六点前发替换，请顾客核第八页，送达可见后再称解决。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "has checked/has located是已做，hasn't sent yet是仍未做，will send by four下一步。Please check that page eight opens给顾客具体核验，不只泛问是不是好了。resolved应对应最终可使用，而非找到源文件就自判顾客已收到。服务跟进可以简短清楚，承认错版与提出行动比重复道歉更有用。",
  "examples": [
    {
      "english": "We found that the wrong version was attached.",
      "chinese": "查到附件错版。"
    },
    {
      "english": "The complete pack is ready, but hasn't been sent yet.",
      "chinese": "全版找到但未发。"
    },
    {
      "english": "Please check that page eight opens after the replacement arrives.",
      "chinese": "替换到后请核第八页可开。"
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
  "prompt": "当前什么还没做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Checking which file was sent"
    },
    {
      "id": "option-2",
      "text": "Finding a complete pack"
    },
    {
      "id": "option-3",
      "text": "Sending the replacement to the customer"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "员工已查附件错版、已找到十页全版，但明确替换未发。状态汇总要逐步保留，不能因为文件准备好了就误称顾客端已收到并可用。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "何时可据本题称解决？",
  "choices": [
    {
      "id": "option-1",
      "text": "After the replacement arrives and page eight opens"
    },
    {
      "id": "option-2",
      "text": "As soon as the assistant sees a complete source file"
    },
    {
      "id": "option-3",
      "text": "Before acknowledging the customer's report"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "解决按顾客收到且相关页能开核验，不以员工自己的源文件可见替代。前两步核查有用但不是最终消费结果，跟进应让用户知道还需什么。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写跟进消息，承认已查错附件、找到十页全版但尚未发，今天四点前发并请顾客核第八页，未送达核验前不自称问题解决。",
  "successCriteria": [
    "已做未做分开",
    "四点前发送承诺",
    "顾客端核验具体"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for reporting the missing page. I've checked the original attachment and found that we sent the wrong version. The complete ten-page pack has been located, but the replacement hasn't been sent yet. I'll send it by four today. When it arrives, please check that page eight opens. I'll keep the issue open until the replacement reaches you and that page is usable.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "顾客问已经修好了吗，你讲真实阶段、下一步时间和顾客核什么，不拿找到文件当送达。",
  "successCriteria": [
    "阶段清楚",
    "不无限泛说处理中",
    "最终使用结果有核验"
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
  "prompt": "新情境：成人活动票日期错，已核登记周日、旧票周六，正确票已准备未发，明早九点前发，请顾客核日期显示。写跟进，不称已换到顾客手机。",
  "successCriteria": [
    "登记与旧票事实",
    "未发与九点前",
    "核日期为完成条件"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've checked the registration: the event is Sunday, but the earlier ticket showed Saturday. A corrected ticket is ready and hasn't been sent yet. I'll send it by nine tomorrow morning. Please check that the displayed date is Sunday when it arrives. I won't describe the issue as resolved until the corrected ticket has reached you and the date is visible correctly.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭表回答：找到全版是否等于顾客已可使用？跟进应要求核什么具体页面？核对不等，第八页能开。明天换票日期跟进，分别列查到、准备好、尚未送、下次时间和顾客端结果。服务关闭应依据实际使用恢复，不靠内部准备状态；明确下一步能减少顾客反复追问。"
}
```
