# 确认会议行动项 · Turning Discussion Into Action Items

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-008",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "确认会议行动项",
  "titleEnglish": "Turning Discussion Into Action Items",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "从会尾摘要提取负责人动作与截止",
    "区分已同意任务和待定决定"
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
  "markdown": "虚构团队准备下一次演示，所有任务为合成练习。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What happens after the meeting?\n\nAt the end of a meeting, the chair summarises three points. Mei will update the sample slides by Tuesday at three. Luis will check the two figures after Mei sends the draft and will reply by Wednesday noon. The choice of venue is still open because the coordinator needs a reply from the host. Someone writes 'slides, figures, venue' in the notes, but that list loses the owners, sequence and deadlines. A clearer record keeps the first two as agreed actions and the venue as an unresolved decision with a named follow-up. The chair asks Mei and Luis to confirm that the summary matches what they accepted, instead of treating silence as proof they agreed to every possible task.\n\n会尾三点：Mei周二三点前更新幻灯，Luis收到稿后核两数字周三中午回复，场地待主办答。只写slides figures venue漏人顺序截止；清楚记前两同意动作，场地为未决有跟进人。主持请MeiLuis核摘要合接受范围，不以沉默当全同意。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "action item需动词、负责人、时点，will update与will check说明承诺，after…标依赖顺序。still open是未决，不应列同done或agreed。by Tuesday at three与by Wednesday noon是两个截止，不混为开始。confirm the summary核记录对应已接受事项，避免把名词列表或沉默当作完整任务分配。",
  "examples": [
    {
      "english": "Mei will update the slides by Tuesday at three.",
      "chinese": "Mei周二三点前更新。"
    },
    {
      "english": "Luis checks the figures after receiving the draft.",
      "chinese": "Luis收稿后核数字。"
    },
    {
      "english": "The venue remains open, with the coordinator following up.",
      "chinese": "场地待定由协调跟进。"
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
  "prompt": "Luis核数字依赖什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Receiving Mei's draft"
    },
    {
      "id": "option-2",
      "text": "A venue already confirmed"
    },
    {
      "id": "option-3",
      "text": "Every slide being approved by everyone"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "原文明确after Mei sends the draft，核数字须有稿。场地仍未知，没有要求全员批准，行动顺序与输入依赖应按文字保留。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "场地该如何记？",
  "choices": [
    {
      "id": "option-1",
      "text": "An unresolved decision with coordinator follow-up"
    },
    {
      "id": "option-2",
      "text": "A completed venue booking"
    },
    {
      "id": "option-3",
      "text": "Luis's automatic extra task"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "场地等待主办回复，应列未决并指协调人跟进。不能因它出现在会议笔记就当已订，也不应悄加给核数字的Luis。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "把名词笔记改成清晰会后记录，列Mei周二三点幻灯、Luis稿后核两数周三中午回、场地协调人待答，最后请两人核接受范围。",
  "successCriteria": [
    "动作人时点",
    "依赖顺序",
    "未决与已接受分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Mei will update the sample slides by Tuesday at three. After receiving the draft, Luis will check the two figures and reply by Wednesday noon. The venue is still unconfirmed; the coordinator will follow up with the host. Mei and Luis, please confirm that these actions match what you accepted, so the notes don't add responsibilities by assumption.",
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
  "prompt": "听一段合成会尾摘要，复述两行动和一未决项，分别说负责人及下一步。",
  "successCriteria": [
    "不是只列名词",
    "截止与依赖清楚",
    "未决定不当完成"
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
  "prompt": "新情境：社区活动Jo周四十点前写说明，Tia收到后核两地点周五四点回，雨天室内地点待管理员答由Pat追。写行动记录并请JoTia核，不把Pat问过当订好。",
  "successCriteria": [
    "两行动截止顺序",
    "Pat跟进未决地点",
    "接受范围待核"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Jo will write the activity note by Thursday at ten. Tia will check the two locations after receiving it and reply by Friday at four. The indoor rain option is still awaiting the manager's answer, with Pat following up. Jo and Tia should check that this record matches their agreed tasks; asking about the indoor space is not a confirmed booking.",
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
  "markdown": "不看摘要回答：名词列表够不够行动记录？场地提过是否等于订好？核对不够、不是。把每项扩成谁做什么何时，再用after标依赖。明天换社区说明记录，区分同意任务和未决；会尾确认是防止记录失真，不是用沉默或一页笔记让大家承担所有可能后续。"
}
```
