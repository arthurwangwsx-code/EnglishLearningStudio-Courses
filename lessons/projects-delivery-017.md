# 提出有条件交付方案 · Propose a Conditional Delivery Without Hiding Its Scope

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-017",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "提出有条件交付方案",
  "titleEnglish": "Propose a Conditional Delivery Without Hiding Its Scope",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "提出分阶段交付并说明接受条件",
    "避免将先行版本误称全部完成"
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
  "markdown": "虚构成人学习节介绍册交付协商，接收方对先行版是否有用需明确判断。"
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
      "name": "Project lead — Salma"
    },
    {
      "id": "r",
      "name": "Receiver — Theo"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "p",
      "english": "The twelve-page bilingual booklet is planned for Friday, but four translated pages still need checking. The complete English text is checked. Could an English preview help your team prepare before the bilingual file is ready?",
      "chinese": "十二页双语册原周五，四译页待核，英文全核；双语好前英文预览能帮准备吗？"
    },
    {
      "id": "turn-02",
      "roleId": "r",
      "english": "Possibly for staff preparation, but not for distribution to guests who expect both languages. We need that difference to be clear in the filename and message.",
      "chinese": "可供员工准备，不能给预期双语的访客。文件名消息都分清。"
    },
    {
      "id": "turn-03",
      "roleId": "p",
      "english": "Then I propose a staff-only English preview on Friday, provided you confirm it meets that preparation need. It won't be described as the completed bilingual booklet or replace the remaining checks.",
      "chinese": "若你确认合准备需，提周五员工英文预览，不称双语完成或取代余核。"
    },
    {
      "id": "turn-04",
      "roleId": "r",
      "english": "That can work if the event times and venue details in the preview are checked. Who will update us about the four translated pages, and when?",
      "chinese": "若预览时间地点已核可，谁何时更新四译页？"
    },
    {
      "id": "turn-05",
      "roleId": "p",
      "english": "I'll own the update and contact the language reviewer today. I'll report the remaining scope and expected completion time by Thursday afternoon, including any date still uncertain.",
      "chinese": "我负责，今天联语言核者，周四下午前报剩范围预计完时含未定日期。"
    },
    {
      "id": "turn-06",
      "roleId": "r",
      "english": "Please record the limited purpose and audience of the preview in the handover. Accepting that preview doesn't mean we have accepted the full bilingual deliverable.",
      "chinese": "交接记预览有限用途对象，接受预览非完整双语验收。"
    },
    {
      "id": "turn-07",
      "roleId": "p",
      "english": "Agreed. We'll keep separate acceptance records for the staff preview and the complete booklet, with the unfinished translation work visible.",
      "chinese": "分员工预览与完整册验收记录，余译核可见。"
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
  "explanation": "Could X help with Y?先问分阶段是否真有用，provided…给接收条件。staff-only preview限定对象用途，doesn't mean acceptance of the full deliverable区分接受范围。own the update by…明确接续，expected time with uncertainty不把未知日期包装确定。先行交付需要接收方理解选择，不应单方更名缩范围来制造全完。",
  "examples": [
    {
      "english": "An English preview could support staff preparation, not guest distribution.",
      "chinese": "英文预览可助员工准备非访客分发。"
    },
    {
      "english": "Acceptance of the preview is separate from acceptance of the bilingual booklet.",
      "chinese": "预览接受与双语册验收分开。"
    },
    {
      "english": "I'll report the remaining scope and expected time by Thursday afternoon.",
      "chinese": "周四下午前报余范围预计时间。"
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
  "prompt": "接收方允许英文预览做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Replace all bilingual guest distribution"
    },
    {
      "id": "option-2",
      "text": "Support staff preparation with checked time and venue facts"
    },
    {
      "id": "option-3",
      "text": "Hide the four unchecked translated pages as complete"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Theo限定员工准备且时间地点须核，不接受对预期双语访客分发。这个用途被认可并不消除四译页检查，更不能将先行版称完整双语交付。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "应如何记录验收？",
  "choices": [
    {
      "id": "option-1",
      "text": "One complete-pass label for everything after any preview arrives"
    },
    {
      "id": "option-2",
      "text": "No record because previews have no purpose"
    },
    {
      "id": "option-3",
      "text": "Separate preview and full-deliverable acceptance with remaining work visible"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "双方约定分别记录预览与完整册，未完翻译保持可见。先行有用成果可被接受，但不支持全范围通过；清楚记录能避免后续误解和丢任务。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写有条件交付提案，含周五员工英文预览需时间地点核且接收方确认用途、不得访客双语分发，四译页未完由你周四下午前更新，预览与完整版验收分开。",
  "successCriteria": [
    "用途对象和条件",
    "剩余工作责任时间",
    "接受范围不混"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I propose a Friday English preview for staff preparation, provided its times and venue details are checked and you confirm it is useful for that purpose. It is not for guests expecting bilingual material and does not replace the full deliverable. Four translated pages still need review. I'll update you on their scope and expected timing by Thursday afternoon. Please record preview acceptance separately from final bilingual acceptance so the remaining work stays visible.",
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
  "prompt": "伙伴说拿到英文就算全交，你说明其有用之处并纠验收范围，再问接收条件是否都满足。",
  "successCriteria": [
    "不贬低先行成果",
    "全范围仍明确",
    "双方理解一致"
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
  "prompt": "新情境：成人培训手册先给导师已核练习页作备课预览，学员版还缺三图说明，不可当完整学员包发。提周二导师预览需导师确认有用、日期事实核完，你周一五点前报三图余项时间，验收分开。",
  "successCriteria": [
    "导师用途不是学员全包",
    "预览条件明确",
    "周一五点更新三图"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "A Tuesday preview of the checked practice pages could help tutors prepare, provided the dates are verified and tutors confirm that limited use is helpful. It should not be distributed as the complete learner pack, which still needs three illustration notes. I'll report the remaining work and expected timing by five on Monday. Keep tutor-preview acceptance separate from final learner-pack acceptance so receiving something useful does not erase the outstanding scope.",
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
  "markdown": "闭书回答：预览有用是否就等于完整双语交付？分阶段接受为何需用途对象？核对不等，防拿有限版用于不适合的访客场景。明天用导师练习页提条件方案，写余三图与更新时间。分阶段交付是双方清楚接受有限成果，而不是单方换名字把未完任务从目标里消掉。"
}
```
