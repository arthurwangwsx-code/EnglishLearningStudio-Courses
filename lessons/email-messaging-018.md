# 协调多方邮件立场 · Represent Several Teams in One Email

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-018",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "协调多方邮件立场",
  "titleEnglish": "Represent Several Teams in One Email",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "在邮件中公平呈现多方关切和条件",
    "区分共同认可部分与未授权的额外承诺"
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
  "markdown": "虚构团队安排成人职业分享活动，比较线上与现场安排；不同角色的顾虑均为虚构。"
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
      "name": "Cam — coordinator"
    },
    {
      "id": "f",
      "name": "Faye — finance"
    },
    {
      "id": "a",
      "name": "Andre — access support"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "I'm drafting the email about the career-sharing event. Before I send it, I want to check that I represent both teams accurately. Faye, what can I say about the budget?",
      "chinese": "发职业分享活动邮件前核双方原意，Faye预算可怎么写？"
    },
    {
      "id": "turn-02",
      "roleId": "f",
      "english": "We can fund the existing room and basic recording. We haven't approved extra equipment hire. Please don't summarise that as finance opposing online access; the issue is the uncosted equipment request.",
      "chinese": "可付现房间与基础录制，额外设备租赁未批。别概括财务反对线上参与，问题是未核价设备。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "And please don't say a recording meets every access need. Some participants want to ask questions during the event. We should explore a live option, but I can't promise it works without checking the setup and support.",
      "chinese": "也别说录像满足全部需求，有人想现场问；应探直播选项，但未查设置支持不能保证。"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "Then I can state the funded baseline, the reason to explore live participation and the checks still required. Would it be fair to propose a costed option for review, rather than describe a live service as already agreed?",
      "chinese": "可写已资助基础、探索实时参与理由及所需核查，提待审成本方案而非已定直播服务，公平吗？"
    },
    {
      "id": "turn-05",
      "roleId": "f",
      "english": "Yes. Please ask for the equipment cost separately so we can assess the additional amount. It should not be hidden inside the existing room budget.",
      "chinese": "对，单列设备费评估额外金额，别藏现房费里。"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "That wording reflects my concern too. We can ask participants which interaction they need, while making clear that the final live arrangement is still being assessed.",
      "chinese": "也反映我关切，可问需要何种互动，同时说明最终实时方案还在评估。"
    },
    {
      "id": "turn-07",
      "roleId": "c",
      "english": "I'll send you the draft for an accuracy check, with the funded plan and proposed addition clearly separated.",
      "chinese": "草稿请核准确性，分已资助与拟新增。"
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
  "explanation": "represent accurately要求呈现他方原意，不把预算未批贴成反对访问。funded baseline与proposed addition区分现有授权和新增，costed option有费用信息才可比较。would it be fair to…?邀请纠正，meets every need是过宽概括须避免。邮件可以呈现共享目标，同时保留实质差异而不是假称一致承诺一项未验证服务。",
  "examples": [
    {
      "english": "The funded baseline is separate from the proposed addition.",
      "chinese": "已资助基础与拟新增分开。"
    },
    {
      "english": "The issue is uncosted equipment, not opposition to participation.",
      "chinese": "问题是设备未核价，不是反对参与。"
    },
    {
      "english": "Would this wording represent both concerns accurately?",
      "chinese": "此措辞准确呈现双方关切吗？"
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
  "prompt": "财务的具体边界是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "No one may participate online under any circumstances"
    },
    {
      "id": "option-2",
      "text": "Existing room and basic recording funded; extra hire not yet approved"
    },
    {
      "id": "option-3",
      "text": "All extra equipment can be hidden in the room budget"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Faye明确资金覆盖既有房与基础录制，新增租赁须单列核价评估。把其说成全面反线上或允许藏费用都背离原意，会把有限预算边界变成错误立场。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Andre希望避免什么过度概括？",
  "choices": [
    {
      "id": "option-1",
      "text": "That a recording meets every access need"
    },
    {
      "id": "option-2",
      "text": "That some people want to ask live questions"
    },
    {
      "id": "option-3",
      "text": "That a live setup needs checking"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "他强调有人需要实时问答，录像不代表满足所有需求；同时承认实时设置要检查。后二项正是其意见，不能为了综合而把这些真实边界删掉。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写协调邮件摘要，公平呈现已资助房间基础录制、实时问答需求、额外设备待单列核价与设置支持检查，提出成本方案待评估，不写所有需求已满足或财务全面反对。",
  "successCriteria": [
    "已资助新增分清",
    "双方关切不贴标签",
    "具体评估下一步"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The current budget covers the existing room and basic recording. Some participants need live questions, so recording alone should not be described as meeting every need. We propose assessing a live option, with equipment hire costed separately and the setup and support checked first. Finance has not approved that addition; its concern is the uncosted request, not opposition to participation. Please check whether this summary represents both teams accurately before we circulate it.",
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
  "prompt": "扮协调人复述两团队意见，伙伴故意把一方说成反对参与，你用具体边界纠正并回到下一步。",
  "successCriteria": [
    "不人格化分歧",
    "需要与能力分开",
    "邀请准确性核对"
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
  "prompt": "新情境：成人夜校现预算有纸本讲义，学习支持组想有大字版，制作组说未查页数印费而非拒绝。写多方邮件，承认可读需求，单列大字版页数费用待核，不保证纸本满足所有人。",
  "successCriteria": [
    "现预算与新增清楚",
    "制作组原意公平",
    "可读需求不被抹平"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The current budget includes the standard printed handout. Learning support has identified a need to explore a larger-print version; the standard copy should not be assumed to suit everyone. Production has not rejected the request but needs to check the page count and additional printing cost. Let's assess that option separately and confirm the practical arrangement after those checks. Please correct this summary if it misrepresents either team's concern.",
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
  "markdown": "闭书回答：未批额外设备是否等于反对线上？录像是否可自动宣称满足所有人？核对都不能。明天把大字版情境分成已支持、需求、待核新增三栏再写邮件。公平综合不是把不同意见磨成虚假一致，应让每方读完仍能认出自己原意与真实约束。请原发言者核对你的摘要。"
}
```
