# 安排里程碑 · Plan Milestones with Visible Results

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-006",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "安排里程碑",
  "titleEnglish": "Plan Milestones with Visible Results",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "按先后安排少量可检查里程碑",
    "区分到某日期与达成该阶段结果"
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
  "markdown": "虚构成人社区故事册项目，周次为此练习的相对安排。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What should exist at each milestone?\n\nThe team is making a short community story booklet. In week one, the milestone is a complete story list with authors confirmed. In week two, it is a draft booklet with text and picture positions. In week three, it is a checked final file ready to print. The team should describe the result at each milestone, not just write three dates on a calendar. If the story list is not complete, the draft layout may need to wait or use clearly marked gaps. Reaching week three does not automatically mean the final file is ready.\n\n社区短故事册第一周里程碑为故事清单全且作者确认，第二周含文图位置的草稿册，第三周核完可印最终文件。写阶段结果不只三日期。清单不全会使排版等或留明标缺项，到第三周不自动算终稿好。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/projects-delivery-006.png",
  "alt": "三周故事册里程碑：第一周清单完整作者确认，第二周草稿有文字与图位置，第三周核完可印最终文件；日期到不等于成果达成。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "milestone result说明阶段可看到什么，by the end of week…给希望达成界限。ready to print比file exists要求更具体，may need to wait保留前置缺项影响。里程碑不是每周都打勾的日期，而是日期与成果配对；清单、草稿、最终版为不同成熟程度，不可互称。",
  "examples": [
    {
      "english": "The first milestone is a complete story list with confirmed authors.",
      "chinese": "首里程碑是完整清单与作者确认。"
    },
    {
      "english": "By week two, we aim to have a draft booklet.",
      "chinese": "目标第二周有草稿册。"
    },
    {
      "english": "The final file is ready only after the checks are complete.",
      "chinese": "检查完后终稿才可印。"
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
  "prompt": "第二周希望看到什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Only a calendar date with no file"
    },
    {
      "id": "option-2",
      "text": "A draft with text and picture positions"
    },
    {
      "id": "option-3",
      "text": "Every printed copy already delivered"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "第二里程碑明确草稿册要有文字与图位置，不是纯日期，也不是已交纸本。阶段结果与最终交付不同，不能把所有周次都写成同一完成状态。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "到了第三周能自动算达成吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "No, the final file still needs the defined checks"
    },
    {
      "id": "option-2",
      "text": "Yes, time passing proves file quality"
    },
    {
      "id": "option-3",
      "text": "Yes, even if no stories are listed"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料强调到日期不等于结果可用，第三周要求核完可印终稿。经过时间无法证明文件存在或质量，更不能在基础故事清单都没有时勾完成。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写三周故事册计划，逐周列成果与核查重点，说明清单不全对排版的影响和第三周须实际核完才达成。不要只列日期或承诺纸本已经交付。",
  "successCriteria": [
    "三阶段结果不同",
    "清单到排版依赖",
    "时间与达成分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "In week one, we aim for a complete story list with authors confirmed. Week two's milestone is a draft with text and picture positions. In week three, the goal is a checked file ready to print. If the list is incomplete, layout may wait or show marked gaps. The dates alone don't prove that the results are ready.",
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
  "prompt": "伙伴只说第一周第二周第三周，你追问每周应该存在什么，再复述可检查结果。",
  "successCriteria": [
    "不只报时间",
    "结果可观察",
    "依赖清楚"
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
  "prompt": "新情境：成人活动指南三阶段，周一核地点名单、周三有文字地图草稿、周五核完电子终稿可发。写里程碑与名单不全影响，不能到周五就自动算可发。",
  "successCriteria": [
    "周一周三周五结果",
    "名单依赖地图",
    "核完才可发"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Monday's milestone is a checked location list. By Wednesday, we aim to have a guide draft with text and map positions. Friday's result should be a checked digital file ready to share. An incomplete location list may delay the map or require marked gaps. Reaching Friday doesn't make an unchecked file ready for distribution.",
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
  "markdown": "闭书回答：里程碑只是一串日期吗？第一周清单不全为什么影响第二周？核对还需可检查结果，排版依赖实际内容。明天用活动指南列周一周三周五，各补一句看到什么才算达成。阶段目标清楚让进度可复核，但不能用到点来替代检查，也不要把草稿存在当成终稿已分发。"
}
```
