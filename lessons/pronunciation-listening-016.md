# 适应不同英语口音 · Compare Regional Synthetic Voices Without Ranking Accents

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-016",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "适应不同英语口音",
  "titleEnglish": "Compare Regional Synthetic Voices Without Ranking Accents",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "用同一信息在两个实际地区声音中核听",
    "保持意义判断而不把声线标签当某群体全部口音"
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
  "markdown": "先在音源设置选择Apple本地英语，在角色声音给Reader A与B选两个地区不同且实际可播的英语声，如en-GB与en-US。先核能播放；只有同一地区或同一声音时不标本项地区对照完成。此处是合成声，不代表地区所有真人。"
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
      "id": "g",
      "name": "Guide"
    },
    {
      "id": "a",
      "name": "Reader A"
    },
    {
      "id": "b",
      "name": "Reader B"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "g",
      "english": "Choose two available English voices from different regions for Reader A and Reader B. They will read the same information. Compare what you understand, not which accent you think is superior.",
      "chinese": "给A B实际选不同地区可用英语声，比理解非优劣。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "The workshop is on Friday afternoon. Please meet by the water table outside the main room at three thirty. Bring the current schedule, not last week's version. If you cannot find the table, ask at reception before following another group.",
      "chinese": "同文：周五午后三点半主室外水桌，带当前表非上周，找不到问前台非跟别组。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "The workshop is on Friday afternoon. Please meet by the water table outside the main room at three thirty. Bring the current schedule, not last week's version. If you cannot find the table, ask at reception before following another group.",
      "chinese": "同样信息由另一实际地区声读。"
    },
    {
      "id": "turn-04",
      "roleId": "g",
      "english": "The intended facts are identical. You may notice differences in vowels, consonants or rhythm, but a device's region label does not represent every person from that region or establish a speaker's nationality.",
      "chinese": "信息同，可听元辅音节奏差，标签非所有人或国籍证据。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "If one version is less familiar, replay the key phrase and check the meeting point, time and document version instead of assuming unfamiliar means incorrect.",
      "chinese": "不熟就重听关键地点时版，非不熟即错。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Then confirm the message in your own words. Getting the same practical meaning from both voices matters more here than imitating either one perfectly.",
      "chinese": "自己复述，同实际意义比完美模仿重要。"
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
  "explanation": "regional synthetic voice是带地区配置的合成示范，不是整地区真实口音代表。same content控制信息不变便于比较，less familiar不等incorrect。可记录实际听到的声音差异和所需澄清，但不从声音推出真人国籍，亦不宣称一种英语天然更好。使用当前App实际可用的本地角色声音；Microsoft当前仅同locale声线不等于完成跨地区对照。",
  "examples": [
    {
      "english": "Both voices give the same meeting point and time.",
      "chinese": "两声同地点时间。"
    },
    {
      "english": "Could you repeat the key phrase in a different way?",
      "chinese": "关键短语换说再说？"
    },
    {
      "english": "Unfamiliar pronunciation doesn't automatically mean an incorrect word.",
      "chinese": "陌生读法不自动等错词。"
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
  "prompt": "两位读者所给实际信息是否变化？",
  "choices": [
    {
      "id": "option-1",
      "text": "Reader B moves the event to Saturday"
    },
    {
      "id": "option-2",
      "text": "No, the text and intended practical facts are the same"
    },
    {
      "id": "option-3",
      "text": "One voice always changes the document version"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "A B同文，周五三点半水桌、现表非旧，比较对象为实际不同声。不能因读法差异自行改事实，也不把不熟声音当消息必变。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "地区标签可支持什么表述？",
  "choices": [
    {
      "id": "option-1",
      "text": "It labels the chosen synthetic-voice configuration, not every regional speaker"
    },
    {
      "id": "option-2",
      "text": "It proves a real person's nationality"
    },
    {
      "id": "option-3",
      "text": "It ranks one accent as inherently more correct"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "标签是所选音源配置，合成样本不代表整群体，不能推真人国籍或等级优劣。听辨练习应看同信息是否可理解，并确认实际选的确为不同地区可播声音。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写双声音听后确认，周五下午三点半主室外水桌、现表非旧、找不到问前台，两声信息同；记录一声陌生可重听不判错，不把标签当整地区代表。",
  "successCriteria": [
    "同文事实准确",
    "陌生时具体澄清",
    "合成地区范围诚实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Both chosen voices give Friday at three thirty by the water table outside the main room, with the current schedule rather than last week's copy. If the table is unclear, ask reception. A less familiar pronunciation is a reason to replay or clarify, not call the message wrong. I'll compare understanding across the actual regional voices while remembering that synthetic labels don't represent every speaker or prove anyone's nationality.",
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
  "prompt": "完成A B实际地区声播放后，用自己的声音复述同信息，再说一项听来不同或需要重听处。重点可懂，不要求模仿国别身份；只有同声时如实记未完成地区对照。",
  "successCriteria": [
    "实际两地区声音",
    "信息复述一致",
    "不排名或推身份"
  ],
  "referenceTurnIds": [
    "turn-02",
    "turn-03"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：周二十一点十五图书室门口见，带新阅读单非上月，找不到问服务台。写跨声音核听后的同义确认与必要澄清计划，不声称一个合成声覆盖所有真实口音。",
  "successCriteria": [
    "新地点时间版本",
    "用意义核听",
    "声源范围不夸大"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the new message, I'll confirm Tuesday at eleven fifteen outside the library, with the new reading list rather than last month's version. If the entrance is unclear, I'll ask the service desk. With two genuinely available regional voices, I'll check those same facts and replay unfamiliar phrases. The aim is reliable meaning across the samples, not a claim that either synthetic voice covers all real accents or that I must sound identical to it.",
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
  "markdown": "闭书回答：换角色名是否等于不同地区音频？不熟读法是否自动错？核对不等须实际选可播地区声，不自动。明天用新见面消息听两声后比事实并复述。声音标签只说明配置，不代表全部真人或国籍；练习关注可懂和澄清，若设备没相应地区声应如实保未完成，而非用一模一样播放伪造多口音。"
}
```
