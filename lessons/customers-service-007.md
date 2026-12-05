# 解释操作步骤 · Explain a Service Process Step by Step

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "customers-service-007",
  "revision": 2,
  "categoryId": "customers-service",
  "title": "解释操作步骤",
  "titleEnglish": "Explain a Service Process Step by Step",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "分步骤解释材料领取流程并核理解",
    "指出条件步骤与最后可取得的结果"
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
  "markdown": "虚构成人课程柜台的预约领取流程，仅用合成预约信息练习，不要求提供真实身份资料。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Collecting a reserved workbook\n\nTo collect a reserved workbook, first show the desk assistant the collection message. The assistant checks the reservation number against the list. Next, check the course title and your name on the pack with the assistant. If either detail is wrong, ask for it to be checked before taking the pack. Finally, when the details match, collect the workbook and keep the collection slip. A customer does not need to start a second reservation just because they are collecting the first one. The assistant can explain one step at a time and ask which part needs more detail.\n\n取预约讲义：先给柜台看领取消息，员工对名单核号；再一起核资料包课程名及姓名，任一错先请核不拿走；吻合才领取并留凭条。领取不需另开第二预约。员工可逐步说再问哪步需详。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/customers-service-007.png",
  "alt": "讲义领取流程：出示消息员工核预约号、一起核课程名姓名；任一错先问；吻合才领并留凭条，不另建预约。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "first/next/finally给顺序，against the list说明与名单比对，if either detail is wrong指两项任一错都先核。when details match给领取条件，one step at a time减信息负担。确认理解可问Which part…?而非机械只问懂了吗，也不把领取说成新预约导致重复。",
  "examples": [
    {
      "english": "First, show the collection message.",
      "chinese": "先出示领取消息。"
    },
    {
      "english": "If either detail is wrong, ask before taking the pack.",
      "chinese": "任一信息错先问再取。"
    },
    {
      "english": "Which step would you like me to explain again?",
      "chinese": "哪一步需再说明？"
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
  "prompt": "课程名或姓名错时怎么办？",
  "choices": [
    {
      "id": "option-1",
      "text": "Take any pack and change it later without telling anyone"
    },
    {
      "id": "option-2",
      "text": "Ask for the detail to be checked before taking it"
    },
    {
      "id": "option-3",
      "text": "Create an unrelated second reservation automatically"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "图和正文都说任一项错误先让员工核清，吻合才取。任拿资料或自动重复预约不解决原有信息问题，还可能让领取记录更混乱。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "这次领取本身需要新预约吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "No, collecting the existing reservation does not require a second one"
    },
    {
      "id": "option-2",
      "text": "Yes, every step creates a new booking"
    },
    {
      "id": "option-3",
      "text": "Only if the customer keeps a slip"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料明确不因领取第一预约就另建第二预约，凭条只是领取后保留记录。流程说明要区分已有预约的使用与新建，不能从步骤数推出预约数。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "向顾客写简洁领取说明，先消息核号、再课程姓名、错先问、吻合领留凭条，最后邀请对方指出哪步需再解释，不要求真实个人资料。",
  "successCriteria": [
    "步骤和条件顺序",
    "无重复预约",
    "理解核对有用"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "First, show your collection message so we can check the reservation number. Next, check the course title and name on the pack with us. If either is wrong, ask before taking it. When the details match, collect the workbook and keep the slip. You don't need a second reservation. Which step would you like explained again?",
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
  "prompt": "一人讲流程一人故意把核错后取听反，员工用一小步纠正，不从头快速重念全部。",
  "successCriteria": [
    "分步可跟随",
    "核错条件保留",
    "按疑问补说明"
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
  "prompt": "新情境：取预约展览图册先出示取书消息，员工核号，再核书名与数量；错先核，吻合才取留凭条，不需新预约。写说明并邀请具体追问。",
  "successCriteria": [
    "书名数量替新对象",
    "错误先核后取",
    "不用重复预约"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "First, show the collection message so the assistant can check the reservation number. Then check the catalogue title and quantity together. If either is wrong, ask for a check before taking the books. Once they match, collect them and keep the slip. This uses your existing reservation, not a new one. Please tell me which part needs more explanation.",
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
  "markdown": "闭书回答：任一信息错能否先拿走不说？三个步骤是否代表要三次预约？核对不能，也不是。明天用图册领取讲流程，伙伴追问数量错误时你只补相关条件。解释清楚不靠一口气背完所有步骤，应让顾客知道当前做什么、何时可继续和哪里能提出具体问题。"
}
```
