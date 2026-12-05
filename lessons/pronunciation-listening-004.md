# 听辨基础数字 · Check Teen and Tens Numbers in Context

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-004",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "听辨基础数字",
  "titleEnglish": "Check Teen and Tens Numbers in Context",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "听辨thirteen thirty等基础数对",
    "用逐位复述解决数量不确定"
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
  "markdown": "先听对话记数量，再看表。数字重音会随语境变化，不能只凭一条teen永远重尾的口诀；本课结合词尾、上下文和逐位澄清。"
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
      "name": "Assistant — Leo"
    },
    {
      "id": "c",
      "name": "Customer — Ada"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "We need thirteen cards for the small workshop, please.",
      "chinese": "小工作坊要十三卡。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "Did you say thirteen or thirty? I want to check the quantity before preparing them.",
      "chinese": "十三还是三十，准备前核。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "Thirteen: one, three. Not thirty: three, zero.",
      "chinese": "十三一三，非三十三零。"
    },
    {
      "id": "turn-04",
      "roleId": "a",
      "english": "Thank you. And the larger group next week needs forty cards, is that right?",
      "chinese": "下周大组四十对吗？"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Yes, forty: four, zero. This week thirteen; next week forty.",
      "chinese": "对四零，本周十三下周四十。"
    },
    {
      "id": "turn-06",
      "roleId": "a",
      "english": "I've got it: thirteen for this workshop and forty for next week. I'll keep the two quantities separate.",
      "chinese": "记好两数量分开。"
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
  "asset": "assets/diagrams/pronunciation-listening-004.png",
  "alt": "数字对照：thirteen十三一三，thirty三十三零，fourteen十四一四，forty四十四零；逐位复述是核听方法非统一重音口诀。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "thirteen/thirty和fourteen/forty有词形声音区别，数量听不清可Did you say…or…?再用one three等逐位核。thirteen重音可随后接词与对比改变，别只靠尾部强弱判。forty正常拼写没有four里的u。逐位是澄清动作，最后仍把数字连本周下周等用途，防核对后放错订单。",
  "examples": [
    {
      "english": "Did you say thirteen or thirty?",
      "chinese": "十三还是三十？"
    },
    {
      "english": "Thirteen: one, three.",
      "chinese": "十三，一三。"
    },
    {
      "english": "Forty cards for next week, four, zero.",
      "chinese": "下周四十卡，四零。"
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
  "prompt": "本周小工作坊需要多少？",
  "choices": [
    {
      "id": "option-1",
      "text": "Thirty"
    },
    {
      "id": "option-2",
      "text": "Thirteen"
    },
    {
      "id": "option-3",
      "text": "Forty for this week"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "顾客先说十三，随后一三澄清并与下周四十分开。听到多个数字后要将各数量连用途时段，不能把三十这个被排除选项当最后要求。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "数量不清时哪项最可靠？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guess from a fixed stress rule and never ask"
    },
    {
      "id": "option-2",
      "text": "Always assume the larger number"
    },
    {
      "id": "option-3",
      "text": "Ask the contrast and read back digits with the context"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "听词尾和语境再针对性问、逐位读回可减少误听。数字重音不是永远固定，不能只凭一个口诀拒绝核实，更不能总选大数代替理解。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给同事的确认，今周十三卡一三，下周四十卡四零，已排除三十；说明核数量后仍按周次分开。完整小段，不只抄两数字。",
  "successCriteria": [
    "十三四十与周次",
    "逐位澄清准确",
    "不混被排除三十"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We've confirmed thirteen cards for this week's workshop, one three, not thirty. Next week's group needs forty cards, four zero. I'll keep the quantities under the correct weeks so that checking the sounds also leads to the right preparation.",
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
  "prompt": "播放后先读十三三十十四四十，再录本周下周确认。伙伴随机听记数，必要时用逐位澄清，不只比谁喊得响。",
  "successCriteria": [
    "数字可辨认",
    "澄清灵活",
    "意义时段匹配"
  ],
  "referenceTurnIds": [
    "turn-03",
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
  "prompt": "新情境：成人活动今天十四本讲义、周日三十本。写确认并逐位一四与三零，排除四十作为今天数，不沿用原十三四十周次。",
  "successCriteria": [
    "今天十四周日三十",
    "一四三零准确",
    "用途数量不换位"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We need fourteen workbooks today, one four, not forty. Sunday's activity needs thirty, three zero. I've checked both quantities and will label the two groups clearly, rather than use the same number for each date after hearing similar sounds.",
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
  "markdown": "关表回答：本周十三与下周四十怎样逐位说？只用teen永远尾重能保证听对吗？核对一三四零，不能保证。明天随机听数字先写再核，然后放日期用途句中录回。澄清不是学习失败，数字关键时主动读回比盲猜更有用；核对后还须防把正确数放到错误时段。"
}
```
