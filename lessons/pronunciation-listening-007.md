# 识别句子重读 · Notice Which Detail a Sentence Highlights

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-007",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "识别句子重读",
  "titleEnglish": "Notice Which Detail a Sentence Highlights",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "结合上下文识别句子中的对比焦点",
    "自己录制不同焦点并核查听者理解"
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
  "markdown": "本课合成对话可供整体听读，但大写标记并不会控制TTS重音。相同句的两种指定焦点由你自己录制对照；不要把未受控合成声当精确重音实验。"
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
      "name": "Teacher — Lea"
    },
    {
      "id": "l",
      "name": "Learner — Arun"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "t",
      "english": "Imagine someone thinks Leo sent the folder. You need to correct the person: Mia sent the blue folder, not Leo. Which detail matters most in that correction?",
      "chinese": "别人以为Leo发，纠为Mia，哪信息重要？"
    },
    {
      "id": "turn-02",
      "roleId": "l",
      "english": "The person, Mia. I can make her name stand out when I say the sentence, because that is the contrast the listener needs.",
      "chinese": "人Mia，可突出姓名给所需对比。"
    },
    {
      "id": "turn-03",
      "roleId": "t",
      "english": "Now imagine the person is already clear, but someone thinks the folder was red. You say Mia sent the blue folder, not the red one.",
      "chinese": "现在人已清，误以红，纠蓝非红。"
    },
    {
      "id": "turn-04",
      "roleId": "l",
      "english": "Then the colour is the focus. The written core sentence can be the same, but my spoken emphasis and the context can guide attention differently.",
      "chinese": "颜色焦点，核心句同但强调语境指不同。"
    },
    {
      "id": "turn-05",
      "roleId": "t",
      "english": "Exactly. Use the recording task to make two versions: one correcting who sent it, one correcting the colour. Ask a listener which question each answers.",
      "chinese": "录两版纠人纠色，让听者判答哪问。"
    },
    {
      "id": "turn-06",
      "roleId": "l",
      "english": "I'll record Mia sent the blue folder twice with those different purposes, then check the listener's understanding instead of assuming capital letters create the audio contrast.",
      "chinese": "录同句两目的核理解，不假设大写自动制声。"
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
  "explanation": "sentence focus要看纠哪信息，not Leo与not red分别设人和颜色对比。make a word stand out可用突出度，不是每个词都同样喊。核心句同不代表每次交流意义焦点一样；上下文和语音一起帮助判断。教材标记是视觉提示，指定焦点录制由学习者完成，不将普通TTS擅称已精确控制语调重音。",
  "examples": [
    {
      "english": "Mia sent the blue folder, not Leo.",
      "chinese": "Mia发，非Leo。"
    },
    {
      "english": "Mia sent the blue folder, not the red one.",
      "chinese": "蓝夹，非红。"
    },
    {
      "english": "Which question does this version answer?",
      "chinese": "这版答哪问题？"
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
  "prompt": "纠正not Leo时主要对比什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The person who sent it"
    },
    {
      "id": "option-2",
      "text": "Only the colour regardless of context"
    },
    {
      "id": "option-3",
      "text": "The number of shelves"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "前提是误认发件人Leo，纠Mia因此人物是焦点。颜色在另一情境才是主要对比，不能把所有相同书面句都读成同一问题的回答。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "怎样获得本课指定两种重音版本？",
  "choices": [
    {
      "id": "option-1",
      "text": "Assume uppercase always controls every speech engine"
    },
    {
      "id": "option-2",
      "text": "Record them with the two purposes and test a listener's interpretation"
    },
    {
      "id": "option-3",
      "text": "Claim ordinary identical playback proves a controlled contrast"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "课程明确指定焦点由学习者按意图录两版并让听者判问，普通TTS没有相应重音控制承诺。大写和同样播放都不能自动证明音频实现了教材指定对照。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写两版录音的准备说明，同一核心句Mia sent the blue folder，第一纠人第二纠色，给各对应问题，请伙伴只听判断。不要声称标字已产生精确受控合成音频。",
  "successCriteria": [
    "两焦点目的明确",
    "同句对两问",
    "听者检验而非标记代声"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll record Mia sent the blue folder twice. The first version answers who sent it, correcting Leo to Mia. The second answers which colour, correcting red to blue. Please listen without seeing my markings and tell me which question each seems to answer. If the contrast is unclear, I'll adjust and record again rather than assume written capitals have produced the intended sound.",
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
  "prompt": "自己录两种焦点，每次说前想清要纠正的问题；回听后请伙伴辨目的。无需把词喊得越响越好，重点可懂的对比。",
  "successCriteria": [
    "焦点有语境目的",
    "两版本实际录制",
    "听者反馈后调整"
  ],
  "referenceTurnIds": []
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：同一句Nora booked the morning session，第一纠Sam非Nora的人误会、第二纠evening非morning的时段误会。写两版计划及听者判断请求，不复用文件夹句。",
  "successCriteria": [
    "Nora与Sam人对比",
    "morning与evening时间对比",
    "自己录声实际核验"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For Nora booked the morning session, I'll make one recording to correct the person from Sam to Nora and another to correct evening to morning. The core wording stays the same, but the purpose changes. Please say which question you hear each version answering. We'll use that feedback to improve the spoken contrast, not treat a visual stress label as proof of controlled audio.",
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
  "markdown": "闭书回答：同一书面句是否永远同焦点？大写是否保证TTS受控重音？核对不一定，不保证。明天用Nora预约句按纠人纠时录两版，让伙伴先听再看目的。强调要服务听者理解而非音量竞赛，若对方没听出区别就调整实际声音和语境，不只把文字标记涂得更大。"
}
```
