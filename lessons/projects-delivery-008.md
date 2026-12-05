# 报告项目阻碍 · Report a Blocker and What Can Still Move

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "projects-delivery-008",
  "revision": 2,
  "categoryId": "projects-delivery",
  "title": "报告项目阻碍",
  "titleEnglish": "Report a Blocker and What Can Still Move",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "具体说明阻碍影响哪项工作",
    "提出所需输入并区分仍可进行的任务"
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
  "markdown": "虚构成人作品展说明板制作，缺场地尺寸使排版不能定稿。"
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
      "id": "l",
      "name": "Lead — Farah"
    },
    {
      "id": "w",
      "name": "Worker — Leon"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "l",
      "english": "How is the exhibition-panel project going? Is anything blocking the next step?",
      "chinese": "展板项目怎样，有阻下一步的吗？"
    },
    {
      "id": "turn-02",
      "roleId": "w",
      "english": "The text is checked, but I can't finish the layout without the usable wall dimensions. We only have an old sketch with no measurements.",
      "chinese": "字核好，缺可用墙尺寸不能终排，旧草图无尺寸。"
    },
    {
      "id": "turn-03",
      "roleId": "l",
      "english": "What information do you need, and who can provide it?",
      "chinese": "需什么谁能供？"
    },
    {
      "id": "turn-04",
      "roleId": "w",
      "english": "The venue contact needs to confirm width and height. I've asked, but haven't received them yet. Guessing from the sketch could produce panels that don't fit.",
      "chinese": "场地需核宽高，已问未回，凭草图猜可能不适配。"
    },
    {
      "id": "turn-05",
      "roleId": "l",
      "english": "Can you continue with any work while we follow up?",
      "chinese": "跟进时还能做什么？"
    },
    {
      "id": "turn-06",
      "roleId": "w",
      "english": "Yes, I can prepare the checked text and image captions in separate files. Final panel sizes and layout remain blocked until the dimensions arrive.",
      "chinese": "可备已核文字与图注分文件；终尺寸排版待数据。"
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
  "explanation": "blocked by/without…can't…说明具体缺项，不只泛说stuck。width and height给可回答输入，who provides…定位责任。can still prepare…保留并行可做工作，remain blocked until…界定真正不能继续范围。阻碍报告应有影响、所需、询问状态和可做部分，不凭旧图猜尺寸只为报进度。",
  "examples": [
    {
      "english": "Final layout is blocked by missing wall dimensions.",
      "chinese": "缺墙尺寸阻终排。"
    },
    {
      "english": "We need confirmed width and height from the venue.",
      "chinese": "需场地核宽高。"
    },
    {
      "english": "Text preparation can continue while we wait.",
      "chinese": "等时文字整理可继续。"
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
  "prompt": "具体阻碍是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "No checked text exists"
    },
    {
      "id": "option-2",
      "text": "Confirmed usable wall dimensions are missing"
    },
    {
      "id": "option-3",
      "text": "Every task must stop because a sketch exists"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "文字已核，缺场地可用宽高导致不能定尺寸与终排。旧草图无尺寸，不能代替确认，但其他文字图注准备仍能做，不是整项目全停。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "等待时还能做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guess final measurements and call them confirmed"
    },
    {
      "id": "option-2",
      "text": "Print panels before dimensions"
    },
    {
      "id": "option-3",
      "text": "Prepare checked text and image captions as separate files"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "Leon提出可整理已核文字图注分文件，不依赖终尺寸。猜或先印会放大适配风险，不能因为想显得有进展就把阻碍绕成无据参数。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写阻碍短报，列已核文字、缺可用墙宽高阻终尺寸排版、已问场地未回、需跟进，同时可整理文字图注分文件，不说全部工作都停。",
  "successCriteria": [
    "缺项影响精确",
    "输入者及询问状态",
    "可并行部分"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The text is checked, but final panel sizes and layout are blocked by missing usable wall dimensions. I've asked the venue contact for confirmed width and height and haven't received them yet. We should follow up rather than guess from the unmeasured sketch. Meanwhile, I can prepare the checked text and captions in separate files, so not every part of the project has to stop.",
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
  "prompt": "伙伴说你卡住是不是都没做，你用已完、受阻、仍可做三部分解释，明确要谁给何输入。",
  "successCriteria": [
    "阻碍不模糊",
    "范围不过大",
    "请求可行动"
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
  "prompt": "新情境：成人课程手册文字已核，缺行政确认价格阻最终价目页；已问未回，可继续目录与格式。写报告，不猜价格或称全项目没动。",
  "successCriteria": [
    "缺价格影响价页",
    "行政未回事实",
    "目录格式可继续"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The course descriptions are checked, but the final price page is blocked by missing confirmed prices from administration. I've asked for them and am still waiting. Guessing would risk an incorrect handbook. We can continue with the contents page and formatting while we follow up, but the price page cannot be called final until the confirmed figures arrive.",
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
  "markdown": "闭书回答：一个阻碍是否代表所有任务必须停？有旧草图是否可以猜终尺寸？核对不必，文字图注能继续；不能凭无尺寸图冒充确认。明天换手册价格，分别说缺什么、影响哪项、谁供、已问状态和仍可做什么。具体请求比反复说卡了更容易获得帮助。"
}
```
