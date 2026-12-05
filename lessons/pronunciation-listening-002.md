# 区分常见短元音 · Contrast Short Vowels in Sit, Set and Sat

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-002",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "区分常见短元音",
  "titleEnglish": "Contrast Short Vowels in Sit, Set and Sat",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "在完整语境里听辨三个短元音词",
    "用录音对照核查词义与发音区别"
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
  "markdown": "先听后看。这里用常见英式宽式音标/ɪ/、/e/、/æ/表示短元音对照；地区音质与转写可不同，目标为分词而非复制某一口音。"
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
      "name": "Teacher — Jo"
    },
    {
      "id": "l",
      "name": "Learner — Mina"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Listen to three words in short sentences: sit, set and sat. Keep the beginning and ending sounds, and notice the vowel in the middle.",
      "chinese": "听三词短句，中元音不同。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "Please sit here. That means use this chair now.",
      "chinese": "现在请坐这。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Now say: set the bag here. In this sentence, set means put the bag in this place.",
      "chinese": "再说把包放这，set此处放。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "And I sat here yesterday describes the past. The word is sat, not sit.",
      "chinese": "我昨天坐这，过去sat非sit。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Good. Listen again: sit here, set the bag here, I sat here yesterday.",
      "chinese": "再听三句。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll repeat sit, set and sat in their sentences, then check whether the meaning stays clear.",
      "chinese": "在句中重说并核意思清。"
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
  "explanation": "sit常作/sɪt/、set作/set/、sat作/sæt/的英式宽式对照，首尾相同中元音变。差别不是单纯把同一声音拖更久，三个都是本课短元音例。语境分别坐、放、坐的过去能帮助核，但也要实际听中间声音。音标是视觉支持，合成示范和个人口音会有差异，回听重点词是否易认。",
  "examples": [
    {
      "english": "Please sit here.",
      "chinese": "请坐这。"
    },
    {
      "english": "Set the bag here.",
      "chinese": "把包放这。"
    },
    {
      "english": "I sat here yesterday.",
      "chinese": "我昨天坐这。"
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
  "prompt": "哪句表达把包放在这里？",
  "choices": [
    {
      "id": "option-1",
      "text": "Please sit here"
    },
    {
      "id": "option-2",
      "text": "Set the bag here"
    },
    {
      "id": "option-3",
      "text": "I sat here yesterday"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "本对话set用于放置包，sit是现在坐，sat是过去坐。三词首尾相同中元音不同，先听声音再用句义复核，不能把近音词任意互换。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "本课如何对照短元音更合适？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only make one unchanged sound longer for every word"
    },
    {
      "id": "option-2",
      "text": "Ignore actual audio and guess from the spelling alone"
    },
    {
      "id": "option-3",
      "text": "Listen to the middle vowel, use context and compare your recording"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "对照需要实际中元音与语境并回听自己的录音，不仅按字母猜。把同声拖长不能表达三个不同短元音的词，视觉音标与实际听读应互相支持。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写三句相关确认说明，每句含sit、set、sat之一及正确语境，可在房间坐下放包回想昨日座位。不要只列词，要让读者知道你区分的意思。",
  "successCriteria": [
    "三词语义正确",
    "完整句有语境",
    "可朗读比较"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please sit in this chair now. You can set the bag beside the table. I sat near the window yesterday, but this place is free today. I'll read the three verbs clearly and check the different middle sounds.",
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
  "prompt": "先重听末两轮，再自己录sit here、set the bag here、I sat here yesterday。回听或请伙伴不看文本记词，比较中元音而非只加大音量。",
  "successCriteria": [
    "词与句义匹配",
    "中元音有区分",
    "使用实际回听"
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
  "prompt": "新情境：给同伴安排花园座位，今天让其sit near the gate、把杯set on the table、你昨天sat under a tree。写自然小段并录音对照，不复用屋内窗旁。",
  "successCriteria": [
    "花园新场景",
    "sit set sat用对",
    "可听懂完整意义"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Please sit near the garden gate. You can set your cup on the small table. I sat under the tree yesterday, but this seat is closer to our group today. I'll check that the three verbs sound different when I read this aloud.",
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
  "markdown": "合上文本回答：哪个词是过去坐？三个短元音差别是否只靠同声拉长？核对sat，不是。明天把三词放进新场景，先听记词再对文本，最后录自己版本。音标可提示但不是实际声音，目标是词能被辨认；若地区音质有差别先核词义和示范，不把某一种口音当唯一合格声音。"
}
```
