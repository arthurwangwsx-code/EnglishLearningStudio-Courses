# 协商住宿补偿 · When an Offered Alternative Does Not Match

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-017",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "协商住宿补偿",
  "titleEnglish": "When an Offered Alternative Does Not Match",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "说明住宿替代方案与核心需求差距",
    "分别协商即时安排和费用复核"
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
  "markdown": "完全虚构住宿服务沟通，不作现实赔偿权利、退款比例或法律责任判断。"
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
      "id": "a",
      "name": "Ari"
    },
    {
      "id": "b",
      "name": "Manager"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Our confirmation specified a room with a separate workspace, but the room provided has only a narrow shelf. I need a surface for a scheduled video call tomorrow morning.",
      "chinese": "确认写独立工作区，但实际只有窄搁板，明早视频会需桌面。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry the room doesn't match that detail. We can offer a later check-out on the final day while we investigate.",
      "chinese": "抱歉与该细节不符，调查时可提供最后一天晚退。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Thank you, but a later departure won't provide a workspace for tomorrow's call. Could we first discuss a suitable place to work, then separately review the price difference or other response?",
      "chinese": "谢谢，但晚退解决不了明早工作区。能先谈合适地点，再另复核价差或其他处理吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "There may be a small meeting room available from eight to ten. I need to confirm availability and whether it meets your call requirements before promising it.",
      "chinese": "八至十点或有小会议室，我先确认可用和是否匹配通话需求，不能先保证。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please check that, including privacy and any charge. For the room issue itself, could you record the mismatch and tell us when the service review will respond?",
      "chinese": "请核包括私密与费用。房间问题本身请记差异并告知复核何时回复。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. We'll distinguish the temporary workspace proposal from the pending review, and wait for your agreement before confirming another service.",
      "chinese": "会区分临时工作区提议与待复核，并等同意再确认其他服务。"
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
  "explanation": "回应补救可先感谢，再用won't address说明与核心需求的差距。specified引用预订文字，doesn't match限定具体不符项。first…then separately…将即时用途与费用复核分开。there may be表示可能，privacy and any charge是关键待问条件。接受一种临时安排不应在语言上自动写成全部争议已解决，除非双方确实这样确认。",
  "examples": [
    {
      "english": "A later check-out won't address tomorrow's workspace need.",
      "chinese": "晚退房不能解决明早工作区需求。"
    },
    {
      "english": "Could we discuss a practical alternative first?",
      "chinese": "能先讨论实际替代吗？"
    },
    {
      "english": "Please keep the temporary proposal separate from the pending review.",
      "chinese": "请区分临时提议和待复核事项。"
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
  "prompt": "为什么晚退房不回应核心需要？",
  "choices": [
    {
      "id": "option-1",
      "text": "The need is a workspace for a call tomorrow morning"
    },
    {
      "id": "option-2",
      "text": "Ari requested to stay all month"
    },
    {
      "id": "option-3",
      "text": "The meeting room is already guaranteed"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "问题是明早通话桌面，最后一天晚退没有提供这个功能。材料没说加住一月，会议室也只是可能，需要进一步核实隐私、时间与费用。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "会议室方案目前缺什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Availability, suitability and any charge confirmation"
    },
    {
      "id": "option-2",
      "text": "Only a declaration that the whole issue is resolved"
    },
    {
      "id": "option-3",
      "text": "An invented refund percentage"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "经理要查是否可用和适合，Ari补问隐私及费用。不能把可能方案当成全部解决，也不应编造本题未给的赔偿比例。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Ari写协商消息，引用独立工作区与窄搁板差异，说明明早通话目的，礼貌解释晚退无助，询问八至十会议室条件，并要求房间差异另记复核与回复时间。",
  "successCriteria": [
    "需求与差异清楚",
    "临时方案具体核实",
    "复核独立且未完成"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The confirmation specified a separate workspace, but the room has only a narrow shelf. A late check-out would not provide the surface needed for tomorrow morning's call. Please check the proposed eight-to-ten meeting room, including availability, privacy and any charge, before we agree. Separately, please record the room mismatch and confirm when the service review will respond. A temporary workspace proposal should not be described as a completed resolution of every issue.",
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
  "prompt": "演练回应一个不匹配的补救，先表达感谢再说明核心用途，提出合适替代的核实问题。",
  "successCriteria": [
    "不只情绪化拒绝",
    "条件具体",
    "临时安排与复核分开"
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
  "prompt": "新情境：租用展位写独立演示桌，实际共用窄台；主办方提免费延长闭馆后时间，但你需上午向访客演示。写回应，先查上午替代桌、费用和空间，再另问服务复核，不宣称法律赔偿。",
  "successCriteria": [
    "延长时间不解决上午需求",
    "替代桌可用空间费用",
    "独立复核及回复"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thank you for offering extra time after closing, but our need is a demonstration surface while visitors are present in the morning. The booking specified a separate table, whereas the space provided is a shared narrow counter. Could you check a suitable morning table, including space and any charge, before we agree? Please also record the mismatch separately and confirm when the service review will respond.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：晚退房为什么不等于工作区？有临时会议室提议是否表示房间复核完成？核对功能不匹配、提议与结果不同。写一句礼貌感谢加具体限制，再列临时方案三项核实条件。明天换展位演示情境，围绕真实用途比较补救，不用一个无关优惠替代核心需求，也不把本故事当真实赔偿规则。"
}
```
