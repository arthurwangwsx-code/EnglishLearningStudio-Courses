# 入住新公寓任务 · Moving-In Checklist

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-010",
  "revision": 2,
  "categoryId": "home-living",
  "title": "入住新公寓任务",
  "titleEnglish": "Moving-In Checklist",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "按清单安排入住当天任务",
    "发现缺项并提出具体核实问题"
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
  "markdown": "根据虚构交接清单规划入住日。清单帮助记录待确认事项，不代表法律或合同意见。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## Before the first night\n\nTheo collects the keys to his new flat at ten on Friday. The handover takes place in the building office. He needs to check that both keys work before the office closes at noon. The furniture delivery is booked for two to four in the afternoon, so someone must be at the flat then. Internet installation is not confirmed yet. Theo plans to photograph the rooms for his own condition record and ask the contact about anything unclear. He should keep those photos private rather than post them online.\n\nTheo周五十点在楼宇办公室领新公寓钥匙。办公室中午关门，须在此前检查两把钥匙能否使用。家具预约下午二至四点送达，需要有人在公寓。网络安装尚未确认。他计划拍房间照片作为自己的状况记录，有疑问就向联系人询问；这些照片应私人保存而不是发到网上。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/home-living-010.png",
  "alt": "周五入住清单：十点办公室领钥匙，中午前检查两把钥匙，十四至十六点公寓收家具，网络安装待确认，房间照片私人保存。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "计划表里的booked和arranged表示已经安排，unconfirmed表示还未确认，不要把所有行都理解为约好了。before noon是中午之前，between two and four是二至四点之间的时段。need to和must be at表达任务要求；用Could you confirm…?询问缺项。to do标记尚待完成，并不表示已经检查成功。",
  "examples": [
    {
      "english": "I need to check both keys before noon.",
      "chinese": "我需要中午前检查两把钥匙。"
    },
    {
      "english": "The delivery is booked for two to four.",
      "chinese": "送货预约在二至四点。"
    },
    {
      "english": "Could you confirm the internet appointment?",
      "chinese": "能确认网络安装预约吗？"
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
  "prompt": "为什么钥匙检查应安排在中午前？",
  "choices": [
    {
      "id": "option-1",
      "text": "The office closes at noon"
    },
    {
      "id": "option-2",
      "text": "The furniture arrives at noon"
    },
    {
      "id": "option-3",
      "text": "The internet appointment is at noon"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "办公室中午关闭，因此先检查钥匙，若有问题仍能联系现场人员。家具是二至四点，网络并未确认，不能拿这些信息作为中午期限的原因。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪一项需要询问确认？",
  "choices": [
    {
      "id": "option-1",
      "text": "The ten o'clock key collection"
    },
    {
      "id": "option-2",
      "text": "The internet installation"
    },
    {
      "id": "option-3",
      "text": "The booked furniture delivery window"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "清单明确标出Internet为Unconfirmed，需要询问安装预约。钥匙领取和家具送货已有安排，但未确认网络不意味着其他预约也一并取消。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Theo写入住日计划，按上午、下午顺序说明钥匙领取和检查、家具接收，再给联系人写一句关于网络安装的核实问题。不要把待办写成已经完成。",
  "successCriteria": [
    "十点领钥匙中午前检查",
    "二至四点在公寓",
    "询问未确认网络预约"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll collect the keys at the building office at ten and check both of them before noon. I'll be at the flat between two and four for the furniture delivery. Could you please confirm when the internet installation can take place?",
  "minimumWords": 35,
  "maximumWords": 70
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "看清单向帮忙的朋友介绍入住日，明确一项已预约、一项待办和一项未确认。",
  "successCriteria": [
    "三种状态区分准确",
    "时间顺序清楚",
    "不公开房间私人照片"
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
  "prompt": "新情境：社区展览周六九点领场地钥匙，十一点前测投影，展板一点至三点送达，音响借用未确认。写当天安排与核实问题，不要沿用住宅网络问题。",
  "successCriteria": [
    "九点钥匙十一点前投影",
    "一点至三点接展板",
    "询问音响安排"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "We'll collect the venue keys at nine on Saturday and test the projector before eleven. Someone needs to be there between one and three for the display boards. The speaker loan is still unconfirmed. Could you let us know whether speakers are available?",
  "minimumWords": 35,
  "maximumWords": 70
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上清单回答：哪一项预约尚未确认？家具送达时谁需要在场？核对网络安装未确认、需要有人在公寓。再解释To do为何不是“已经完成”。第二天为新场景列三个状态不同的事项，写清时间与负责人，并把一个未知项变成具体问题。检查你是否保留原有安排而没有擅自把所有任务都当成已完成；私人记录也不需要公开发布。"
}
```
