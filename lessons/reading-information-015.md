# 完成职场资料阅读 · Turn a Work Brief into an Accurate Action

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-015",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "完成职场资料阅读",
  "titleEnglish": "Turn a Work Brief into an Accurate Action",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "从工作说明整合要求与负责人",
    "识别满足与不满足条件的选项"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "reading",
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
  "markdown": "阅读虚构同事对培训场地简报的讨论记录。可选朗读，先凭文本标硬要求、偏好与待确认。"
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
      "name": "Ari"
    },
    {
      "id": "b",
      "name": "Mei"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "The brief says our training group has eighteen people and needs a projector. A room near the station is preferred, but capacity is essential.",
      "chinese": "简报十八人要投影，近站优先但容量硬需。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "Room A has twenty seats and a projector. It is a fifteen-minute walk from the station and costs eighty pounds for the afternoon.",
      "chinese": "A二十座有投影，走十五分钟，下午八十镑。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Room B is only five minutes away and costs seventy pounds, but it has sixteen seats. It doesn't meet the group-size requirement.",
      "chinese": "B五分钟七十镑但十六座，不满足人数。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "The brief also says we must confirm access from one until five on 9 July. Neither listing states the available date, so we still need that check.",
      "chinese": "还需七月九日一点到五点，两清单无日期需问。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Then Room A is the better candidate on the listed features, not a confirmed booking. I'll ask the venue about the date and access hours.",
      "chinese": "A是已列条件更好候选，不是已订，我问日期时段。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "I'll prepare the request with the eighteen-person count and projector need. We shouldn't call B suitable just because its walk is shorter.",
      "chinese": "我写十八人与投影要求，别因B近就叫合适。"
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
  "explanation": "brief里的needs/essential通常给硬要求，preferred给可权衡偏好；不能把近站优先压过实际坐不下。listing states与still need check区分资料已给和待确认。candidate不是booking，满足列出的容量设备也不证明指定日期可用。工作阅读可建需求→证据→缺口→行动四步，让比较直接生成准确询问。",
  "examples": [
    {
      "english": "Capacity is essential; distance is a preference.",
      "chinese": "容量硬需，距离偏好。"
    },
    {
      "english": "Room A meets the listed size requirement.",
      "chinese": "A满足已列人数要求。"
    },
    {
      "english": "Availability on 9 July still needs confirmation.",
      "chinese": "七月九日可用仍需确认。"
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
  "prompt": "为何B虽近仍不满足简报？",
  "choices": [
    {
      "id": "option-1",
      "text": "It costs more than A"
    },
    {
      "id": "option-2",
      "text": "It has sixteen seats for eighteen people"
    },
    {
      "id": "option-3",
      "text": "The brief forbids every near-station room"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "十六座不足十八人是硬要求失败；B还更便宜，距离是偏好而非禁令。不能只选一项醒目优点忽略必须满足条件。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "A现在能称什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A candidate, pending the date and access check"
    },
    {
      "id": "option-2",
      "text": "A fully confirmed booking for 9 July"
    },
    {
      "id": "option-3",
      "text": "A room with no projector"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "容量投影合适但清单未给指定日期时段，须问后才可确认。candidate与confirmed状态不同，现有信息不能凭适配参数替代实际预约。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给负责人写场地阅读结论，区分硬需与偏好，对比A/B，列七月九日十三至十七可用待确认并指定下一步询问。保留每下午英镑价格，不宣称订成。",
  "successCriteria": [
    "硬需优先",
    "数据与单位准确",
    "状态行动明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For eighteen people needing a projector, Room A is the stronger listed candidate: twenty seats, a projector and an eighty-pound afternoon rate. Room B is closer and cheaper at seventy pounds, but its sixteen seats are insufficient. Neither listing confirms 9 July from one to five. Ari will ask about that availability before we describe any room as booked.",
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
  "prompt": "向同伴口头汇报适合哪个、为什么、还缺什么、谁去问，回看简报核四项。",
  "successCriteria": [
    "推荐有证据",
    "限制保留",
    "行动责任清楚"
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
  "prompt": "新情境：十二人录音培训需安静房和插座，X十四座有插座但噪声未知，Y十座安静。写候选与缺口，周三可用都未给，不把X所有条件已满足。",
  "successCriteria": [
    "新需求完整",
    "噪声未知不跳过",
    "日期仍待问"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The session needs twelve seats, power sockets and a quiet room. X has fourteen seats and sockets, but its noise level is unknown. Y is quiet but has only ten seats, so it fails the capacity requirement. X is a candidate requiring further checks, not a confirmed solution. We must ask about noise and Wednesday availability before booking.",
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
  "markdown": "不看记录回答：preferred能否随意压过essential？A合列参数是否证明已订？核对不能与不证明。明天给新简报列硬需、偏好、候选证据与缺口四栏，再写一条由负责人执行的询问。也问未知是否被我默认为满足；空白不是通过。职场资料阅读要让推荐、确认和行动状态保持一致，避免好看的比较变成错误承诺。"
}
```
