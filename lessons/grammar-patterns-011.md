# 现在完成时与时间关系 · Connect Earlier Experience to Now

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "grammar-patterns-011",
  "revision": 2,
  "categoryId": "grammar-patterns",
  "title": "现在完成时与时间关系",
  "titleEnglish": "Connect Earlier Experience to Now",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "区分现在完成时与明确过去时间",
    "用since for描述延续至今的状态"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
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
  "markdown": "两位成人谈社区摄影展筹备与彼此经历。注意已经完成的昨天事件与仍连接现在的经历、状态。"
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
      "name": "Amir"
    },
    {
      "id": "b",
      "name": "Clara"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Have you ever helped with a photography exhibition? We're putting one together at the library, and I'd like your advice.",
      "chinese": "你曾帮办摄影展吗？图书馆在筹备，想听建议。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Yes, I've helped with two local shows. I worked on the last one in April, when we displayed photographs of the old market.",
      "chinese": "帮过两个，上一回四月展旧市场照片。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I've lived near that market for six years, but I haven't photographed the early stalls yet. Is the morning light useful there?",
      "chinese": "住附近六年，还没拍早摊，晨光适合吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "It is. I've known several stallholders since 2020, and they often welcome a polite request. Yesterday I asked one about this project.",
      "chinese": "适合。2020起认识几摊主，常欢迎礼貌请求，昨天问了一位此项目。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Great. We've already chosen the exhibition room, but we haven't selected all the pictures. This week has been busy so far.",
      "chinese": "已选展室，照片未全定，本周目前忙。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Then let's review the pictures tomorrow. I'll tell you what worked in April, and you can explain what you've done so far this time.",
      "chinese": "明天看图，我说四月经验，你说本次进展。"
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
  "explanation": "have/has加过去分词把经历、结果或持续状态连到现在：I've helped、haven't selected。for six years是持续长度，since 2020是起点，仍住仍认识才适合本例完成时。in April/yesterday指定已结束过去时间，用worked/asked而非have worked yesterday。this week可因说者视为未结束而用完成时；时间词不是脱离语境的唯一开关。",
  "examples": [
    {
      "english": "I've lived here for six years.",
      "chinese": "我在这里住了六年，目前仍住。"
    },
    {
      "english": "I've known them since 2020.",
      "chinese": "2020年起我就认识他们。"
    },
    {
      "english": "I asked a stallholder yesterday.",
      "chinese": "昨天我问过一位摊主。"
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
  "prompt": "哪句正确区分经历与时间明确事件？",
  "choices": [
    {
      "id": "option-1",
      "text": "I've helped with two shows; I worked on one in April."
    },
    {
      "id": "option-2",
      "text": "I have worked on a show yesterday."
    },
    {
      "id": "option-3",
      "text": "I know them since 2020 with no link to now."
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "先用完成时说至今经历，再用一般过去时交代四月那次。yesterday是结束过去时间，不与本句have worked搭配；延续认识用have known更符合所给语境。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪个搭配表达2020起至今认识？",
  "choices": [
    {
      "id": "option-1",
      "text": "I've known them for 2020."
    },
    {
      "id": "option-2",
      "text": "I've known them since 2020."
    },
    {
      "id": "option-3",
      "text": "I knew them tomorrow."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "since后接起点2020，for接长度如six years。原文关系仍延续，用have known；不能把起点当时长，也不能把过去式与明天混搭。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写摄影展筹备更新，含一次过去具体经历、目前已完成与未完成、一个延续至今状态。至少用for或since并明确起点或长度，不把昨天动作强套完成时。",
  "successCriteria": [
    "时态与时间一致",
    "完成未完成有别",
    "for/since对象准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've helped with two local exhibitions, and I worked on the last one in April. I've lived near the market for six years, so I know the area well. We've already chosen our room, but we haven't selected all the photographs yet. Yesterday I asked a stallholder about taking pictures. Tomorrow we'll review the selection.",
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
  "prompt": "口述到目前的一项经历，然后补出具体发生时间，再说一项延续至今状态。录回核have done与did是否各有用途。",
  "successCriteria": [
    "经历细节衔接",
    "时间具体",
    "持续状态真实或虚构明确"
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
  "prompt": "新情境：你组织维修小组，去年五月办过一次，本次已找到场地但尚未收齐工具；你自2022年住当地。写进度并提一个have you ever问题，不沿用摄影展。",
  "successCriteria": [
    "新项目进度完整",
    "since与过去日期区分",
    "问题结构正确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've lived in this area since 2022 and have helped with several repair activities. We ran our first workshop in May last year. For the new session, we've found a room, but we haven't collected all the tools yet. Have you ever repaired a lamp or a radio? Your experience could help us plan the next practice table.",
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
  "markdown": "合上对话回答：since后接起点还是长度？昨天问过用asked还是have asked yesterday？核对起点与asked。明天写三条至今进展，再为其中一条补具体过去日期，主动改变时态。也问自己持续状态是否仍成立；若已结束，不因出现for就机械用完成时。能解释时间与现在的关系，比只圈already和yet更可靠。"
}
```
