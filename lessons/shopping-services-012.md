# 理解服务条款 · Understanding a Service Summary

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "shopping-services-012",
  "revision": 2,
  "categoryId": "shopping-services",
  "title": "理解服务条款",
  "titleEnglish": "Understanding a Service Summary",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "提取服务范围与变更条件",
    "把摘要缺项转成明确核实问题"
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
  "markdown": "阅读虚构工作室服务说明，仅用于语言理解，不提供真实法律、合同或消费者权利结论。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What does the booking include?\n\nA local repair studio offers a fictional bag-cleaning service. Its summary says the basic price includes an inspection and cleaning of the outer fabric. It does not include replacing broken zips or repairing the lining. Customers receive a separate quote if additional work is suggested, and the studio says it will wait for approval before starting that work. The summary gives an estimated completion period of five working days after inspection, not after the booking request. It does not explain how customers can change a collection appointment. Before booking, Arlo asks for that procedure and the full written service description. He checks that the estimate depends on inspection and does not assume every stain can be removed simply because cleaning is included.\n\n虚构清洁服务基础价含检查与外层布料清洁，不含换拉链或修内衬；建议额外工作会另报价、等批准后再做。预计完成时间为检查后五工作日，不是预约请求后；摘要未写如何改取件时间。Arlo询问流程与完整说明，也不把含清洁理解成保证去掉所有污渍。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "includes与does not include划定服务范围，a separate quote表示另行报价，不代表已获批准。after inspection决定预计时长起点；after booking会改变含义。wait for approval说明需顾客明确同意，suggested work只是建议。未说明改期流程时用Could you explain how…?询问，不自己补成免费或收费的规则。",
  "examples": [
    {
      "english": "The basic price includes an inspection.",
      "chinese": "基础价格包含检查。"
    },
    {
      "english": "Additional work requires a separate quote and approval.",
      "chinese": "额外工作需另行报价与批准。"
    },
    {
      "english": "Does the estimate start after inspection?",
      "chinese": "预计时长从检查后算吗？"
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
  "prompt": "五工作日的起点是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The booking request"
    },
    {
      "id": "option-2",
      "text": "The inspection"
    },
    {
      "id": "option-3",
      "text": "Any day the customer chooses"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "摘要明确after inspection，起点是检查后。预约请求未必与检查同一天，因此改写成预约后五天会给出材料没有的交付承诺。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "清洁包含在服务中能推出什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every stain is guaranteed to disappear"
    },
    {
      "id": "option-2",
      "text": "Zip replacement is included automatically"
    },
    {
      "id": "option-3",
      "text": "Outer fabric cleaning is within the stated scope"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "包含的是外层布料清洁，不是保证去掉所有污渍，也不自动包括修拉链。服务动作、效果保证和额外维修是不同信息，不能互相替代。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Arlo写预约前询问，复述已知基本范围和检查后预计五工作日，确认额外工作先报价批准，并询问改取件预约流程。不宣称这份虚构说明具有任何法律效力。",
  "successCriteria": [
    "范围与起点准确",
    "额外工作需批准",
    "缺项变成问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand that the basic service covers inspection and outer-fabric cleaning, with completion estimated five working days after inspection. Please confirm that any additional work will receive a separate quote and wait for my approval. Could you also explain how to change a collection appointment and send the full written service description before I book?",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "从一段虚构服务说明中说出两项包含、一项不包含和一项仍需询问的信息。",
  "successCriteria": [
    "包含与保证分开",
    "时间起点明确",
    "未知不自行补全"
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
  "prompt": "新情境：虚构相片打印服务含十张基础校色与打印，不含修复破损照片；检查文件后预计三工作日，改取件规则未写。写确认与提问，不套用清洁包或拉链内容。",
  "successCriteria": [
    "十张校色打印范围",
    "破损修复不含",
    "检查后时长与改期问题"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I understand the basic service includes colour adjustment and printing for ten photos, but not restoration of damaged images. Is the three-working-day estimate counted after the files are checked? Please explain how collection appointments can be changed. If restoration is suggested, I'd like a separate quote and a chance to approve it before any extra work begins.",
  "minimumWords": 45,
  "maximumWords": 95
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：预约后五天与检查后五工作日相同吗？含清洁是否保证每个污渍都去掉？核对起点与单位不同、服务范围不等于效果保证。把摘要里已写和没写的信息分开，再为缺项拟问句。明天换打印服务，检查包含项、额外批准、预计起点和改期流程四方面；真实合同判断另行核实，本课不替代法律建议。"
}
```
