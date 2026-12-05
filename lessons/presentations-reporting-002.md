# 描述简单数字 · Describe Simple Counts Clearly

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-002",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "描述简单数字",
  "titleEnglish": "Describe Simple Counts Clearly",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "illustrated",
  "objectives": [
    "准确描述各组数量及总数",
    "保留数字单位避免混淆人和材料"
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
  "markdown": "虚构成人课程报名表，数字为语言练习，不是真实学习者数据。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Count people, not just numbers\n\nOur Saturday classes have twenty learners in total. Ten are in the conversation class, six are in the reading class and four are in the writing class. Each learner joins one class in this practice example. The conversation class is the largest group. The writing class is the smallest. These numbers describe learners, not rooms or teachers.\n\n周六三班共二十名学习者：对话十人、阅读六人、写作四人。本例每人只上一班。对话最多，写作最少。数字单位是学习者非房间或教师。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/presentations-reporting-002.png",
  "alt": "虚构周六班表：对话十、阅读六、写作四、每人只一班所以合计二十名学习者。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "There are ten learners…介绍人数，in total给总数，largest/smallest比较组规模。本题每人只一班，所以十加六加四为二十；真实表若人员重叠不可随便相加作独立总人数。说数时要带learners单位，不能只报10、6、4让人猜是什么，也不能由人数推出课程效果好坏。",
  "examples": [
    {
      "english": "There are six learners in the reading class.",
      "chinese": "阅读班六名学习者。"
    },
    {
      "english": "There are twenty learners in total.",
      "chinese": "共二十名学习者。"
    },
    {
      "english": "The conversation class is the largest group.",
      "chinese": "对话班人数最多。"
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
  "prompt": "写作班多少学习者？",
  "choices": [
    {
      "id": "option-1",
      "text": "Six"
    },
    {
      "id": "option-2",
      "text": "Twenty"
    },
    {
      "id": "option-3",
      "text": "Four"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "表中Writing对应四，六是阅读，二十是三班总计。读数字时先匹配行和单位，不能拿同表任何数字作答或把合计当单班。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "为什么本例可合计二十名不同学习者？",
  "choices": [
    {
      "id": "option-1",
      "text": "Each learner joins one class in this example"
    },
    {
      "id": "option-2",
      "text": "Every table can always be added without checking"
    },
    {
      "id": "option-3",
      "text": "Conversation learners also join every other class"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "课文明说本例每人只一班，三组无重叠可相加。它没有提出所有表都能这样加的规则，若一人多班则需另查独立人数，不能照搬总数。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用完整句汇报三班各人数、合计与最大最小组，说明单位学习者且本例每人一班。不用人数推断谁学习效果更好。",
  "successCriteria": [
    "10六四及总二十",
    "最大最小正确",
    "单位与范围明确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "There are twenty learners in our Saturday classes. Ten are in conversation, six in reading and four in writing. Each person joins one class. Conversation is the largest group, and writing is the smallest.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表口头讲数字，伙伴故意说二十是老师数，你用完整句纠正单位。",
  "successCriteria": [
    "数字读清",
    "行与单位对应",
    "不推效果"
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
  "prompt": "新情境：成人活动三组分别画画八人、摄影五人、陶艺七人，每人一组共二十。写数字汇报，指出最大最小，不沿用原课程班数。",
  "successCriteria": [
    "八五七二十正确",
    "画画最大摄影最小",
    "每人一组单位人"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Twenty adults join our activity groups, with one group per person. Eight are in drawing, five in photography and seven in pottery. Drawing has the largest group, and photography has the smallest. These are participant counts.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：六对应哪一班？为什么总数能直接相加？核对阅读班，本例每人只一班无重叠。明天用画画摄影陶艺新表先说单位再读各组，最后最大最小。人数多不证明教学更好；若不能确认成员是否重叠，就先问清，不把三个数的和自动宣布为独立参与人数。"
}
```
