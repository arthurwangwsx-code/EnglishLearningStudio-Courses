# 说明行李问题 · A Suitcase That Has Not Appeared

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-009",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "说明行李问题",
  "titleEnglish": "A Suitcase That Has Not Appeared",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "准确说明行李未出现及识别信息",
    "区分提交记录与确认找到"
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
  "markdown": "虚构抵达场景，仅使用合成行李与航班信息。不提供真实索赔期限、赔偿额度或航空政策。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Report what you know\n\nAfter arriving on practice flight L204, Rosa waits at the stated baggage area, but her suitcase does not appear. She checks the current area information and asks the baggage-service desk where to report the issue. Her suitcase is medium-sized and grey, with a green fabric strap around it. She has the baggage reference from this simulated journey. She explains that she has not received the case, rather than claiming she knows where it was sent. The staff member records the details and explains the next contact step. Rosa asks for a written report reference and confirmation of how updates will be provided. Creating the report does not mean the suitcase has already been located or that any particular response has been approved.\n\n模拟L204到达后，Rosa在所示行李区等但箱未出现。她查当前区域信息并问行李服务处如何登记。箱中号灰色、绿色布带，持合成行李编号；她只说未收到，不猜被送去哪。工作人员记录并说明跟进，她要书面记录号及更新方式。登记不等于已定位或已批准某种处理。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "has not appeared或haven't received描述到目前没出现，was sent to…则是具体去向，需要证据。baggage reference是关联行李的记录标识，report reference是本次报失登记，两个编号用途不同。medium-sized、grey、with a green strap组成识别描述。ask how updates will be provided确认跟进，不等于已找到或已补偿。",
  "examples": [
    {
      "english": "My suitcase has not appeared in the stated area.",
      "chinese": "我的箱子未在所示区域出现。"
    },
    {
      "english": "It's grey with a green fabric strap.",
      "chinese": "它是灰色，绑绿色布带。"
    },
    {
      "english": "Could I have the written report reference?",
      "chinese": "可以给书面报失记录号吗？"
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
  "prompt": "Rosa目前确定的事实是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "She knows the exact city where the bag was sent"
    },
    {
      "id": "option-2",
      "text": "She has not received her suitcase"
    },
    {
      "id": "option-3",
      "text": "A replacement case is already approved"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "她只确定未收到并可描述箱子，不知道具体去向。记录建立也没有批准替换，因此应避免把猜测地点或结果加入事实说明。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "两个编号为何要分清？",
  "choices": [
    {
      "id": "option-1",
      "text": "One relates to the bag journey and one to the new report"
    },
    {
      "id": "option-2",
      "text": "They are necessarily identical for every service"
    },
    {
      "id": "option-3",
      "text": "Neither can help with a query"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料区分旅程行李编号与新报失登记号，分别关联原行李和当前查询。不能假定所有服务编号相同，也不能因有编号就认为物品已找回。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Rosa写行李服务询问，含模拟L204、已核当前区域但未到、中灰箱绿带、持行李编号，请登记并给书面记录与更新方式。不猜去向、时限或赔偿结果。",
  "successCriteria": [
    "旅程与识别具体",
    "未收到不猜原因",
    "报告编号与更新方式"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I arrived on practice flight L204 and checked the current baggage-area information, but my suitcase has not appeared. It is medium-sized and grey with a green fabric strap. I have the journey's baggage reference. Could you record the issue, give me a written report reference and explain how I will receive updates? I don't know where the case is yet.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用合成资料作一轮行李说明，再询问记录号和更新方式，不透露真实私人物品清单。",
  "successCriteria": [
    "两项外观特征",
    "编号用途区分",
    "未定位状态保留"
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
  "prompt": "新情境：合成展品运输D712到场，但棕色材料箱白标签未出现，有原运输号。向现场服务处说明，要求登记号及更新方式，不猜错送到别的城市。",
  "successCriteria": [
    "D712棕箱白标签",
    "原运输与新报告不同",
    "未收到不猜地点"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Delivery D712 has reached the venue, but the brown materials box with a white label has not appeared in the stated collection area. I have the original shipment reference. Could you record the missing-box query, provide a new report reference and explain how updates will reach us? We haven't confirmed the box's current location.",
  "minimumWords": 45,
  "maximumWords": 100
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "回忆：未收到箱子能证明它被送去某城市吗？建立报告是否代表已定位？核对都是未知。写出journey reference与report reference各自用途，再说两项外观。明天换材料箱登记，检查你是否保留原运输信息与新查询状态；真实航空或赔偿规则不在本课，不能用模拟故事填成现实流程保证。"
}
```
