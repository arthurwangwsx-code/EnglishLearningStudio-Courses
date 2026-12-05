# 推断段落之间的关系 · Connect Ideas across Paragraphs

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-011",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "推断段落之间的关系",
  "titleEnglish": "Connect Ideas across Paragraphs",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "判断段落的原因对比与结果关系",
    "用证据解释而非仅猜连接词"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading"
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
  "markdown": "虚构社区屋顶花园短文，三段分别提出问题、介绍回应、总结变化与限制。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A Garden above the Street\n\nThe community centre's roof used to be an empty paved space. In summer, visitors avoided it because there was nowhere to sit out of the sun. A survey of centre users suggested that people wanted a quiet place to talk after classes.\nThe volunteers therefore installed movable planters and two shaded benches. They chose containers rather than planting directly into the roof, following the building team's requirements. However, the garden cannot stay open when strong winds make the roof unsuitable for visitors.\nSince the garden opened, more class members have stayed for informal conversations. The centre has not counted every visitor, so it cannot say how much total attendance has changed. The project has responded to a reported need, while its wider effect is still being measured.\n\n屋顶原空铺地，夏季无荫人避，调查希望课后安静聊天。志愿者因此放移动盆栽和遮荫长椅，按建筑要求不直接种屋顶；大风不开放。开后更多组员留下聊，但未全面数客流，不能量化总出席变化。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "段落关系可用功能概括：第一段问题和需求，第二段回应并补限制，第三段观察结果但限定证据。therefore标结果，however标转折，because给原因；没有连接词也可能有逻辑关系，需看内容是否真的支持。more class members不是所有访客精确增幅，结尾限制防止从观察直接跳到全中心客流结论。",
  "examples": [
    {
      "english": "The second paragraph describes a response to the problem.",
      "chinese": "第二段说明对问题的回应。"
    },
    {
      "english": "However introduces a limit on access.",
      "chinese": "however引出开放限制。"
    },
    {
      "english": "The final paragraph reports a change with a measurement limit.",
      "chinese": "末段报告变化并限定测量。"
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
  "prompt": "第二段与第一段主要是什么关系？",
  "choices": [
    {
      "id": "option-1",
      "text": "It gives an unrelated historical story"
    },
    {
      "id": "option-2",
      "text": "It describes a response to the need identified"
    },
    {
      "id": "option-3",
      "text": "It proves all visitors dislike gardens"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "第一段说明无荫与聊天需求，第二段用因此介绍盆栽长椅回应。不是无关历史，也没证明所有人喜恶；关系由实际内容支持而非只看一个词。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "结尾未全面计数的作用是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "It limits claims about the size of attendance change"
    },
    {
      "id": "option-2",
      "text": "It cancels the existence of the benches"
    },
    {
      "id": "option-3",
      "text": "It proves no one used the garden"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "未全面计数限制可量化总客流结论，但不抹掉设施或课后交谈观察。段尾常用限制调整前面结果的范围，不能把谨慎表达读成完全没效果。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写三句段落功能摘要再加一句总体结论，涵盖问题、回应、观察及计数限制。用至少一个因果和一个对比连接，不宣称精确客流提升。",
  "successCriteria": [
    "三段功能对应",
    "逻辑连接有依据",
    "测量限制保留"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The first paragraph explains why the roof was unpopular and identifies a need for a quiet meeting place. The second describes the volunteers' response, while also noting a wind-related restriction. The final paragraph reports more informal conversations but limits claims about total attendance. Overall, the garden addresses a stated need, although its wider impact has not yet been fully measured.",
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
  "prompt": "只看问题、回应、限制三个提示复述文章关系，再指出哪个句子阻止过度结论。",
  "successCriteria": [
    "不是逐词复述",
    "逻辑顺序清楚",
    "限制有文本依据"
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
  "prompt": "新情境：图书角原太暗少人用，志愿者加台灯；之后有人停留更久但没系统计数。写三段功能的简短摘要，保留观察与量化不同，不沿用屋顶天气。",
  "successCriteria": [
    "图书角新因果",
    "回应对应问题",
    "不虚构增幅"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The opening identifies poor lighting as a reason people avoided the reading corner. The next section explains the response: volunteers added desk lamps. The ending notes that some readers now stay longer, but no systematic count has been made. The structure moves from problem to action to a qualified observation, rather than proving a precise increase in use.",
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
  "markdown": "离文回答：第二段是原因还是回应？结尾限制是否否定所有观察？核对回应与不是。明天给新三段短文各写五字功能，再用箭头连原因、对比或结果。也问连接词是否与实际内容一致；不要见therefore就接受无证据因果。段落阅读要建立信息关系，同时保留作者对结果范围的限定。"
}
```
