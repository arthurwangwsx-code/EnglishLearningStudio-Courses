# 完成实用短文阅读 · Combine Information in a Practical Short Text

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "reading-information-010",
  "revision": 2,
  "categoryId": "reading-information",
  "title": "完成实用短文阅读",
  "titleEnglish": "Combine Information in a Practical Short Text",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "整合预约说明与时段表",
    "根据个人约束选择可行行动"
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
  "markdown": "虚构成人电脑帮助台。价格免费不代表所有服务和任意时段都可提供。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A Short Visit to the Computer Help Desk\n\nThe centre offers free help with basic computer tasks on Wednesdays. The morning slot runs from ten to eleven and covers email settings. The afternoon slot runs from two to three and covers organising files. Each visitor must book one slot at the desk before Tuesday closes. Bring your own device if you want to practise on it, but do not bring passwords written on the public booking sheet. This is guided help, not a repair service. You work until noon on Wednesday and want to organise your documents, so use both the schedule and the booking rule when planning your visit.\n\n周三免费基础电脑帮助，十到十一邮件设置，十四到十五文件整理。每人周二结束前总台订一时段，自带设备练；勿把密码写公开表。是指导非维修。你周三工作至十二且想整理文件，应同时用表与预约规则。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/reading-information-010.png",
  "alt": "周三帮助表：上午十至十一邮件，下午十四至十五文件整理；周二结束前总台订一段。免费指导非维修，公开表不写密码。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "实用综合阅读把目的、个人可用时间、服务主题与预约前提一起比对。covers指涵盖内容，must book给必要步骤，before Tuesday closes是活动前截止。free只说明费用，不取消预约或扩大维修范围。if want practise on own device说明带设备用途，do not bring passwords on public sheet保护敏感字段，不要求透露密码来完成课程。",
  "examples": [
    {
      "english": "The afternoon slot covers organising files.",
      "chinese": "下午时段讲文件整理。"
    },
    {
      "english": "Book one slot before Tuesday closes.",
      "chinese": "周二结束前订一时段。"
    },
    {
      "english": "Free help is not a repair service.",
      "chinese": "免费帮助不是维修。"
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
  "prompt": "哪项最符合你的时间与目的？",
  "choices": [
    {
      "id": "option-1",
      "text": "Morning email help while still working"
    },
    {
      "id": "option-2",
      "text": "Afternoon file organisation, booked by Tuesday"
    },
    {
      "id": "option-3",
      "text": "Any time on Thursday without booking"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "你十二后才空且要整理文档，下午两至三对应主题，还必须周二前订。不能只看免费选任意时段，也不能忽略主题与个人工作时间。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "公开预约表应写密码吗？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, free help always requires it publicly"
    },
    {
      "id": "option-2",
      "text": "Only if the password is short"
    },
    {
      "id": "option-3",
      "text": "No, the notice says not to put passwords there"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "原文明确不把密码写公开表，课程也不需要真实密码。自带设备练习与公开披露凭据不同，不能为了预约擅自增加敏感信息要求。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写访问计划，选下午文件整理、周二结束前总台订一段、周三十四到十五到场、自带设备练但不公开密码，并保留非维修范围。让计划体现两处信息综合。",
  "successCriteria": [
    "主题时间都合适",
    "预约先于访问",
    "服务隐私范围准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll book the afternoon slot at the desk before Tuesday closes. It covers organising files from two to three on Wednesday, after I finish work at noon. I'll bring my device for practice, but won't write passwords on the public sheet. The free session offers guidance, not hardware repair.",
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
  "prompt": "不看表向朋友说明为什么选下午、何时预约、带什么与不写什么。",
  "successCriteria": [
    "选择有依据",
    "步骤时间准确",
    "限制明确"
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
  "prompt": "新情境：周六简历帮助九至十讲格式、十一至十二讲面试，每人周五前订一段。你十点才空且要练面试。写选择与预约计划，不沿用电脑密码情节。",
  "successCriteria": [
    "面试需求匹配",
    "新截止时段",
    "不擅增服务"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll choose the eleven-to-twelve interview practice on Saturday because I am only free after ten and want speaking practice. I must book one slot before Friday. The nine-to-ten session is about CV formatting, so it doesn't match either my available time or my main purpose for this visit.",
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
  "markdown": "关表回答：免费是否等于免预约？只看可用时间不看主题能选对吗？核对不是与不一定。明天把新短文拆成目的、时间、前提、范围四栏，再写行动顺序。也问活动日与截止日是否同一天；本例不同。综合阅读需让不同段落和表中信息一起支持决定，不是从最醒目数字挑一个答案。"
}
```
