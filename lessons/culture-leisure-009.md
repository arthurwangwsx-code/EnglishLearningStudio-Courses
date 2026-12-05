# 听懂活动公告 · Listening for the Details in an Announcement

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "culture-leisure-009",
  "revision": 2,
  "categoryId": "culture-leisure",
  "title": "听懂活动公告",
  "titleEnglish": "Listening for the Details in an Announcement",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "paged",
  "objectives": [
    "提取活动公告的时间地点与参与条件",
    "区分已取消项目与仍保留项目"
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
  "markdown": "虚构社区公告提供完整文字，可朗读练习，不对应真实活动安排。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Saturday printmaking update\n\nHere is an announcement for Saturday's printmaking event. The venue has changed from Room A to Room C, but the start time is still two thirty. Please arrive ten minutes early to find a seat. Materials are provided for this workshop, and visitors may bring a notebook if they wish. The outdoor display afterwards has been cancelled because the organisers cannot use the garden. The indoor workshop is still going ahead. Please do not interpret the cancelled display as cancellation of the whole event. Anyone who wants to photograph another participant's work should ask that person first. The information desk can answer questions about the changed room.\n\n周六版画活动从A改C，仍两点半，提早十分钟找位。本课材料提供，本子自愿带。室外展示因花园不能用取消，但室内工作坊照常。取消展示不等于全活动取消；拍他人作品先问本人，房间问题可问咨询处。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "changed from A to C明确旧新地点，still说明某字段不变，going ahead表示继续举行。afterwards指之后的展示，cancelled只对应那项，不扩到整活动。materials are provided说明本课材料供应，不等于所有附带物都强制带。ten minutes early需相对开始点计算；ask that person first限定作品拍照许可来源。",
  "examples": [
    {
      "english": "The room changed, but the start time is still two thirty.",
      "chinese": "房间改但仍两点半开始。"
    },
    {
      "english": "The indoor workshop is going ahead.",
      "chinese": "室内工作坊照常。"
    },
    {
      "english": "Please arrive ten minutes early.",
      "chinese": "请早十分钟到。"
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
  "prompt": "按公告何时到场找位？",
  "choices": [
    {
      "id": "option-1",
      "text": "Two twenty"
    },
    {
      "id": "option-2",
      "text": "Two forty"
    },
    {
      "id": "option-3",
      "text": "Three thirty"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "两点半开始，提前十分钟就是两点二十。两点四十反而晚十分钟，三点半则将开始时间改一小时，计算应带事件方向。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "取消的是哪项？",
  "choices": [
    {
      "id": "option-1",
      "text": "The whole indoor workshop"
    },
    {
      "id": "option-2",
      "text": "Only the outdoor display afterwards"
    },
    {
      "id": "option-3",
      "text": "Every future printmaking activity"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "公告明确室外展示取消，室内仍举行。afterwards区分后续项目，不能把一部分取消扩大到整个活动或未来所有活动。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给朋友转述公告，含C室两点半、两点二十到、材料提供本子可选、只取消室外展示，拍作品先问本人。不用“全部取消”这种过度概括。",
  "successCriteria": [
    "新地点与到场时间",
    "取消范围",
    "可选物品与许可"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Saturday's workshop is now in Room C, still starting at two thirty, so arrive at two twenty. Materials are provided; a notebook is optional. Only the outdoor display afterwards is cancelled, while the indoor workshop goes ahead. Ask before photographing another person's work, and check at Information if the new room is unclear.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "朗读公告后不看文字复述四项信息，让同伴指出一个常见扩大误读。",
  "successCriteria": [
    "地点改时间不改",
    "提前时间正确",
    "取消只属一部分"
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
  "prompt": "新情境：周日写作课从大厅改B室，仍十点开始早十五分到，讨论后签书环节取消但课堂保留，笔自带、纸提供。写提醒，不沿用版画材料条件。",
  "successCriteria": [
    "B室十点九点四十五到",
    "只签书取消",
    "带笔纸提供"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Sunday's writing class has moved from the hall to Room B, with the same ten o'clock start. Please arrive at nine forty-five. The signing session afterwards is cancelled, but the class still goes ahead. Bring your own pen; paper is provided. A change to one part doesn't cancel the whole programme.",
  "minimumWords": 40,
  "maximumWords": 90
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看公告回答：房间改了时间是否也改？室外取消是否整场取消？核对时间不改、只取消后项。再把提前十分钟转换成两点二十。明天用写作课公告练习，分别圈旧新地点、不变项、取消范围和自带物；转述时保持信息边界，比只记住changed或cancelled一个词更准确。"
}
```
