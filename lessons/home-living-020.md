# 居住决策综合挑战 · A Housing Decision With Conditions

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-020",
  "revision": 2,
  "categoryId": "home-living",
  "title": "居住决策综合挑战",
  "titleEnglish": "A Housing Decision With Conditions",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "illustrated",
  "objectives": [
    "综合比较多个需求与信息缺口",
    "形成有条件且可复查的行动方案"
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
  "markdown": "两位合住者比较三套虚构居住方案。表中是语言任务数据，不涉及真实房源、融资或法律建议。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What must be true before we choose?\n\nNell and Hugo compare three flats using a total monthly housing budget of £1,300, including the listed regular bills. Flat A has a known total of £1,240, a shared work corner and a twenty-minute journey for Hugo. Flat B is £1,180 before heating, whose cost is not yet known. It offers a separate study and a thirty-five-minute journey. Flat C has a known total of £1,290 and a separate study, but Hugo's journey would take fifty minutes each way. Nell expects to work from home often, although next quarter's schedule is still being discussed. Hugo has said that a journey above forty minutes would be difficult to sustain. They provisionally favour A because it meets the known budget and travel limit, but they want to test whether the work corner can support calls without disturbing each other. They will ask for B's missing heating information rather than assuming it fits the total budget. If neither works, they will continue searching instead of treating a shortlist as an obligation to choose one.\n\nNell和Hugo的每月居住总预算是1300，含列出的常规账单。A总计1240，共享工作角，Hugo通勤20分钟；B暖气前1180，暖气未知，有书房，通勤35分钟；C已知总计1290，有书房，但通勤单程50分钟。Nell可能常居家，下一季度安排仍在讨论；Hugo认为超过40分钟难以长期维持。暂时偏好A，但需测试工作角能否互不干扰地通话；还要询问B暖气，不能假定总价符合预算。若不合适就继续找，不必强选。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/home-living-020.png",
  "alt": "虚构房源比较：A总月费1240共享工作角通勤20分钟；B1180另加未知暖气有书房通勤35分钟；C总月费1290有书房通勤50分钟。总预算1300，Hugo希望单程不超40分钟。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "综合决策要检查每项约束，不能把未知费用按零计算。meets the known budget限定已知事实，subject to testing表示结论仍依赖验证。rule out可说明某方案与必要条件冲突，keep…under consideration表示暂留而非已选。短名单不是必须选择的义务，建议可包含继续搜索。汇报时说明条件、待核实项和下一行动，比只列“最好”更透明。",
  "examples": [
    {
      "english": "A meets the known budget, subject to testing the work area.",
      "chinese": "A符合已知预算，但还要测试工作区。"
    },
    {
      "english": "We cannot assume B's heating cost is zero.",
      "chinese": "不能假设B的暖气费用为零。"
    },
    {
      "english": "C conflicts with Hugo's stated travel limit.",
      "chinese": "C与Hugo说明的通勤上限冲突。"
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
  "prompt": "为什么B暂时不能被认定符合总预算？",
  "choices": [
    {
      "id": "option-1",
      "text": "Its listed price already exceeds £1,300"
    },
    {
      "id": "option-2",
      "text": "Heating is additional and unknown"
    },
    {
      "id": "option-3",
      "text": "It has no work area"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "B的1180是不含暖气的金额，暖气未知，不能直接与含账单总预算比较后判定合格。原文未说其总价已超，也明确有独立书房。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项总结保留了双方条件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Choose C because only the study matters."
    },
    {
      "id": "option-2",
      "text": "A is provisionally suitable, but its shared work area needs testing."
    },
    {
      "id": "option-3",
      "text": "B is guaranteed cheapest overall."
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "A已知预算和通勤符合，但共享工作角是否适合通话仍需验证，因此只能暂定。C忽略通勤上限，B总费用未知，其他结论都删掉了重要条件。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "为Nell和Hugo写决策摘要，引用图中预算与通勤，解释A为何暂定、B需问什么、C为何冲突，再列下一步及没有合适方案时的退路，不把未知暖气费编成数字。",
  "successCriteria": [
    "三方案事实准确",
    "A测试B暖气C通勤",
    "下一步和继续寻找选项"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "A is the strongest provisional option: its known total is £1,240 and Hugo's journey is twenty minutes. However, you should test whether the shared work corner supports Nell's calls. B remains uncertain because heating is extra; request that information before judging the total cost. C fits the stated budget but exceeds Hugo's travel limit. Confirm Nell's next-quarter schedule, check the outstanding details, and continue searching if no option meets both people's needs.",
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
  "prompt": "看表作两分钟决策说明，分别说出一个已知优势、一个未知项、一个不满足条件的点和下一行动。",
  "successCriteria": [
    "数字与图一致",
    "暂定与确定分开",
    "平衡两位住户需求"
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
  "prompt": "新情境：团队场地总预算600。X总价560、车程20分钟、共享会议角；Y基础520另付未知设备费、有会议室、30分钟；Z总价590、有会议室、60分钟，团队可接受上限40分钟。写条件建议并给出无合适项时的选择。",
  "successCriteria": [
    "X可暂定但会议角待测",
    "Y费用未知Z通勤超限",
    "验证与继续寻找"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "X appears to meet the known cost and travel limits, but the shared meeting corner needs testing before you commit. Y has a separate room and a thirty-minute journey, yet the equipment fee is unknown, so its total cannot be assumed to fit £600. Z exceeds the team's forty-minute travel limit despite fitting the budget. Check the missing fee and meeting needs, and keep searching if neither X nor Y proves suitable.",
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
  "markdown": "合上表回答：B的1180能直接与总预算比较吗？C虽然有书房且费用合适，为什么仍有冲突？核对未知暖气费用与五十分钟通勤。用一句话区分A的已知优势和待验证条件。隔天用新的场地数据重做建议，逐项检查费用范围、时间上限、双方需求和未知项；如果没有符合条件的选择，允许继续寻找，而不是为了完成表格强行推荐。"
}
```
