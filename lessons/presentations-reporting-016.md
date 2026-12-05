# 区分相关与因果表述 · Distinguish an Association from a Causal Claim

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-016",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "区分相关与因果表述",
  "titleEnglish": "Distinguish an Association from a Causal Claim",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "准确描述同时变化而不自动声称造成效果",
    "提出其他解释与适合当前证据的结论"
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
  "markdown": "虚构成人学习中心更换欢迎卡后的到访报告，数据为原创思辨练习，不是真实效果研究。"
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
      "id": "p",
      "name": "Presenter — Rhea"
    },
    {
      "id": "q",
      "name": "Questioner — Joel"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "p",
      "english": "After we introduced the new welcome card, return visits rose from fifteen in one month to twenty-two in the next. That is an encouraging change, but the timing alone does not show that the card caused it.",
      "chinese": "换欢迎卡后，回访从一月十五次到次月二十二次；变化鼓舞，但时间先后不证卡造成。"
    },
    {
      "id": "turn-02",
      "roleId": "q",
      "english": "The card explained the activities more clearly. Isn't that enough to call it the reason people returned?",
      "chinese": "卡更清楚讲活动，还不够说它是回访原因吗？"
    },
    {
      "id": "turn-03",
      "roleId": "p",
      "english": "It is a possible explanation, not an established one. We also changed the evening timetable, and the second month included a popular guest event. Either change might have influenced return visits.",
      "chinese": "是可能解释非已确定，还改晚间表且次月有受欢迎嘉宾场，都可能影响回访。"
    },
    {
      "id": "turn-04",
      "roleId": "q",
      "english": "So should we remove the card from the report altogether because we can't prove an effect?",
      "chinese": "不能证效果就从报告完全删卡吗？"
    },
    {
      "id": "turn-05",
      "roleId": "p",
      "english": "No. We can report that the card was introduced and that visits rose during the same period. We should label the proposed link as a hypothesis and mention the other changes, rather than give one action all the credit.",
      "chinese": "不用。可报引入卡与同期回访升，把联系标假设并说其他变化，不给单动作全功。"
    },
    {
      "id": "turn-06",
      "roleId": "q",
      "english": "What would be a sensible next question for the team?",
      "chinese": "团队下一合理问题是什么？"
    },
    {
      "id": "turn-07",
      "roleId": "p",
      "english": "We could ask what information would help distinguish those explanations. For now, the claim should remain a change observed alongside several interventions, not a measured effect of the card alone.",
      "chinese": "可问哪些信息有助区分解释。现在只是多项变化同期观察，不是卡单独测得效果。"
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
  "explanation": "rose after X描述时间顺序，was caused by X增加因果断言，不能仅凭相邻两月替换。alongside/during the same period表达共现，possible explanation/hypothesis标解释状态。not enough to establish不是证明完全无效；可以如实记录新卡及变化，再提出区分解释的问题，不必在全部归功和全部删除之间二选一。",
  "examples": [
    {
      "english": "Visits rose after the card changed, but timing alone doesn't establish causation.",
      "chinese": "换卡后回访升，但先后本身不确立因果。"
    },
    {
      "english": "Several changes occurred during the same period.",
      "chinese": "同期有多项变化。"
    },
    {
      "english": "The proposed link remains a hypothesis.",
      "chinese": "所提联系仍是假设。"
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
  "prompt": "当前哪句最符合证据？",
  "choices": [
    {
      "id": "option-1",
      "text": "The card alone caused seven additional visits"
    },
    {
      "id": "option-2",
      "text": "Visits rose during a period with several changes"
    },
    {
      "id": "option-3",
      "text": "The card has been proven to have no effect"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "原文只有同期变更与十五到二十二的观察，卡、时间表、嘉宾活动均可能有关。不能确定卡单独造成，也不能从证据不足反推卡必定无效。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么不必把卡完全删出报告？",
  "choices": [
    {
      "id": "option-1",
      "text": "Any mentioned action automatically becomes a proven cause"
    },
    {
      "id": "option-2",
      "text": "Other changes are irrelevant by definition"
    },
    {
      "id": "option-3",
      "text": "Its introduction can be reported factually while causal interpretation stays qualified"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "卡确实在此虚构情境引入，可作为事实报告，解释联系则标假设并保留其他变化。区分事实和推断可同时避免夸大和无理由删除有关信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写一段报告，列回访十五到二十二、新卡同期引入、时间表和嘉宾活动也变；卡可为解释但不能独领因果，提出需要区分解释的信息，别反说已证无效。",
  "successCriteria": [
    "观察数值与时间",
    "其他解释及假设标签",
    "不作两极因果断言"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Return visits rose from fifteen to twenty-two after the welcome card was introduced. However, the timetable also changed and the second month included a popular guest event. The card may be relevant, but these figures do not isolate its effect. We should report the changes together and treat the proposed link as a hypothesis. The next question is what information could help distinguish these explanations, rather than whether to give the card all the credit or erase it from the report.",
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
  "prompt": "伙伴追问是不是卡没用，你说明证据不足与证明无效不同，再说当前可支持的表述。",
  "successCriteria": [
    "相关因果分开",
    "不被二选一牵走",
    "可说事实仍明确"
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
  "prompt": "新情境：成人读书活动换海报后报名从十八到二十五，同期换周日且加嘉宾。写汇报，保留海报更换事实、人数变化和其他解释，不宣称海报必然造成七人或已证无效。",
  "successCriteria": [
    "十八二十五正确",
    "周日嘉宾并列",
    "假设而非单因果"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Registrations rose from eighteen to twenty-five after the poster changed, but the event also moved to Sunday and added a guest speaker. The poster is one possible explanation, not an isolated cause established by these counts. We can report all three changes and the observed increase while asking what information would distinguish their contributions. The evidence does not justify attributing all seven additional registrations to the poster, nor does it prove that the poster had no effect.",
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
  "markdown": "闭书回答：after与caused by含义一样吗？不能确立效果是否等于已证无效？核对不一样，也不等于。明天用海报周日嘉宾情境说一段，圈观察与解释，提出一个区分解释的问题。清楚表达证据边界不应把所有事实说得含糊，人数变化可确定，谁造成变化仍待判断。"
}
```
