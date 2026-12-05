# 询问依赖条件 · Ask What Must Happen Before the Next Step

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-009",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "询问依赖条件",
  "titleEnglish": "Ask What Must Happen Before the Next Step",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "用before after once询问前置条件",
    "避免把可准备工作误当必须等同一输入"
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
  "markdown": "虚构成人展览邀请制作，识别发布前依赖与可先做的准备。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Which work really depends on the missing input?\n\nThe team wants to send the exhibition invitation on Thursday. Before sending, the venue contact must confirm the room and the organiser must check the start time. The designer asks whether the colour draft also needs to wait for those answers. It does not: the designer can prepare the visual layout with clearly marked placeholder fields. The invitation cannot be sent while the room or time is still a placeholder. Once both details are confirmed, the team replaces the placeholders, checks the complete message and sends it. Asking about dependencies helps the team avoid both guessing important facts and delaying work that can safely begin.\n\n周四发邀请前场地核房、组织者核开始时间。设计问颜色草稿是否也等，不必，可先做视觉并清楚留占位。房时仍占位不能发，两项确认后替换核整封再发。问依赖同时避免猜重要事实和无谓延可做准备。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "Before sending…must…给发布必要条件，does the draft need to wait?核另一动作是否同样依赖。once both…两项齐后，clearly marked placeholders可用于内部准备但不冒充完整通知。依赖是动作之间关系，不是项目里所有任务都自动串成一条线；先问再安排可减少空等。",
  "examples": [
    {
      "english": "What must be confirmed before we send the invitation?",
      "chinese": "发邀请前需确认什么？"
    },
    {
      "english": "Can layout begin while the room is being checked?",
      "chinese": "核房时排版可先开吗？"
    },
    {
      "english": "Once both details are confirmed, replace the placeholders.",
      "chinese": "两项确认后替换占位。"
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
  "prompt": "哪些输入是正式发送前必须确认？",
  "choices": [
    {
      "id": "option-1",
      "text": "Room and start time"
    },
    {
      "id": "option-2",
      "text": "Only the designer's favourite colour"
    },
    {
      "id": "option-3",
      "text": "Nothing if placeholders look attractive"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "正文明确房间与开始时间都需确认，视觉漂亮不能把占位变实际地点时点。正式外发条件与内部设计可开工条件不同，不能混为同一完成状态。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "缺房时信息时设计能否做颜色草稿？",
  "choices": [
    {
      "id": "option-1",
      "text": "No, every task always waits for every input"
    },
    {
      "id": "option-2",
      "text": "Yes, with clear placeholders, but not send it as final"
    },
    {
      "id": "option-3",
      "text": "Yes, by inventing a room and calling it confirmed"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "草稿可先用明确占位，正式发送仍等房时确认及整封核查。允许准备不授权编造，依赖判断应按动作，而非全等或全猜两个极端。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写邀请依赖说明，发前房间开始时间双核，可先颜色排版草稿且占位明显；两项齐后换掉核整封再发，不因能做草稿就称可发布。",
  "successCriteria": [
    "发送必要双输入",
    "草稿可并行但有标记",
    "替换复核后外发"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Before sending the invitation, we need the venue's room confirmation and the organiser's checked start time. Layout can begin with clearly marked placeholders while those details are checked. Once both are confirmed, replace the placeholders and check the complete message before sending. Starting a colour draft doesn't mean the invitation is ready to publish, but missing details don't require all preparation to wait.",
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
  "prompt": "伙伴问是不是所有工作都等，你分草稿与外发两种动作说依赖，说明占位的边界。",
  "successCriteria": [
    "按动作识别前置",
    "不猜真实信息",
    "不无谓全停"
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
  "prompt": "新情境：成人课程目录外发前需教务核开课日、行政核费用；可先做带明显占位的目录排版。写依赖和两项齐后替换复核，不把占位目录当正式。",
  "successCriteria": [
    "开课日费用双核",
    "排版可并行",
    "替换复核再发"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The catalogue needs a checked course date from teaching and confirmed fees from administration before release. We can prepare the layout with obvious placeholders while waiting. Once both inputs arrive, replace them and check the complete catalogue before sharing it. A layout draft can move forward, but placeholders must not be presented as confirmed dates or prices in a final notice.",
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
  "markdown": "闭书回答：before sending条件会自动阻止所有草稿工作吗？占位为何不能外发当事实？核对不自动，草稿可并行；占位未确认。明天用目录日期费用画两条输入到外发的关系，再说哪些准备可先开。依赖问题要帮助排顺序，不是用一个缺项让所有任务都陷入无谓等待。"
}
```
