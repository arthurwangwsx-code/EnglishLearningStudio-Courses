# 识别连读与省音 · Hear Words Across Connected Speech

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-011",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "识别连读与省音",
  "titleEnglish": "Hear Words Across Connected Speech",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "在连贯短语中重建词界而不逐字等停顿",
    "识别可能的连读省音并保留实际听到的差异"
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
  "markdown": "自然说话不在每词间暂停，某些音可不突出或省略，但并非所有人都必须同样省音。听当前示范；若音清楚存在，不编造已经消失。"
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
      "name": "Teacher — Noor"
    },
    {
      "id": "l",
      "name": "Learner — Davi"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Listen first to separate words: pick, it, up. Now hear them as a message: pick it up at nine. The consonant at the end of pick can connect smoothly into the vowel at the start of it.",
      "chinese": "先分词后整句，pick末辅音可连it首元音。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "I shouldn't expect a pause before every written word. The meaning is still pick it up, even when the word edges sound less separate.",
      "chinese": "不期待每词停，边界不分明词仍在。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Right. In a phrase such as next day, some speakers make the final consonant cluster less distinct, and a sound may be omitted. That is a possibility to notice, not a rule to force on every voice.",
      "chinese": "next day末辅音群有时不明显或省音，是可能非强迫所有声。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "If the example clearly keeps the sound, I should describe that, rather than report an omission just because a textbook mentions it.",
      "chinese": "示范若保声应如实说，不因教材提省音就虚报。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Exactly. Listen to the whole messages again: pick it up at nine; we'll check it the next day. Compare careful reading with a natural phrase, then return to meaning.",
      "chinese": "重听两整句，比清晰与自然再回意义。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll reconstruct the words, check the transcript afterwards and record the messages naturally without adding a pause after every word or deleting sounds mechanically.",
      "chinese": "先重建后核稿，自然录不逐词停或机械删。"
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
  "explanation": "connected speech会使词间边界不像书面空格明显，如词尾辅音接后元音；elision是某音省略，但受语境语速口音影响。pick it up仍三词，不因听连就少一个；next day也不要求所有示范删同一音。慢读可能改变说法，比较后回自然整句。先听重建、后看稿校正，避免以理论代替耳朵实际听到的东西。",
  "examples": [
    {
      "english": "Pick it up at nine.",
      "chinese": "九点取走。"
    },
    {
      "english": "We'll check it the next day.",
      "chinese": "次日核。"
    },
    {
      "english": "Words can connect without losing their meaning.",
      "chinese": "词可连而意义不丢。"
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
  "prompt": "pick it up听起来连贯时，应如何理解？",
  "choices": [
    {
      "id": "option-1",
      "text": "It automatically becomes one written word"
    },
    {
      "id": "option-2",
      "text": "The words remain, even if boundaries are less obvious"
    },
    {
      "id": "option-3",
      "text": "Every speaker must pause after pick"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "语流连续不等书面词数消失，pick it up仍原短语。逐词停顿不是自然听力唯一模型，不能因边界不明显就合成一个新词或强制所有人断开。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "若next day示范清楚保留某音，该报告什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "What was actually heard, without inventing an omission"
    },
    {
      "id": "option-2",
      "text": "An omission regardless of the audio"
    },
    {
      "id": "option-3",
      "text": "That every accent is wrong unless it deletes the sound"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "教材把省音作为可能特征，实际示范若保留就如实记录。声音变化不是所有口音必须执行的删除规则，不能为了符合知识点编造没有发生的音频差异。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写连读练习计划，用pick it up at nine和next day句先整体听重建后核稿，再自然录；说明词界不必有停顿、省音仅可能、听声有无要真实记录。",
  "successCriteria": [
    "词界与意义保留",
    "可能省音非强制",
    "先听后核和录回"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll first listen to pick it up at nine and we'll check it the next day without looking at the text. Then I'll reconstruct the words and compare the transcript. Connected edges don't remove the words, and any omission should be described only if it is actually heard. I'll record the messages naturally, avoiding both a pause after every word and mechanical deletion to imitate a rule.",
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
  "prompt": "先自然录两句，再做一次较分明读法并回听比较。注意实际连接和可懂度，不强迫删音；若两次差异很小就如实记录。",
  "successCriteria": [
    "两种读法真实产生",
    "词义不丢",
    "不假报省音"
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
  "prompt": "新情境：练take it out at four和we met the next morning。写先听重建词界再核稿、录自然版的说明，不能预先保证每次有特定省音或将词合成新词。",
  "successCriteria": [
    "新两句意义明确",
    "词界先听后核",
    "省音按实际判断"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll listen to take it out at four and we met the next morning, then write the words I hear before checking the text. The phrase may flow across written boundaries without becoming one new word. I'll record a natural version and note any real linking or reduction. I won't assume that every voice omits a particular sound just because connected speech can include elision.",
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
  "markdown": "闭书回答：连读是否使pick it up变一个单词？教材说可能省音是否保证示范每次删？核对不是，不保证。明天换take it out先听写后看稿，再录自然句。听力观察应描述实际语流，理论帮助留意但不代替证据；练习重点是理解与可懂表达，不是机械制造最多删音。"
}
```
