# 听辨字母名与常用词 · Hear a Letter Name and Check the Context

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-001",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "听辨字母名与常用词",
  "titleEnglish": "Hear a Letter Name and Check the Context",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "在房间标识中听辨B和D等字母名",
    "同音字母词不能仅靠声音时主动澄清"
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
  "markdown": "先播放英语对话，暂不看台词，记房间字母后再核。字母名B与单词bee同音时需语境；本课不假称能仅凭同一声音区分。"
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
      "name": "Teacher — Ava"
    },
    {
      "id": "l",
      "name": "Learner — Sam"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "The meeting is in Room B. Please write the room letter on your note.",
      "chinese": "会议B室，请记字母。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "Did you say B or D? I want to check the first sound.",
      "chinese": "B还是D，核开头声。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "B, the letter B, as in book. It is not Room D.",
      "chinese": "字母B，book开头字母，非D。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "Thank you. If I hear bee in another conversation, the sound alone may not tell me whether it is a letter or an insect.",
      "chinese": "另对话听bee单声未必知字母或昆虫。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Exactly. Use the context and ask. For this meeting, say the room letter back to me.",
      "chinese": "对，靠语境问；本次复述字母。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "The meeting is in Room B, the letter B. I've checked it, not guessed D.",
      "chinese": "B室字母B，核过非猜D。"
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
  "explanation": "字母B常读/biː/，D常读/diː/，这里开头辅音不同；B与bee则可同音。Did you say…or…?给针对性核听，the letter…避免只重复可能含糊音。as in book在本例说明拼写首字母，不意味着字母名和book开头音完全一样。目标是理解和准确复述，不是把同音信息凭空从声音推出来。",
  "examples": [
    {
      "english": "Did you say B or D?",
      "chinese": "你说B还是D？"
    },
    {
      "english": "B, the letter B, as in book.",
      "chinese": "B字母，book的首字母。"
    },
    {
      "english": "The sound alone may not distinguish B from bee.",
      "chinese": "仅声音未必分B与bee。"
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
  "prompt": "会议实际在哪个房间？",
  "choices": [
    {
      "id": "option-1",
      "text": "Room D"
    },
    {
      "id": "option-2",
      "text": "Room B"
    },
    {
      "id": "option-3",
      "text": "Any room with an insect"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "教师明确Room B并排D，学习者最终读回B。听辨遇相似音可问具体二选一并复述，不应因出现bee解释就误把会议位置转成昆虫主题。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "同音的B与bee仅听一个音能总是区分吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, identical sounds always carry different visible letters"
    },
    {
      "id": "option-2",
      "text": "No, use context or ask whether it means the letter"
    },
    {
      "id": "option-3",
      "text": "Yes, the louder version is always a bee"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "同音本身不给词类拼写证据，需要语境或澄清。音量也不提供字母与昆虫固定规则，本课避免把不可能的纯音区分当学习者没听力。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写听后确认消息，会议B室非D，说明已问字母并核对；若别处听同音bee会用语境或问。使用完整英语句，不只写一个字母，不把猜测当确认。",
  "successCriteria": [
    "B非D信息准确",
    "针对性澄清",
    "同音靠语境"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The meeting is in Room B, not D. I asked which letter it was and checked the answer. If I hear the same sound as bee elsewhere, I'll use the context or ask whether the speaker means the letter.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "播放后自己读回房间，再录一句B或D澄清。和示范及自己的录音比较开头声；不要把文字识别结果当声学发音评分。",
  "successCriteria": [
    "字母名清楚",
    "澄清具体",
    "意义复述准确"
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
  "prompt": "新情境：对方说Gate D，你担心听成B。写或录一段确认，问D还是B、请用字母及拼写线索、最终读回D。这里已知答案D，不沿用原会议B。",
  "successCriteria": [
    "新位置Gate D",
    "澄清不是盲猜",
    "最终确认一致"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Did you say Gate D or B? Could you confirm the letter and give a spelling clue? Thank you: Gate D, the letter D. I'll use that entrance, rather than keep my first guess without checking.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "离开台词回答：B与D差别在本例哪个位置？B与bee同音时该怎么办？核对开头辅音，靠语境或问。明天随机播放房间字母先记再核并读回。听辨不是越少提问越好，确认关键标识能避免走错；同音无法纯靠声音区分不应算成听力能力不足。怎样用英语只核房间字母？"
}
```
