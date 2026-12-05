# 提出条件式建议 · Make a Conditional Proposal Both Sides Can Check

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "negotiation-decisions-013",
  "revision": 2,
  "categoryId": "negotiation-decisions",
  "title": "提出条件式建议",
  "titleEnglish": "Make a Conditional Proposal Both Sides Can Check",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "使用if provided表达互相关联的建议条件",
    "核实条件责任时点而不隐藏额外要求"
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
  "markdown": "虚构小公司委托工作坊资料设计，语言练习不构成真实法律条款建议。"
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
      "name": "Client — June"
    },
    {
      "id": "d",
      "name": "Designer — Leo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Could you deliver the revised handout on Thursday? We have a customer workshop on Friday and need time to prepare the room.",
      "chinese": "修订讲义周四交可吗？周五客户会要时间准备。"
    },
    {
      "id": "turn-02",
      "roleId": "d",
      "english": "Thursday could work if we receive the final text by Tuesday noon and the change stays within the existing two-page layout. Adding pages would need a different estimate.",
      "chinese": "周二午前终文到、变更在两页内可考虑周四；加页需重估。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "We can keep two pages. I will coordinate the text, but our product colleague needs to check one paragraph before I can call it final.",
      "chinese": "可保两页，我统文但产品同事还核一段才终。"
    },
    {
      "id": "turn-04",
      "roleId": "d",
      "english": "Then please confirm whether that check can finish by Tuesday noon. I don't want the conditional Thursday proposal to be read as an unconditional commitment if the input changes.",
      "chinese": "请核该审能否周二午前，别将条件周四当输入变也无条件保证。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Understood. I'll ask today. If the paragraph is still open, I'll tell you before the deadline so we can agree a revised plan.",
      "chinese": "今天问，仍未决会截止前说再定计划。"
    },
    {
      "id": "turn-06",
      "roleId": "d",
      "english": "Good. Let's write the two conditions, your input responsibility and the update point in the summary. That way we can both check whether the proposal is ready to accept.",
      "chinese": "摘要写两条件你的输入责任更新点，双方可查是否可接受。"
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
  "explanation": "could work if…提出条件可行，provided final text…表达同类前提，不等于will deliver无条件。within the existing two pages明确范围，final needs product check说明输入成熟度。双方责任不应藏在小字里，write conditions in summary可读回核验；一方说能协调也不自动证明所有段落已经批准。",
  "examples": [
    {
      "english": "Thursday could work if final text arrives by Tuesday noon.",
      "chinese": "终文周二午前到则周四可考虑。"
    },
    {
      "english": "The proposal assumes changes stay within two pages.",
      "chinese": "提案前提是变更不超两页。"
    },
    {
      "english": "If an input remains open, tell us before the deadline.",
      "chinese": "输入未决请截止前说。"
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
  "prompt": "周四提案有哪两条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Any text at any time and unlimited pages"
    },
    {
      "id": "option-2",
      "text": "Final text by Tuesday noon and changes within two pages"
    },
    {
      "id": "option-3",
      "text": "The client never needs to reply"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "设计方明确终文时点与两页范围，加页需另估。提案不能被概括为无论输入与范围怎样都周四交，双方摘要应让条件易看易核。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "June还需核什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Whether the product paragraph check can finish by Tuesday noon"
    },
    {
      "id": "option-2",
      "text": "Whether Thursday can be renamed Tuesday"
    },
    {
      "id": "option-3",
      "text": "Whether the designer has accepted every future change"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "产品同事一段还审，June需确认审时满足终文截止。协调责任不等于该审已完成，更不是授权无限后改或任意重命名日期来满足条件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写条件提案摘要，周二午前终文且两页内才讨论周四交，June统文并核产品段，今天询时间、未决截止前通知再定，不把条件承诺写无条件。",
  "successCriteria": [
    "两条件显著",
    "输入责任及核查",
    "未决更新机制"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thursday delivery could work if final text arrives by Tuesday noon and changes remain within the existing two-page layout. June will coordinate the text and check whether the product paragraph can be approved in time. If it remains open, she will tell us before the deadline so we can agree a revised plan. These conditions belong in the summary; the proposal should not be described as an unconditional Thursday commitment.",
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
  "prompt": "伙伴把提案读成无条件周四，你用if说明两前提并问输入负责人能否确认，不重复空泛也许。",
  "successCriteria": [
    "条件具体可查",
    "双方动作明确",
    "不藏范围改变"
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
  "prompt": "新情境：小公司海报周五可交若周三十点前最终照片文字到且单一尺寸，客户Milo统素材、仍核一张图。写条件摘要和缺输入提前通知，不保证多尺寸同交。",
  "successCriteria": [
    "周三十点终素材",
    "单尺寸范围",
    "Milo未核图及更新"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Friday delivery could be possible if final photos and text arrive by ten on Wednesday and the poster remains one size. Milo will coordinate the material and confirm the remaining photograph check. If that input is still open, he should notify us before the deadline so we can revise the plan. A multi-size request would need reassessment; it is not included in the same conditional delivery statement.",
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
  "markdown": "闭书回答：could work if与无条件will交付相同吗？输入统筹人是否代表全部已核？核对不同，也不代表。明天用单尺寸海报提条件，写谁何时核哪输入和未决如何通知。条件建议应让双方更易判断能否接受，不是先用一句肯定吸引对方，再把重要限制藏在看不见的位置。"
}
```
