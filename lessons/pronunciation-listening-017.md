# 识别语速变化中的信息 · Keep Structure When the Speaking Pace Changes

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-017",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "识别语速变化中的信息",
  "titleEnglish": "Keep Structure When the Speaking Pace Changes",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "paged",
  "objectives": [
    "自然速度先抓结构再补具体细节",
    "慢听后回到正常速度核意义与连接"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "pronunciation",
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
  "markdown": "用页面当前可用语速选项比较听读。慢读时停顿或连接方式可能变，不当同一原声所有特征简单放大；重点在回到自然速度仍能理解。"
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
      "id": "t",
      "name": "Teacher — Iman"
    },
    {
      "id": "l",
      "name": "Learner — Rosa"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Here is the full work message: compare the two offers before lunch, mark any difference in delivery scope, and send the comparison to Jo rather than directly to the customer. If a price is missing, identify it instead of filling in a guess.",
      "chinese": "午前比两报价标范围差，发Jo非客，缺价标非猜。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "At a quicker pace, I can first catch the structure: compare, mark differences and send internally. Then I need to recover the recipient and the condition about missing prices.",
      "chinese": "快时先结构比标内发，再补对象缺价条件。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Good. Use a slower replay if helpful, but don't stop there. A slower reading may make boundaries clearer or change reductions. Return to the natural version to check that the whole meaning still fits.",
      "chinese": "慢听助但要回自然版，慢读边界减弱可能改变。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "So success isn't only understanding a very slow list of words. I should be able to explain the task and its limits when the message flows normally.",
      "chinese": "不只懂极慢词表，要自然流下能说任务边界。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Exactly. If a crucial detail remains unclear after replay, ask specifically whether the comparison goes to Jo and what to do with a missing price.",
      "chinese": "关键仍不清定向问发Jo和缺价做啥。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll summarise the actions, deadline, recipient and exception after the normal-speed replay, using clarification for anything still uncertain.",
      "chinese": "正常重听后报动作截止接收例外，未清问。"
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
  "explanation": "pace是说话速度，structure先行动关系，details补时间对象例外。rather than/to Jo不是装饰词，missing-price condition不能因语速快忽略。slower replay可支持理解，但回自然版才能检验连接语流中是否仍懂；慢读差异不必是假音错误。定向澄清比反复要求所有内容越来越慢更能解决关键缺口。",
  "examples": [
    {
      "english": "Compare the offers before lunch and send the note to Jo.",
      "chinese": "午前比价发Jo。"
    },
    {
      "english": "Mark a missing price instead of guessing.",
      "chinese": "缺价标而非猜。"
    },
    {
      "english": "Return to natural pace and check the whole meaning.",
      "chinese": "回自然速核整义。"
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
  "prompt": "自然速度第一遍可先抓什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only a random number without relations"
    },
    {
      "id": "option-2",
      "text": "The compare-mark-send structure, then fill key details"
    },
    {
      "id": "option-3",
      "text": "A promise that no condition matters"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "先结构能给细节位置，之后仍补截止对象例外。不是只抓散数或忽略条件，关键任务最终应准确可执行，不能用懂大概替代重要细节。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "慢速听懂后为何还回自然版？",
  "choices": [
    {
      "id": "option-1",
      "text": "To check understanding across normal connected flow"
    },
    {
      "id": "option-2",
      "text": "Because slow listening is always useless"
    },
    {
      "id": "option-3",
      "text": "To prove every audio version has identical reductions"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "慢读支持识别但边界连接可能变化，回正常流检验实际理解。课程没有否定慢听，也不说两种读法所有弱读完全一致，应按实际声音观察。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写语速练习流程，先正常抓compare-mark-send，慢听补午前Jo缺价例外，再回正常复述并定向问未清；不把极慢词表理解称全部正常语流已懂。",
  "successCriteria": [
    "结构细节分阶段",
    "回自然版核",
    "澄清具体未清"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll listen at natural pace for the compare-mark-send structure, then use a slower replay to check before lunch, Jo as recipient and the missing-price exception. After returning to normal pace, I'll summarise the full instruction and ask specifically about anything still unclear. Slow listening is a support, not proof that I understand normal connected speech, and I won't assume both readings contain exactly the same reductions.",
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
  "prompt": "正常听后复述四项，再选一项未清慢听补，最后回正常版口头交接。自身录音以清楚自然为先，不竞赛最快语速。",
  "successCriteria": [
    "最终意义完整",
    "速度服务理解",
    "问题定位准确"
  ],
  "referenceTurnIds": [
    "turn-01"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：午后三点前核两稿标日期差、发Mia非学员，缺地点标明不猜。写正常—慢听—正常流程和最终任务摘要，不沿用报价Jo午前。",
  "successCriteria": [
    "新动作时间接收条件",
    "两速度回核",
    "不猜缺地点"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the new instruction, I'll first hear the structure at natural pace: compare two drafts, mark date differences and send internally. Slower replay can help confirm three this afternoon, Mia rather than learners, and the rule to mark a missing location instead of guessing. I'll then return to normal pace and give the full summary, asking a focused question about any remaining uncertainty rather than rely only on isolated slow words.",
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
  "markdown": "闭书回答：快时先抓结构是否允许最终漏例外？慢听懂是否说明正常流也已懂？核对不允许，不自动。明天用两稿Mia新指令按正常慢正常练，末段应能交接动作时人条件。速度选项是学习支持，不是越快越好或越慢越算完成，核心在真实理解和需要时能澄清关键细节。"
}
```
