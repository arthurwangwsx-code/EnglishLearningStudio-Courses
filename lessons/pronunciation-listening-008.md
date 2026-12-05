# 练习常见弱读 · Hear a Weak Form Without Losing the Word

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-008",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "练习常见弱读",
  "titleEnglish": "Hear a Weak Form Without Losing the Word",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "在连续话语中注意can and等非重读形式",
    "区分语音减弱与词义消失"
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
  "markdown": "先听自然速度再回听。功能词可有弱读但非永远固定，当前合成声若较清晰仍可做词界与意义核对，不假称每次都生成指定弱读。"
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
      "name": "Teacher — Rosa"
    },
    {
      "id": "l",
      "name": "Learner — Jin"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Listen to can in Can we meet at the café? It may sound lighter than the final can in Yes, we can. The word still matters even when it is not the main focus.",
      "chinese": "疑问can可能比句末肯定can轻，但词仍有意义。"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "So a lighter word hasn't disappeared. I need to listen across the phrase, not expect every word to sound like a dictionary recording.",
      "chinese": "弱词未消，不等每词都词典独立声。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Exactly. In tea and coffee, and may also be reduced when the two drinks carry the main information. Stress and context can change the form you hear.",
      "chinese": "tea and coffee连词也可弱，重音语境会改。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "If I miss and, I might think there is only one item or misunderstand how the choices connect.",
      "chinese": "漏and可能误项目连接。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Try the whole messages: Can we meet for tea and coffee? Yes, we can. Listen first for the main idea, then replay for the smaller words.",
      "chinese": "先整体意思再重听小词。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll compare can in the question and short answer, and keep the meaning of and even if the sound is light.",
      "chinese": "比问答can，and弱也保义。"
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
  "explanation": "弱读常在非重读功能词出现，can在某些语境可弱为/kən/，重读可为/kæn/；and也常减弱但并非任何位置必须同读。听词界用整句意义和回听，不把轻声当无词，更不能把弱can自动听成否定can't。这里讨论可能形式，当前音源实际表现应以听到的为准，不伪造受控弱读录音。",
  "examples": [
    {
      "english": "Can we meet at the café?",
      "chinese": "能咖啡馆见吗？"
    },
    {
      "english": "Yes, we can.",
      "chinese": "可以。"
    },
    {
      "english": "Tea and coffee are on the table.",
      "chinese": "茶和咖啡在桌上。"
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
  "prompt": "非重读can听起来轻意味着什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "It automatically becomes the negative can't"
    },
    {
      "id": "option-2",
      "text": "It may have a weak form but remains part of the message"
    },
    {
      "id": "option-3",
      "text": "The sentence has no ability or possibility meaning"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "声音减弱不改变can仍在句中，也不自动变否定can't。功能词弱读可能影响识别，应回听语境而非删词或凭轻声新增否定含义。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项符合本课弱读范围？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every and must always have one identical weak form"
    },
    {
      "id": "option-2",
      "text": "Every synthesis is guaranteed to make the same reduction"
    },
    {
      "id": "option-3",
      "text": "Stress, context and voice can affect the form actually heard"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "教材引用的是可能弱读与常见规律，不是所有位置声音唯一。重音、语境、当前音源均会影响，应据实际听声练，不用理论替音频宣称效果已发生。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给伙伴的弱读练习说明，比较问句和短答can，再听tea and coffee中的and，先整体再回听小词；轻不等消失否定，声音实际差异以播放为准。",
  "successCriteria": [
    "两类功能词对照",
    "意义保留",
    "不作永远固定规则"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Let's compare can in Can we meet? and Yes, we can, then listen for and in tea and coffee. First understand the message, then replay the smaller words. They may be lighter when unstressed, but that doesn't remove them or turn can into can't. We'll describe the forms we actually hear rather than assume every context or synthetic voice makes the same reduction.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "重听末两轮，再自己说自然问答和tea and coffee，录后检查小词是否可在语境中理解，不强迫每个词都重读或机械吞掉。",
  "successCriteria": [
    "整句意义清楚",
    "轻重随意图",
    "回听实际形式"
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
  "prompt": "新情境：Can you bring pens and paper? Yes, I can. 写练习说明，比问答can和连接pens/paper的and，提醒弱声不等没纸或否定，不照搬咖啡馆。",
  "successCriteria": [
    "新物品问答",
    "两功能词识别",
    "意义与语境不丢"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We'll listen to Can you bring pens and paper? followed by Yes, I can. Compare can across the question and answer, and notice how and connects the two items. A light sound doesn't remove paper or create a negative. After listening to the main request, replay for the smaller words and record your own version without forcing every word to be equally strong.",
  "minimumWords": 40,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：弱读是否词义消失？can轻声是否自动否定？核对都不是。明天用pens and paper先听大意再补小词，并录自然问答比较。语音规律是帮助注意真实声音，不该变成所有人所有语境必须吞掉同一词的机械要求；若当前音源较清楚，也可练词界而不假报听到了不存在弱读。"
}
```
