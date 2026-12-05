# 完成线上例会任务 · An Online Meeting You Can Follow

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "meetings-discussions-010",
  "revision": 2,
  "categoryId": "meetings-discussions",
  "title": "完成线上例会任务",
  "titleEnglish": "An Online Meeting You Can Follow",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "在线会议中报告听音问题并恢复理解",
    "核对议程与会尾行动记录"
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
  "markdown": "虚构线上会议，不描述某平台现行功能。所有声音与连接情况是语言情境，不要求开启真实麦克风或摄像头。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A connection problem is an information gap\n\nA team has a twenty-five-minute online check-in. The plan is introductions at ten, stock updates at ten oh five, questions at ten fifteen and an action summary before ten twenty-five. During the stock update, Jo loses sound for a moment and misses the number of boxes available. Jo says so instead of pretending to have heard it. The chair repeats the number and puts it in the meeting notes, then asks Jo to confirm the meaning. If the connection drops again, Jo will use the agreed meeting thread to ask for the missing point. Before leaving, everyone checks their own actions in the summary; a poor connection is not treated as silent agreement to an unknown task.\n\n二十五分钟在线同步：十点介绍、零五库存、十五提问、二十五前行动摘要。Jo一度失声漏可用箱数，说明没听而非装懂。主持重复并记笔记，再请核含义；再断用同意会议串问缺点。结束前各核本人动作，不把差连接当对未知任务沉默同意。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/meetings-discussions-010.png",
  "alt": "线上例会表：十点介绍、零五可用箱库存、十五核问题、二十五前动作；漏音需说明并核数，断线用会议串补，非沉默同意。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "I lost sound、I missed the number说明信息缺口，不等于反对发言。Could you repeat and put it in the notes?请求声音与文字支持，available boxes要分清可用数与所有箱数。agreed thread是本会议约定替代渠道，不是任何平台通则。check my actions将恢复理解延伸到责任确认，不能把断线时没回应当作听清或接受任务。",
  "examples": [
    {
      "english": "I lost sound and missed the number of available boxes.",
      "chinese": "失声漏可用箱数。"
    },
    {
      "english": "Could you repeat it and add it to the notes?",
      "chinese": "能重说并记笔记吗？"
    },
    {
      "english": "Please confirm my action; I missed that part.",
      "chinese": "请核我动作，那段没听到。"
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
  "prompt": "Jo漏听库存数后应如何表达？",
  "choices": [
    {
      "id": "option-1",
      "text": "Say the gap and request repetition or notes"
    },
    {
      "id": "option-2",
      "text": "Pretend all numbers were heard"
    },
    {
      "id": "option-3",
      "text": "Accept every task without knowing it"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "材料明确说明漏音并请求重复、笔记和含义核对。假装听到或对未知任务同意会扩大信息错误，差连接不提供事实或责任确认。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "十点二十五前的最后重点是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Checking the action summary"
    },
    {
      "id": "option-2",
      "text": "Starting a new long topic"
    },
    {
      "id": "option-3",
      "text": "Assuming all silence is approval"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "本次计划会尾核行动摘要，每人确认自己的事。不是开启长新题，也不把沉默当批准，尤其有人连接差时应恢复清楚理解。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "用Jo身份写三句线上发言：说明失声漏可用箱数、请求重复及笔记、会尾核本人动作。可加再次断线用会议串，不能编具体库存数字或假装已接受任务。",
  "successCriteria": [
    "缺口具体",
    "请求支持与含义",
    "责任待核不捏数字"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I lost sound during the stock update and missed the number of available boxes. Could you repeat it, add it to the notes and check that I understand it correctly? Before we finish, please confirm my action too. If the connection drops again, I'll ask through our agreed meeting thread rather than guess.",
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
  "prompt": "模拟在线漏音，用一句报告、两种补信息方式和一句动作核对恢复参会。",
  "successCriteria": [
    "不归咎人格",
    "不填猜数",
    "替代渠道按约定"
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
  "prompt": "新情境：线上社区导览会漏听集合地点，不是箱数；请重复写会帖，末尾核是否由你带路，断线再问。写交流，不声称某具体软件必有某功能。",
  "successCriteria": [
    "集合地点缺口",
    "口头文字补信息",
    "带路任务先核"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I missed the meeting point when the sound cut out. Could you repeat the location and put it in our agreed notes? Before the call ends, could we check whether I am the person guiding the group? I don't want to infer a task from a part I couldn't hear. If needed, I'll follow up in the meeting thread.",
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
  "markdown": "合上表回答：漏音能否靠猜数字补齐？没回应能当未知任务已接受吗？核对都不能。练I missed…、Could you repeat…、Please confirm my action三步。明天换集合点情境，保留缺口对象与约定沟通方式；语言课无需实际开启设备，真实平台操作也以当前服务和本人权限为准。"
}
```
