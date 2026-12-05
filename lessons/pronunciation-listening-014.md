# 区分相似短语边界 · Resolve an Ambiguous Phrase Boundary

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-014",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "区分相似短语边界",
  "titleEnglish": "Resolve an Ambiguous Phrase Boundary",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "识别an aim与a name等语流边界近似",
    "承认声音可能不足并用语境澄清"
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
  "markdown": "这些短语在部分连贯读法可很接近，不能保证仅凭音频总可分。先听整体，结合目标或标签语境，再用澄清完成任务。"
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
      "name": "Teacher — Eli"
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
      "english": "Our project needs an aim. Now compare our project needs a name. The phrase edges can sound very close in connected speech, even though the written word boundaries differ.",
      "chinese": "项目需目标与需名字，词界不同语流可近。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "If I hear only the short phrase, I may not know whether you want a purpose or a label. The sound doesn't always give enough information by itself.",
      "chinese": "只听短语未必知要目的还是标签。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Exactly. If we discuss what the project should achieve, an aim fits that context. If we discuss the title to put on a file, a name fits instead.",
      "chinese": "谈达成什么目标；谈文件标题名字。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "I could ask: do you mean the goal of the project or what we should call it? That checks the meaning rather than pretending I heard a clear boundary.",
      "chinese": "可问目标还是叫法，核义非假装清界。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Good. Say both meanings in full: we need an aim for the work; we need a name for the file. Use the surrounding words to make the distinction easier.",
      "chinese": "两完整意义语境辅助。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll listen to the whole sentence and ask about purpose or label if needed, instead of force a decision from an ambiguous sound alone.",
      "chinese": "听整句必需问目的或标签非强判。"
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
  "asset": "assets/diagrams/pronunciation-listening-014.png",
  "alt": "词界对照：an aim是目标问达成什么，a name是名称问叫什么；某连贯读法声音可近，需语境或澄清非假装纯音总可分。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "书面空格不一定对应明显停顿，an aim和a name在部分语流可相近甚至不能仅靠声音可靠区分。goal/purpose与label/title改述能把意思问清。Don't force a boundary表示不把模糊音硬解释成确定词，不是放弃听力；先整句与主题再问，恰是成熟的理解策略。不能把此例推广成所有说话者音频都完全相同。",
  "examples": [
    {
      "english": "Do you mean the goal or what we should call it?",
      "chinese": "指目标还是叫法？"
    },
    {
      "english": "We need an aim for the work.",
      "chinese": "工作需目标。"
    },
    {
      "english": "We need a name for the file.",
      "chinese": "文件需名称。"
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
  "prompt": "若对方在谈文件上写什么标题，哪意义更适配？",
  "choices": [
    {
      "id": "option-1",
      "text": "A name, a label for the file"
    },
    {
      "id": "option-2",
      "text": "An aim, no matter the context"
    },
    {
      "id": "option-3",
      "text": "Neither, because all words must have pauses"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "文件标题语境指标签名称，a name符合；若谈工作要达成什么则是an aim。不是所有词界都靠停顿，必须结合实际讨论目的而非固定只听一音。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "短音仍模糊时最合适怎么问？",
  "choices": [
    {
      "id": "option-1",
      "text": "Claim a clear boundary was heard even if it wasn't"
    },
    {
      "id": "option-2",
      "text": "Ask whether the speaker means the goal or the label"
    },
    {
      "id": "option-3",
      "text": "Assume all accents pronounce the phrases identically"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "用goal或label改述可直接核意，避免装听清或靠未有音证据硬判。案例只说部分语流相近，不证明所有口音同音，策略应允许真实不确定。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写听辨说明，比较项目an aim与a name两义，谈达成或文件标题用语境，仍不清就问goal or label；不声称所有声音都可仅耳分或所有口音都同音。",
  "successCriteria": [
    "两义清楚",
    "语境线索对应",
    "允许澄清不伪造边界"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "An aim concerns what the project should achieve, while a name is what we call it. The connected phrases may sound close, so I'll listen to the surrounding discussion. If it is still unclear, I'll ask whether the speaker means the goal or the label. That resolves meaning without pretending a boundary was obvious or claiming every speaker pronounces both phrases identically.",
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
  "prompt": "自己分别读含目标与文件标题的完整句，伙伴不看字释义；若短语声音接近，就练改述澄清而非硬拉开不自然停顿。",
  "successCriteria": [
    "意义可辨认",
    "语境帮助",
    "不以必然纯音区分考人"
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
  "prompt": "新情境：团队在为新活动谈目的或活动名称，你听到近似an aim/a name。写澄清：是希望活动达到什么，还是宣传上怎么称呼，并准备两种完整回应。",
  "successCriteria": [
    "新活动目标名称",
    "改述问题具体",
    "回应按确认意义"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the new event, do you mean an aim, what it should achieve, or a name, what we should call it on the notice? Those connected phrases sounded close to me. Once you confirm, I can discuss the purpose or suggest a title. I'd rather check the meaning than confidently answer the wrong question because I guessed the word boundary.",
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
  "markdown": "关表回答：词界是否每次都有可听停顿？模糊时问goal or label为何有效？核对没有，改述直接核两可能意思。明天用新活动目的名称先听句与主题，再问一次针对性澄清。听力成熟不等于永不承认歧义，尤其声音本身信息不足时，不该把不可能纯音区分当学习者失败。"
}
```
