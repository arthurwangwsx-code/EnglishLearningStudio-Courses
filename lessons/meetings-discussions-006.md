# 请求重复或澄清 · Asking for Repetition and Meaning

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-006",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "请求重复或澄清",
  "titleEnglish": "Asking for Repetition and Meaning",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "区分没听清与没理解含义",
    "复述数字、范围及截止确认"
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
  "markdown": "虚构维修排期会议，练习听不清时及时求证，不涉及真实维修或安全操作。"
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
      "name": "Lead"
    },
    {
      "id": "b",
      "name": "Mika"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "We need fourteen items checked before Thursday. We'll divide them into two visits so the team can prepare the parts.",
      "chinese": "周四前需查十四件，分两次以准备配件。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Sorry, could you repeat the number? I heard something like forty, but I'm not sure.",
      "chinese": "抱歉能重复数字吗？像听到四十但不确定。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Fourteen, one-four, not forty. That's the number of items, not the number of visits.",
      "chinese": "十四，一四，不是四十，物品数非到访次数。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Thank you. And when you say 'checked', do you mean inspected only, or repaired as well?",
      "chinese": "谢谢，checked指仅检查还是也修好？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Inspected only. We need the findings before deciding which repairs to arrange.",
      "chinese": "仅检查，先有发现再定维修。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Understood: fourteen items, two visits, inspections before Thursday. The repair plan comes afterwards. I'll note those differences rather than pretend I caught everything the first time.",
      "chinese": "明白，十四件两次，周四前检查，维修计划随后；记录区别不假装一遍全听懂。"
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
  "explanation": "Could you repeat the number?用于听音缺口，When you say…do you mean…?用于词义缺口。fourteen与forty近音但数量不同，one-four逐位辅助确认。items、visits是不同计数单位，checked在本题仅inspected，不等于repaired。复述把数字、单位、动作和截止连起来，重复一次声音不一定已经解释含义。",
  "examples": [
    {
      "english": "Could you repeat the number, please?",
      "chinese": "请再说数字。"
    },
    {
      "english": "Do you mean inspected or repaired?",
      "chinese": "指检查还是修复？"
    },
    {
      "english": "Fourteen items over two visits, with inspections before Thursday.",
      "chinese": "两次查十四件，周四前检查。"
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
  "prompt": "最终确认的是多少件、几次？",
  "choices": [
    {
      "id": "option-1",
      "text": "Forty items in fourteen visits"
    },
    {
      "id": "option-2",
      "text": "Fourteen items in two visits"
    },
    {
      "id": "option-3",
      "text": "Two items in forty visits"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "负责人逐位确认one-four十四，另说两次到访。数量与单位需配对，不能将近音forty或visit数混入物品数，也不能只记一串孤立数字。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周四前必须完成的是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Inspection findings, not every repair"
    },
    {
      "id": "option-2",
      "text": "All repairs without any findings"
    },
    {
      "id": "option-3",
      "text": "A guarantee that nothing needs repair"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "checked被澄清为仅检查，先有发现再安排修。周四截止属于检查任务，不证明全部已修或没有问题；同一词在具体会议中需确认范围。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Mika写会议澄清摘要，含十四非四十、两次、周四前检查而非修完、随后再定维修。可写一条原先想问的重复句，保留动作范围。",
  "successCriteria": [
    "数字单位准确",
    "检查修复分开",
    "截止与后续"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I asked for the number again because fourteen and forty sounded similar. The confirmed plan is fourteen items over two visits, with inspections before Thursday. Checked means inspected here, not repaired. We need the findings first and will decide on repairs afterwards, so I won't record every repair as due by Thursday.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "同伴故意读一个不清数字，你先问重复，再问动作含义，最后完整复述。",
  "successCriteria": [
    "两种缺口分别提问",
    "数字带单位",
    "不假装已听懂"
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
  "prompt": "新情境：会议说十五份申请分三批周五前review，仅核信息不代表批准。你先听成五十。写澄清问题及已给答案后的摘要，不沿用维修词汇。",
  "successCriteria": [
    "15非50三批",
    "review非approve",
    "周五核信息"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Could you repeat the number: fifteen or fifty? And does review mean checking the information or approving the applications? With those details clarified, I'll record fifteen applications in three batches, with information checks before Friday. Approval is a separate later step, so the review deadline does not confirm every application is accepted.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：没听清数字与不懂checked是同一问题吗？查完是否就是修好？核对需不同问法、不是。先练repeat再练do you mean，最后把数量单位截止说完整。明天换申请核对场景，不将听着类似的数字或范围模糊的动词写成已确认事实；主动澄清比表面顺畅更利于协作。"
}
```
