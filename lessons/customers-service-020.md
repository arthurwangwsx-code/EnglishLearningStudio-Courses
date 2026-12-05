# 客户问题综合挑战 · Handle a Customer Problem from Clarification to Follow-up

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-020",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "客户问题综合挑战",
  "titleEnglish": "Handle a Customer Problem from Clarification to Follow-up",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "整合需求、影响、事实、替代选择和后续核验",
    "在复杂接待中保留明确接续责任及记录"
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
  "markdown": "虚构成人社区演出团体租用展示架的综合服务情境，库存与选项为故事设定。"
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
      "name": "Customer — Asha"
    },
    {
      "id": "s",
      "name": "Staff — Theo"
    },
    {
      "id": "l",
      "name": "Lead — Mira"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "We reserved four wide display stands for tonight's adult performance. You've prepared four narrow ones. Our large posters don't fit, and we have only an hour before setup begins.",
      "chinese": "今晚成人演出订四宽架却备四窄架，大海报放不下，一小时后布置。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I'm sorry this affects your setup. Let me confirm the requirement: four wide stands for the large posters, not simply four stands of any size. I'll check the reservation and current stock with the lead.",
      "chinese": "抱歉影响布置，核是四宽架配大海报非任意四架，查预约与现库存。"
    },
    {
      "id": "turn-03",
      "roleId": "l",
      "english": "The reservation does specify wide stands. We have two ready here. Another two may be available at the nearby store, but I need to confirm that before offering collection there.",
      "chinese": "预约确写宽，这里两备好，邻店也许另两，先核再提去取。"
    },
    {
      "id": "turn-04",
      "roleId": "c",
      "english": "We can take the two here. Sending someone elsewhere is possible only if the other two are definitely ready and the journey fits our setup time.",
      "chinese": "先取这两，另一人去邻店须确有两架且路程赶得上。"
    },
    {
      "id": "turn-05",
      "roleId": "l",
      "english": "I'll check availability and the collection arrangement now, then report back within ten minutes. If confirmed, I'll give the location and collection details so you can judge the journey. If not, I'll say so and discuss the remaining options rather than send you on an uncertain trip.",
      "chinese": "现在核有无和取件安排，十分钟内报；确认后给地点细节供判路程，不行明说再谈，不让你白跑。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "I'll keep one case note with the reservation mismatch, two stands ready here and two still being checked. Mira owns the next update, so you won't need to repeat the issue to another colleague.",
      "chinese": "一记录写预约不符、本地两好、另两核中，Mira下更新负责，免重讲。"
    },
    {
      "id": "turn-07",
      "roleId": "c",
      "english": "Please also check with us after the handover that the stands actually fit the posters. Having four items collected won't help if they are still the wrong size.",
      "chinese": "交接后还请核真的适配海报，拿四件仍错尺寸无用。"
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
  "explanation": "not simply four of any size把数量与关键规格分开。may be available不是已确认，only if…回应旅程和布置时间条件。report back within ten minutes给责任人信息更新时间，one case note减少重复交接。actually fit the posters是最终使用核验，四件交出不等于需求解决；全链服务需按真正用途而非内部计件关闭。",
  "examples": [
    {
      "english": "The need is four wide stands, not four of any size.",
      "chinese": "需求四宽架非任意四架。"
    },
    {
      "english": "I'll confirm availability before sending you elsewhere.",
      "chinese": "让你去别处前先确认有货。"
    },
    {
      "english": "Let's check that the stands fit the posters after handover.",
      "chinese": "交接后核架确适配海报。"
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
  "prompt": "目前已确认可取什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Four wide stands at the nearby store"
    },
    {
      "id": "option-2",
      "text": "Two wide stands here; another two are still being checked"
    },
    {
      "id": "option-3",
      "text": "Four narrow stands definitely meet the customer's need"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "负责人核预约确宽，本地两宽架准备好，邻店另两仅可能要查。四窄架虽数量对但规格不符，不能以件数满足替代大海报的实际适配需求。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "最终核验为何不只数四件？",
  "choices": [
    {
      "id": "option-1",
      "text": "The stands must fit the large posters, not merely match the quantity"
    },
    {
      "id": "option-2",
      "text": "A case note automatically proves the problem is solved"
    },
    {
      "id": "option-3",
      "text": "Any size works after an apology"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "顾客明确海报不适配是核心，交出四个错尺寸依然无用。记录与道歉有帮助但不改变物品能力，完成应核真实用途和规格而非仅内部交接状态。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写综合服务摘要，含预约四宽架却备窄、本地两宽可取邻店两待核、Mira十分钟更新、顾客按确认地点旅程决定、一记录免重讲、交接后核海报适配。",
  "successCriteria": [
    "需求事实与缺口准确",
    "条件责任时间选择齐",
    "最终使用核验"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The reservation is for four wide stands, but narrow ones were prepared. Two wide stands are ready here; another two at the nearby store remain unconfirmed. Mira will check stock and collection details and update the customer within ten minutes. The customer will judge any journey against setup time after receiving confirmed details. Keep one case note so the issue needn't be repeated. After handover, check that the stands actually fit the posters rather than close the case on quantity alone.",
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
  "prompt": "三人完成复杂服务角色挑战：顾客强调规格时间，员工定位并交接，负责人核选项给更新，最后顾客检验适配而非只签四件。",
  "successCriteria": [
    "全程需求不丢",
    "未核不代承诺",
    "责任记录与核验完整"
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
  "prompt": "新情境：成人艺术展订六张大展示板却备小板，本地四大板好、邻点两待核；负责人十分钟更新，顾客有布展时限且要确地点路程再选，交接后核作品装得下。写服务方案。",
  "successCriteria": [
    "六大需求四好两待核",
    "十分钟责任与旅程条件",
    "最终作品适配核验"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The order specifies six large boards, but small ones were prepared. Four large boards are ready here, and two elsewhere need confirmation. The lead will check availability and collection details and update the customer within ten minutes. Only after confirmed details can the customer judge whether the trip fits the setup deadline. Keep the facts in one case note to avoid repeated explanations. After handover, check that the artwork fits; six boards of the wrong size would not resolve the need.",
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
  "markdown": "闭书回答：四个架为什么还可能没解决？邻店可能有货能否先让顾客跑去？核对尺寸须适配，不应先派白跑。明天用六大板做全链服务，检查需求规格时间在交接后是否仍被保留。服务关闭应听顾客实际核验，明确责任与记录能减少反复解释，但本身不能替代正确物品到手可用。"
}
```
