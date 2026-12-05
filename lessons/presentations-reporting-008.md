# 说明已完成事项 · Report What Is Finished

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "presentations-reporting-008",
  "revision": 2,
  "categoryId": "presentations-reporting",
  "title": "说明已完成事项",
  "titleEnglish": "Report What Is Finished",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "区分已完成、进行中和下一步",
    "用具体完成物支持简短进展汇报"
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
  "markdown": "虚构成人摄影展准备，所有作品名单与照片均不存在于真实用户资料中。"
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
      "id": "h",
      "name": "Hana"
    },
    {
      "id": "s",
      "name": "Sam"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "h",
      "english": "Can you give us a short update on the photography display? We need to know which parts are ready for the setup team.",
      "chinese": "摄影展进展简报，需知布展组可用哪些。"
    },
    {
      "id": "turn-02",
      "roleId": "s",
      "english": "I've finished the list of twelve photographs and checked the photographers' names. The printed captions aren't ready yet; I'm still shortening two descriptions.",
      "chinese": "十二照片名单与作者名核完，印制图注未好，还在缩两条。"
    },
    {
      "id": "turn-03",
      "roleId": "h",
      "english": "Can the setup team use the list now, or does it depend on those descriptions?",
      "chinese": "名单现在可用还是要等图注？"
    },
    {
      "id": "turn-04",
      "roleId": "s",
      "english": "They can use the list to plan the order. I'll send it after this meeting, clearly marked as the photo list, not the final caption set.",
      "chinese": "名单可规划顺序，会后发，标明照片名单而非最终图注套。"
    },
    {
      "id": "turn-05",
      "roleId": "h",
      "english": "What's the next step for the captions?",
      "chinese": "图注下一步？"
    },
    {
      "id": "turn-06",
      "roleId": "s",
      "english": "I'll send the revised descriptions to the tutor this afternoon. After that check, we can prepare the caption file for printing.",
      "chinese": "午后发修改描述给导师，核后可备图注印刷文件。"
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
  "explanation": "I've finished…与I'm still…分别介绍已完及进行中，aren't ready yet不隐藏缺项。can use the list now说明哪项成果可实际接续，not the final caption set避免收件人用错范围。After that check说明下一步依赖，不能把待导师核的文件当成已打印交付。本课重在让别人能接着做，而不是只报告自己很忙。",
  "examples": [
    {
      "english": "I've finished the photo list and checked the names.",
      "chinese": "照片名单及姓名核完。"
    },
    {
      "english": "I'm still shortening two descriptions.",
      "chinese": "还在缩两条描述。"
    },
    {
      "english": "The team can use the list to plan the order.",
      "chinese": "团队可用名单规划顺序。"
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
  "prompt": "布展组目前可用什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "A final printed caption set"
    },
    {
      "id": "option-2",
      "text": "The finished photo list for planning the order"
    },
    {
      "id": "option-3",
      "text": "An unmentioned new camera"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Sam说名单已完可规划顺序，会后发，但图注还需缩写核查。不能因展览整体在准备就把所有相关文件都标完成，也没有新相机信息。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "图注打印文件前还有什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The tutor checks the revised descriptions"
    },
    {
      "id": "option-2",
      "text": "Nothing, all captions are already printed"
    },
    {
      "id": "option-3",
      "text": "The team changes every photographer's name"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Sam午后先发修改描述给导师，核后才备打印文件。已核姓名不需要任意重改，未完成图注也不能在进展摘要中被提升为印刷终稿。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写进展短报，说明十二照片名单与姓名核完可布展用，图注尚待两条缩写、午后导师核，再备打印文件；区分成果范围与下一步。",
  "successCriteria": [
    "已完可用成果",
    "进行中具体",
    "下一步有依赖"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've finished the list of twelve photographs and checked the photographers' names. The setup team can use it to plan the order. The caption set isn't ready yet because I'm shortening two descriptions. I'll send those to the tutor this afternoon and prepare the printing file after the check. I'll label the ready document as the photo list so it isn't confused with final captions.",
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
  "prompt": "用一分钟交接，伙伴追问能否拿去印图注，你解释名单与图注状态并给下一步。",
  "successCriteria": [
    "不是只说很忙",
    "成果范围清楚",
    "计划不写已做"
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
  "prompt": "新情境：成人故事夜八位讲者名单姓名已核，可排顺序；介绍页仍改一条，晚间给协调人核后备打印。写短进展，不照搬十二照片与导师下午安排。",
  "successCriteria": [
    "八讲者可排序",
    "一介绍未完",
    "晚上核后打印准备"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The list of eight speakers is complete, with names checked, so the team can plan the order. The introduction pages aren't ready yet; I'm revising one paragraph. I'll send it to the coordinator this evening and prepare the printing file after that check. The ready list should not be treated as the final introduction pack.",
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
  "markdown": "闭书回答：名单可用是否代表图注可印？完成事项应只说忙不忙吗？核对不代表，应说具体可用成果。明天用八位讲者情境把已完、进行中、下一步各写一句，让伙伴复述现在能做什么。若伙伴把名单当图注终稿，说明你需要补范围标签而不是再堆进度百分比。"
}
```
