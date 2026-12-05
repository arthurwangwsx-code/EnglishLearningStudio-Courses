# 健康信息沟通挑战 · A Health-Information Conversation, Not a Diagnosis

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "wellbeing-fitness-020",
  "revision": 2,
  "categoryId": "wellbeing-fitness",
  "title": "健康信息沟通挑战",
  "titleEnglish": "A Health-Information Conversation, Not a Diagnosis",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "illustrated",
  "objectives": [
    "综合整理观察、来源与待问问题",
    "拒绝把截图或课堂数据当个人诊疗依据"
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
  "markdown": "综合语言任务，所有人物、截图与数据均虚构。沟通和信息核对参考[NHS](https://www.nhs.uk/nhs-services/gps/what-to-ask-your-doctor/)与[MedlinePlus](https://medlineplus.gov/evaluatinghealthinformation.html)，不提供诊断、分诊或治疗。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Put each kind of information in its proper place\n\nIn a simulated appointment-preparation task, Lena has three kinds of material. Her private practice note records a feeling first noticed on Monday, absent for part of Tuesday and noticed again on Wednesday; it gives no cause. A friend has sent a cropped post claiming a guaranteed cure, with no visible source or date. A general information page has an identifiable publisher and review date, but it does not discuss Lena's individual situation. Lena's job is not to choose a treatment from these materials. She separates observations from online claims, keeps the timing gap in her account and asks for the original source behind the post. She prepares questions about what the unfamiliar terms mean, which points remain uncertain and what the appropriate professional needs to know. She also asks about communication support without recording the request as already arranged. In the language exercise, a successful outcome is an accurate, limited summary and a clear set of questions. It is not a diagnosis, a promised appointment outcome or a reason to disregard real health needs. She can practise with entirely invented details and keep real personal information out of the classroom.\n\n模拟预约准备：Lena私人练习笔记周一首次感觉、周二部分无、周三再现，无原因；朋友裁剪帖保证治愈，无来源日期；一般信息页有发布者审阅日，不谈个人。任务不是选治疗，而是分观察与宣称、保留间歇、要原文，备术语、未知与医护需要信息问题。语言支持仅请求待定。成功是准确有限总结和清晰问题，非诊断或预约结果保证，也不能忽视现实健康需要，可全用假资料。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/wellbeing-fitness-020.png",
  "alt": "综合信息表：私人练习时间线含间歇但无诊断；裁剪治愈帖只是未追溯宣称；一般来源有机构审阅日非个人适用结论；支持请求非安排已确认。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "observation、claim、general information、confirmed arrangement分别是观察、宣称、一般资料和确认安排，不能互换。does not establish说明证据边界，不等于相反已证实。I would like to ask…组成问题，my note records…忠实引用；keep the gap保留时间事实。综合沟通应准确有限，并让合适专业方解释个人问题，不通过语言模型范文生成诊断。",
  "examples": [
    {
      "english": "My note records a gap, so the feeling was not described as constant.",
      "chinese": "笔记有间歇，未描述为持续。"
    },
    {
      "english": "A general source is not an individual diagnosis.",
      "chinese": "一般来源不是个人诊断。"
    },
    {
      "english": "My support request is pending, not confirmed.",
      "chinese": "支持请求待定，未确认。"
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
  "prompt": "哪种总结没有越出材料？",
  "choices": [
    {
      "id": "option-1",
      "text": "The cropped post proves Lena's cure"
    },
    {
      "id": "option-2",
      "text": "The practice note records timing without a cause"
    },
    {
      "id": "option-3",
      "text": "The source page diagnoses every reader"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "笔记只记录出现与间歇，没有原因判断。裁剪帖缺依据，一般页不讨论个体；三类材料都不能直接成为Lena的诊断或治愈证据。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "本课成功验收是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Accurate limited reporting and clear questions"
    },
    {
      "id": "option-2",
      "text": "A fabricated diagnosis to fill the lesson"
    },
    {
      "id": "option-3",
      "text": "Assuming requested support is already booked"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "任务明确只训练忠实表达、求证和问题准备。编造诊断超出语言课，支持请求也仍待确认，不能为了完成任务把未知填成已解决。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Lena写模拟预约准备摘要，保留周一周二间歇周三、原因未知、截图需来源、一般资料非个体结论，列术语与未知问题和支持待定。不要写任何治疗或真实健康资料。",
  "successCriteria": [
    "四类资料边界",
    "时间线不删间歇",
    "问题与支持状态准确"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "My practice note records a feeling first noticed Monday, absent for part of Tuesday and noticed again Wednesday; I don't know the cause. The cropped cure claim needs an original source, and the general page does not establish what applies to me. I want to ask an appropriate professional to explain unfamiliar terms, what remains uncertain and what information is needed next. My communication-support request is still pending. This is a fictional language summary, not a diagnosis or treatment choice.",
  "minimumWords": 65,
  "maximumWords": 145
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看表向模拟专业方说明观察，再分开讲来源问题和沟通支持请求，最后邀请纠正理解。",
  "successCriteria": [
    "不混四类信息",
    "不把假数据当医学证据",
    "保留不确定和真实求助边界"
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
  "prompt": "新情境：设备错误周一有周二无周三有，朋友截图说保证修复无来源，一般手册有版本但不含你的型号，远程支持申请未确认。写技术沟通摘要，保留事实来源型号与状态，不声称已修好。",
  "successCriteria": [
    "错误间歇非持续",
    "截图和手册适用分开",
    "支持申请待确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The error appeared Monday, was absent Tuesday and returned Wednesday, so the record is not continuous and the cause is unknown. The cropped guaranteed-fix post needs its original source. The versioned manual is general and doesn't cover my model. I'll ask support to explain the unfamiliar terms, relevant checks and next step. Remote support has been requested but not confirmed, and I won't describe the device as repaired before a verified result.",
  "minimumWords": 60,
  "maximumWords": 140
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上表回答：观察、网络宣称与诊断相同吗？有审阅日期的资料是否自动适用每个人？核对都不同。把四类信息各写一句限定，再备两个澄清问题。明天换设备案例迁移，检查是否保留间歇、来源与申请状态；健康练习不代替现实专业帮助，不传播假研究或假治疗结论，也不要求提交真实私人资料。"
}
```
