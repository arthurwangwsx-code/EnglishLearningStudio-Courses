# 判断论证中的假设 · Find the Assumption behind an Argument

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-017",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "判断论证中的假设",
  "titleEnglish": "Find the Assumption behind an Argument",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "区分论点证据和隐含假设",
    "检验结论需要但尚未证明的前提"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading",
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
  "markdown": "阅读虚构社区活动预约讨论记录。两人用反例检查推理，不因喜欢某方案就忽略隐含前提。"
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
      "name": "Ruth"
    },
    {
      "id": "b",
      "name": "Ellis"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "The proposal says we should close the walk-in booking desk because most visitors already use the online form. It cites last month's records: eighty out of a hundred bookings were submitted online.",
      "chinese": "提案称多数用线上所以关现场，证据上月百单八十线上。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "That supports the claim that online booking is common among recorded bookings. It doesn't show that every person who needs an activity can use the form without help.",
      "chinese": "支持已记录订单线上常见，不证所有需求者能独立用表。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "So the move from most bookings to no desk assumes that the remaining users can switch, or have another workable way to book. The proposal hasn't demonstrated that.",
      "chinese": "从多数到无现场假设余者可转或有可行替代，未证明。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Exactly. It also counts successful bookings, not people who tried and gave up. We should ask who is absent from the records before treating them as a complete picture of need.",
      "chinese": "还只数成功单，不数放弃者，先问谁缺记录。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "If several visitors can only book with desk support, that would weaken the claim that the desk is unnecessary. It wouldn't prove the online form is useless for everyone else.",
      "chinese": "若有人仅能靠现场，削不必要论点，不证线上全无用。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Let's request evidence about those users and possible alternatives. Testing an assumption is a way to improve the decision, rather than simply choosing a side based on whether we like technology.",
      "chinese": "要该群体及替代证据，检假设改善决定而非按技术喜恶站队。"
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
  "explanation": "assumption是从证据走向结论所依赖却未证明的前提，不一定是作者故意隐瞒。eighty online支持常见，但close desk还需余者可转或替代可行。weaken不等于disprove everything，反例只削相应推理桥梁。successful bookings的样本可能漏未成功者，先检查所数对象再问结论跨了哪一步，不把所有未知都随意叫假设。",
  "examples": [
    {
      "english": "The records cover successful bookings.",
      "chinese": "记录涵盖成功预约。"
    },
    {
      "english": "The conclusion assumes other users can switch.",
      "chinese": "结论假设其余人能转。"
    },
    {
      "english": "That counterexample weakens the claim, not every use of the form.",
      "chinese": "反例削该主张，非所有线上用途。"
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
  "prompt": "关闭现场台的关键未证前提是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The eighty online bookings existed"
    },
    {
      "id": "option-2",
      "text": "The remaining users can switch or use a workable alternative"
    },
    {
      "id": "option-3",
      "text": "No visitor ever uses any technology"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "八十线上为给定证据，结论还需余者能改方式或有替代。声称无人用技术与证据矛盾，也不是提案依赖的前提；要找证据至结论的桥梁。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "发现有人只能靠现场支持会怎样？",
  "choices": [
    {
      "id": "option-1",
      "text": "It proves online booking never works for anyone"
    },
    {
      "id": "option-2",
      "text": "It has no relevance to removing the desk"
    },
    {
      "id": "option-3",
      "text": "It weakens the claim that the desk is unnecessary"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "该群体正好挑战可完全取消的必要前提，但并不抹去八十线上成功。反例作用要限定到对应结论，避免把部分问题扩大为工具全面无效。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写推理评估，按论点、证据、隐含假设、样本遗漏和所需新证据组织。保留八十/百是成功预约，不能说等于八成所有居民已能独立在线。",
  "successCriteria": [
    "推理桥梁明确",
    "样本范围准确",
    "反例影响适度"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The proposal uses eighty online bookings out of a hundred successful bookings to argue that the desk is unnecessary. That evidence shows online use is common in the records. Removing the desk also assumes other users can switch or have workable alternatives. Failed attempts may be missing from the sample. We need evidence about those users before deciding, rather than treating successful bookings as every resident's ability.",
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
  "prompt": "先复述主张与证据，再说“这需要假设……”并给一个可检验反例；说明反例具体削弱哪部分。",
  "successCriteria": [
    "假设不同于证据",
    "反例相关",
    "不全盘夸大"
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
  "prompt": "新情境：课程经理因二十位问卷答复者十八人喜欢录播，主张取消全部现场问答；未回应者与需当场帮助者未知。写假设分析和补证问题，不把十八人喜好当全员能力。",
  "successCriteria": [
    "新调查范围",
    "取消结论桥梁",
    "缺样本需补证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Eighteen of twenty respondents prefer recorded lessons, but cancelling every live question session requires more than that preference count. The argument assumes people who need immediate help can use an adequate alternative, and that non-respondents have no different needs. We should ask about those groups and unresolved questions. Their existence could weaken the cancellation claim without making recorded lessons worthless for everyone.",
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
  "markdown": "闭书回答：八十线上证明所有需求者能独立预约吗？反例会否让整个网络工具全无价值？核对不证明与不会。明天选一虚构建议画证据→假设→结论，再写检验假设的问题。也问数据没出现的人是谁；遗漏影响推论范围。辨假设不是猜作者动机，而是找逻辑需要的前提并寻找可支持或削弱它的事实。"
}
```
