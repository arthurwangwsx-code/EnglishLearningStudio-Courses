# 协商团体交通安排 · Coordinating a Group Journey

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-019",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "协商团体交通安排",
  "titleEnglish": "Coordinating a Group Journey",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "收集不同成员需求而不擅自代答",
    "核对团体安排、预算和确认责任"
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
  "markdown": "虚构活动协调员Priya与成员Owen讨论团体交通。使用合成偏好，不透露真实成员健康或个人资料。"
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
      "name": "Priya"
    },
    {
      "id": "b",
      "name": "Owen"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Before I book transport for the six of us, I want to check everyone's requirements rather than assume one route suits all.",
      "chinese": "给六人订交通前，我想核对各自需求，不假定同一路线适合所有人。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I need a route without stairs, and I can meet at the main entrance. Please ask the others directly about their needs instead of asking me to speak for them.",
      "chinese": "我需要无楼梯路线，可在正门见。其他人的需求请直接问，不要让我代表。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Of course. The proposed vehicle quote is £72 for the group, but I still need to confirm pickup details and that the service matches the requirements people provide.",
      "chinese": "当然。拟车辆报价全组六人72，但还需确认接车细节及是否符合大家提出的要求。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "Has everyone agreed to the cost split? A group total doesn't automatically mean everyone has accepted twelve pounds each.",
      "chinese": "大家同意分摊了吗？总额不等于每人已接受十二。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Not yet. I'll propose the split separately and wait for replies. I'll also name one person to confirm the booking, so we don't accidentally make duplicate requests.",
      "chinese": "还没，我会另提分摊等回复，并指定一人确认预约，避免重复请求。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "That would help. Please send one final message distinguishing confirmed arrangements from outstanding questions, without including anyone's private explanation unless they choose to share it.",
      "chinese": "有帮助。最后发统一消息区分已确认与待问，不加入个人未选择分享的隐私原因。"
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
  "explanation": "团体协调使用requirements、proposed quote、cost split分别谈需求、报价和分摊。£72 divided by six是每人12的算术，不等于everyone has agreed这一同意状态。speak for someone可能越过本人表达，应直接确认。one booking owner防止重复预约，outstanding questions列剩余问题；共享实际需要即可，不要求公开私人原因。",
  "examples": [
    {
      "english": "Please ask people directly rather than assume their needs.",
      "chinese": "请直接问本人，不要假定需求。"
    },
    {
      "english": "The proposed split is twelve pounds each, subject to agreement.",
      "chinese": "拟每人十二英镑，待同意。"
    },
    {
      "english": "One person will confirm the booking after the checks.",
      "chinese": "核实后由一人确认预约。"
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
  "prompt": "72除六的12代表什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A possible equal split, not evidence of everyone's consent"
    },
    {
      "id": "option-2",
      "text": "A confirmed payment by every member"
    },
    {
      "id": "option-3",
      "text": "The full group fare"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "12是均分计算，成员是否接受仍需分别回复。报价72是全组，不是单人12已经支付，也不能用算术结果替代每个人的同意。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Owen希望怎样处理其他成员需求？",
  "choices": [
    {
      "id": "option-1",
      "text": "He should invent answers for all six"
    },
    {
      "id": "option-2",
      "text": "Ask each person directly and keep private reasons private"
    },
    {
      "id": "option-3",
      "text": "Ignore everyone else's requirements"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Owen明确只说自己的需要，请协调员直接询问其他人。共享确认所需的实际安排不等于把私人解释公开，也不是忽略团体内差异。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Priya写给全组的确认前消息，说明72报价与拟12分摊、请各人回复实际需求和同意、接车细节待核实及单一预约负责人。别把未回复者记已同意或要求说明私密原因。",
  "successCriteria": [
    "总价算术与同意区分",
    "本人回复需求无需原因",
    "一人预约及待查细节"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The proposed transport quote is £72 for six people, which would be £12 each if everyone agrees to that split. Please reply directly with any practical travel requirements and whether the proposed cost works for you; you do not need to explain private reasons. Pickup details and suitability are still being checked. I will be the only person confirming the booking after those questions are resolved, then send one final arrangement to everyone.",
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
  "prompt": "主持一次团体安排检查，分别询问需求、分摊同意与接车点，最后指定预约负责人。",
  "successCriteria": [
    "不让一人代表全部",
    "计算不是同意",
    "隐私与实际信息分开"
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
  "prompt": "新情境：六人共享工作坊报价90，拟每人15，但材料需求与费用同意未查，场地时间也待确认。写组织消息，邀请各人直接回复、一人预约，不强求私人解释。",
  "successCriteria": [
    "90与15的状态",
    "材料需求个人确认",
    "场地待查单一负责人"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The workshop quote is £90 for six people, giving a proposed equal share of £15, but that split still needs everyone's agreement. Please reply with your practical material requirements and whether the cost is acceptable; private explanations are optional. The venue time is also unconfirmed. I'll coordinate the replies and be the single person accepting the booking, then share one clear summary of what is confirmed and what remains open.",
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
  "markdown": "回忆：算出每人12能证明大家同意吗？Owen能否自动代表其他五人的需要？核对不能、应本人确认。给团体方案列报价、拟分摊、回复状态和负责人四项。明天换工作坊安排，不要求私人理由，保留实际需求核实；最终通知明确已确认与待定，避免多个成员重复预约或在没有回复时替别人作同意决定。"
}
```
