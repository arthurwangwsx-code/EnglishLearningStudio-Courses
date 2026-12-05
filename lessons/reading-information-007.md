# 按步骤理解操作说明 · Follow Instructions in the Right Order

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-007",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "按步骤理解操作说明",
  "titleEnglish": "Follow Instructions in the Right Order",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "按步骤读取操作说明",
    "识别前提条件和完成信号"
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
  "markdown": "虚构借书柜操作，只是英语信息排序，不要求输入真实证件或扫描任何链接。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Borrow a Book from the Community Cabinet\n\nFirst, choose a book and check that the borrowing card is inside its cover. If the card is missing, ask the desk before taking the book. Next, write the book title and today's date on the cabinet sheet. You don't need to write your home address. Then place the borrowing card in the box marked Out. Take the book only after these steps are complete. When you return it, put the card back inside and mark Returned on the sheet. A blank line does not mean the book has been recorded as borrowed.\n\n先选书查封面内借阅卡，缺卡先问总台。再在柜表写书名今日日期，不需住址。卡放Out盒后方可拿书。还书卡放回、表标Returned；空行不等于借阅已登记。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/reading-information-007.png",
  "alt": "借书顺序：选书查卡，缺卡先问；登记书名日期无需住址；卡放Out后才拿书；还书放回卡并标Returned。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "first/next/then组织步骤，only after明确先完成再行动；if card missing是例外分支，不应跳过继续。marked Out里的marked说明盒标签，不是要求写住址。when return引出归还流程，与借走步骤不同。读操作文要同时找顺序、条件、记录完成标志，不因看到一个空白表格就假定已经成功登记。",
  "examples": [
    {
      "english": "Check the card before taking the book.",
      "chinese": "拿书前查卡。"
    },
    {
      "english": "Take it only after recording the title and date.",
      "chinese": "登记书名日期后才拿。"
    },
    {
      "english": "Mark Returned when you bring it back.",
      "chinese": "带回时标已归还。"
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
  "prompt": "卡片缺失时应先做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Take the book and ignore it"
    },
    {
      "id": "option-2",
      "text": "Write a home address"
    },
    {
      "id": "option-3",
      "text": "Ask at the desk"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "if card missing后给明确先问总台分支，不能跳到拿书。住址不需要，补私人信息也不能替代缺卡处理，步骤条件须一起读。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "什么时候可拿走书？",
  "choices": [
    {
      "id": "option-1",
      "text": "After the listed borrowing steps are complete"
    },
    {
      "id": "option-2",
      "text": "As soon as you see a blank line"
    },
    {
      "id": "option-3",
      "text": "Before choosing a book"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "only after这些步骤完成才拿书，空行不是登记完成信号。顺序词与限制共同决定行动时间，不能把出现表格等同操作成功。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给新读者写借走与归还简要说明，保留缺卡先问、登记书名日期、不写住址、卡入Out后取书及归还标记。用顺序词，不复制成无条件清单。",
  "successCriteria": [
    "条件分支保留",
    "步骤有先后",
    "完成标记清楚"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "First choose a book and check its card. If the card is missing, ask the desk. Next record the title and date, without your home address. Put the card in the Out box, then take the book. On return, replace the card and mark Returned on the sheet.",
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
  "prompt": "看流程图口头教同伴借书，再加入缺卡怎么办。回听对方是否知道哪一步后才能拿书。",
  "successCriteria": [
    "顺序自然",
    "例外可处理",
    "借还不混"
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
  "prompt": "新情境：借桌游先查盒内清单，少件先问；写游戏名日期、借用牌放Borrowed盒后拿走；归还补牌并标Returned。写流程，不加入住址或收费等未给规则。",
  "successCriteria": [
    "桌游新物件",
    "少件分支明确",
    "借还完成信号"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Choose a game and check the contents list first. If a piece is missing, ask the desk before borrowing. Record the game name and date, then put its loan tag in the Borrowed box. Take it after completing those steps. When returning it, replace the tag and mark Returned.",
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
  "markdown": "关图回答：only after表达先做还是随时做？缺卡能按正常流程直接拿吗？核对先完成与不能。明天把一份新说明画成顺序加例外两条线，再找最终完成标记。也问归还流程是否和借走完全一样；并不一样。操作阅读要追踪状态变化，不能因页面出现按钮或空表就宣称已办成。"
}
```
