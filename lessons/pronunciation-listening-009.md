# 听辨时间与金额 · Separate a Time from an Amount

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-009",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "听辨时间与金额",
  "titleEnglish": "Separate a Time from an Amount",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "听清时间与金额里的相似数字",
    "复述时保留单位和对应事项"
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
  "markdown": "虚构活动咨询对话，票价是练习数值，不是现实活动价格。第一次先只听记时间与钱，随后看表核对。"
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
      "id": "c",
      "name": "Customer — Inez"
    },
    {
      "id": "s",
      "name": "Staff — Davi"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "c",
      "english": "Could you tell me when the afternoon talk starts and how much a ticket costs? I need to write both details for my colleague.",
      "chinese": "下午讲座何时、票多少钱，给同事记两项。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "It starts at two fifteen, and one ticket costs thirteen pounds fifty. Please keep the time and price on separate lines.",
      "chinese": "两点十五，票十三镑五十，分行记。"
    },
    {
      "id": "turn-03",
      "roleId": "c",
      "english": "I heard two fifty for the start. Was it two fifteen or two fifty? And is the price thirteen fifty, not thirty fifteen?",
      "chinese": "开场两点十五还是五十，价十三五十非三十五？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "The time is two fifteen, quarter past two. The price is thirteen pounds and fifty pence, not thirty pounds fifteen.",
      "chinese": "两点十五，过两点一刻；十三镑五十便士非三十镑十五。"
    },
    {
      "id": "turn-05",
      "roleId": "c",
      "english": "Thank you. So the talk starts at two fifteen and the ticket is thirteen pounds fifty. The similar numbers belong to different fields.",
      "chinese": "时间两点十五价十三五十，两字段。"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "Correct. Read both back with their units whenever the sound or meaning is unclear, rather than repeat only a number.",
      "chinese": "模糊时带单位复述非只数。"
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
  "asset": "assets/diagrams/pronunciation-listening-009.png",
  "alt": "咨询表：开始十四点十五即过两点一刻，非十四点五十；票十三镑五十便士非三十镑十五；时间金额分字段带单位。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "two fifteen在此时间，thirteen pounds fifty是金额，quarter past two重述时间方便核。pounds/pence给钱单位，at接时间、costs接价帮助区分字段。只说fifteen或fifty会丢对应关系，问两种可能再完整复述。价格为原创故事数，不由练习推任何现实商家或币值推荐。",
  "examples": [
    {
      "english": "The talk starts at two fifteen, quarter past two.",
      "chinese": "讲座两点十五。"
    },
    {
      "english": "A ticket costs thirteen pounds fifty.",
      "chinese": "票十三镑五十。"
    },
    {
      "english": "Did you say fifteen or fifty for the time?",
      "chinese": "时间十五还是五十？"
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
  "prompt": "最后确认开始时间是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two fifty"
    },
    {
      "id": "option-2",
      "text": "Thirteen pounds fifty"
    },
    {
      "id": "option-3",
      "text": "Two fifteen, quarter past two"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "员工用两点十五与过两点一刻互释，排两点五十。十三镑五十是票价不是时点，综合听辨要把数字与单位字段绑定再作答。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪条复述最可靠？",
  "choices": [
    {
      "id": "option-1",
      "text": "Fifteen, fifty, somewhere"
    },
    {
      "id": "option-2",
      "text": "The talk starts at two fifteen; the ticket is thirteen pounds fifty"
    },
    {
      "id": "option-3",
      "text": "Thirty fifteen must mean both fields"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "完整复述带讲座开始及票价单位，能让对方核两个不同字段。孤立数字或一数代表两项都增加误会，不能靠听到类似音就任意拼回消息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给同事的确认，讲座两点十五即quarter past two，票十三镑五十便士，已排两点五十及三十镑十五。按时间金额分句、单位完整，不声称真实购票。",
  "successCriteria": [
    "时价准确",
    "相似数被澄清",
    "单位保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The afternoon talk starts at two fifteen, quarter past two, not two fifty. A ticket costs thirteen pounds and fifty pence, not thirty pounds fifteen. I've checked both details and kept the start time separate from the price. This confirms the information; no ticket has been purchased in the practice.",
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
  "prompt": "不看表听后报时间价，再核错并录完整复述，伙伴尝试按你声音填写两字段。",
  "successCriteria": [
    "数字可辨",
    "字段单位齐",
    "针对误听核问"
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
  "prompt": "新情境：虚构晚间活动六点四十五开始，费用十四镑三十便士，别听成六点十五或四十镑十三。写确认带quarter to seven重述与金额单位，不沿用下午讲座。",
  "successCriteria": [
    "18:45时间",
    "GBP14.30价",
    "澄清近音单位"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The evening event starts at six forty-five, quarter to seven, not six fifteen. The fee is fourteen pounds thirty pence, not forty pounds thirteen. Please keep those on separate lines with the time and money units. I'll read them back so we can check the similar-sounding numbers before passing the information on.",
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
  "markdown": "关表回答：quarter past two是哪时点？thirteen fifty若不说单位为什么可能含糊？核对两点十五，缺字段不能知时间钱或别的数。明天用六点四十五十四镑三十先听填两栏，再说完整确认。数字训练不只是重复发音，最终应能传达对应事项和单位，不能把正确声音放到错误信息框里。"
}
```
