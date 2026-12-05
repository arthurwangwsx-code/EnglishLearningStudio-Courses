# 识别单词重音 · Notice the Main Stress in a Word

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-003",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "识别单词重音",
  "titleEnglish": "Notice the Main Stress in a Word",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "识别teacher hotel banana的主重音位置",
    "用视觉标记支持听读而不当成拼写改变"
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
  "markdown": "播放普通拼写的英语台词，图中大写只标主重音，不是要求把大写逐字母读。听当前声音，重音包含突出度变化，不仅是喊大声。"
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
      "name": "Teacher — Nia"
    },
    {
      "id": "l",
      "name": "Learner — Ben"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Listen to teacher, hotel and banana. Notice which part of each word stands out most.",
      "chinese": "听三词，哪部突出。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "In teacher, the first part stands out. I hear teacher, not two equally strong parts.",
      "chinese": "teacher首部重非两部同强。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "In hotel, notice the second part. In banana, the middle part is the main stressed part.",
      "chinese": "hotel第二部，banana中部主重。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "So the strongest part isn't always at the start of a word.",
      "chinese": "最强不总在首。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "That's right. Listen again in context: the teacher is at the hotel and has a banana.",
      "chinese": "语境再听教师在旅店有香蕉。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll say teacher, hotel and banana, then use them in a sentence while keeping the main stress clear.",
      "chinese": "再说三词放句保主重清。"
    }
  ]
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/pronunciation-listening-003.png",
  "alt": "主重音视觉表：teacher首部TEA，hotel第二部TEL，banana第二中部NA；大写和分隔只练习标记非正式改拼写。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "word stress指词内较突出的音节，teacher首、hotel第二、banana第二为本练习常见读法。大写标记帮助看位置，正式拼写仍teacher等，不把连字符写入正常词。突出可包含音高、时长和清晰度等，并非越大声越准；句子节奏与地区读法会影响表现，先听示范再自己录回看位置。",
  "examples": [
    {
      "english": "The teacher is here.",
      "chinese": "老师在这。"
    },
    {
      "english": "Our hotel is near the station.",
      "chinese": "旅店近车站。"
    },
    {
      "english": "Would you like a banana?",
      "chinese": "想要香蕉吗？"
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
  "prompt": "banana本练习主重音在哪？",
  "choices": [
    {
      "id": "option-1",
      "text": "First syllable only"
    },
    {
      "id": "option-2",
      "text": "Second, the middle part"
    },
    {
      "id": "option-3",
      "text": "Every syllable must be equally shouted"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "对话和图都把banana中部NA标主要突出，不是首音或每音节同样喊。图是视觉练习支持，仍应实际听该词在当前声音中的表现。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "图中TEA-cher该怎样用？",
  "choices": [
    {
      "id": "option-1",
      "text": "As a visual stress cue while normal spelling stays teacher"
    },
    {
      "id": "option-2",
      "text": "As a new required spelling in every work email"
    },
    {
      "id": "option-3",
      "text": "As instructions to read every letter separately"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "大写分隔用于观察重音，正常拼写teacher不变。若逐字母或把练习符号塞进正式写作就偏离词读法，听读和视觉标记应服务辨认原词。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写自然小段同时含teacher、hotel、banana，正式拼写正常，描述老师在旅店吃香蕉或同样合理场景，再说明会读回核主重音位置。不要将标记连字符当正式词。",
  "successCriteria": [
    "三词正常拼写",
    "语境完整",
    "听读主重位置"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The teacher is staying at our hotel. She has a banana before the morning meeting. I'll read these words aloud and listen for the main stress: the first part of teacher, the second of hotel and the middle of banana.",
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
  "prompt": "先听末两轮，再录三词与整句。请伙伴指出最突出部分；不要只加音量或把每音节都同强。",
  "successCriteria": [
    "词主重位置清楚",
    "在句中可认",
    "视觉不替实际回听"
  ],
  "referenceTurnIds": [
    "turn-05"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：给朋友说你在hotel外见teacher，她给你banana，明天再见。写自然小段用正常拼写，并准备录三词核同样重音，不只复制原旅店早餐故事。",
  "successCriteria": [
    "见面新场景",
    "拼写不改",
    "三词在句中清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I met the teacher outside the hotel, and she gave me a banana for the journey. We'll meet again tomorrow. I'll practise those three words in this new sentence and check that their main stressed parts remain easy to hear.",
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
  "markdown": "关图回答：主重音是否永远首音节？大写分隔是否改正常拼写？核对不是，也不改。明天听三词先标突出位置再与图核，最后放新句录回。重音不是喊得越响越好，先让听者辨认词；视觉标记帮助注意，但不能代替实际声音，也不该让你在正式写作写错词。"
}
```
