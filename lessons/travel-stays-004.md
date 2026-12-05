# 询问酒店设施 · Asking About Hotel Facilities

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-004",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "询问酒店设施",
  "titleEnglish": "Asking About Hotel Facilities",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "询问设施位置、开放时段与是否包含",
    "区分提供设施与免费使用"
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
  "markdown": "阅读虚构酒店房间说明卡，设施与收费只适用于本题，不代表真实酒店服务。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Read the room information card\n\nThe room card says breakfast is served in the ground-floor dining room from seven to nine thirty. Wi-Fi is included in this booking. There is a laundry room on the lower level, but using the machines costs extra. The small gym is open from six in the morning to ten at night. Ask reception about any facility you are not sure how to use.\n\n房间说明卡：早餐地面层餐厅七点至九点半，这次预订含Wi-Fi；下层有洗衣房，但洗衣机另收费；小健身房早六至晚十开放；不确定设施如何使用可问前台。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "where询问位置，what time询问时间，is…included询问是否包含。There is a laundry room只说明存在，不意味着免费；costs extra明确另付。from…to…说明开放时段，at night区分晚十而非早十。早餐有供应时间也不能单靠这句话确认已包含在房价，缺失费用信息应另问。",
  "examples": [
    {
      "english": "Where is breakfast served?",
      "chinese": "早餐在哪里供应？"
    },
    {
      "english": "Is breakfast included in my booking?",
      "chinese": "这次预订包含早餐吗？"
    },
    {
      "english": "Does using the laundry cost extra?",
      "chinese": "使用洗衣设施另收费吗？"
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
  "prompt": "本题明确包含哪项？",
  "choices": [
    {
      "id": "option-1",
      "text": "Wi-Fi"
    },
    {
      "id": "option-2",
      "text": "All laundry use"
    },
    {
      "id": "option-3",
      "text": "Every meal"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "卡片直接说Wi-Fi included，洗衣机另收费，餐食只给早餐时地未说全部免费。设施存在、提供时间和费用包含属于不同信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "健身房十点关闭中的十点是什么时间？",
  "choices": [
    {
      "id": "option-1",
      "text": "Ten at night"
    },
    {
      "id": "option-2",
      "text": "Ten in the morning"
    },
    {
      "id": "option-3",
      "text": "Any time the guest chooses"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "原文to ten at night明确晚十点，开始为早六点。只记数字ten会丢掉上午晚上的区别，也不能把开放时段改成随时可用。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同伴写房间卡摘要，包含早餐时地、Wi-Fi包含、洗衣另付、健身房晚十关，再说明早餐是否包含仍需问前台，不自创答案。",
  "successCriteria": [
    "早餐七至九点半地面层",
    "Wi-Fi与洗衣费用区别",
    "健身时间和早餐费用未知"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Breakfast is in the ground-floor dining room from seven to nine thirty. Wi-Fi is included, but the laundry machines cost extra. The gym closes at ten at night. We still need to ask whether breakfast is included in our booking.",
  "minimumWords": 35,
  "maximumWords": 65
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用where、what time、included各问一个设施问题，回答只用说明卡已有信息。",
  "successCriteria": [
    "位置时间费用分开",
    "早晚清楚",
    "未知直接询问"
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
  "prompt": "新情境：虚构创作中心含Wi-Fi，茶水间九至五开放，打印另付，储物柜有但费用未写。给新成员写摘要并提出一个未确认费用问题，不沿用酒店设施。",
  "successCriteria": [
    "Wi-Fi包含茶水时间",
    "打印另付",
    "储物柜费用问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Wi-Fi is included at the creative centre. The tea room is open from nine to five, and printing costs extra. There are lockers, but the information doesn't give their price. Could you ask whether locker use is included?",
  "minimumWords": 30,
  "maximumWords": 60
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "遮住卡片回答：有洗衣房是否等于免费洗衣？早餐供应时段是否证明包含房价？核对两者都不能据此推断。把每项设施分成位置、时间、费用三栏，未知处写问号。明天换创作中心说明，用不同问词补信息；保留早晚与included的范围，不把“提供”自动翻成“免费”。"
}
```
