# 理解实时出行通知 · Reading the Latest Travel Notice

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "city-transport-018",
  "revision": 2,
  "categoryId": "city-transport",
  "title": "理解实时出行通知",
  "titleEnglish": "Reading the Latest Travel Notice",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "paged",
  "objectives": [
    "按发布时间识别更新范围",
    "区分取消旧信息与新增未知项"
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
  "markdown": "比较虚构服务两则时间戳通知。任务是阅读版本变化，不提供任何真实运行状态。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## What changed at fourteen twenty?\n\nAt fourteen oh five, a fictional station notice says the fifteen-hundred service to Eastbridge is expected to leave from Platform One, with a possible ten-minute delay. At fourteen twenty, a new notice for the same service says, 'Platform changed to Three. Departure time remains under review. Please check again before boarding.' The later message replaces the platform information, but it does not confirm a new departure time or say the service is cancelled. Sam compares the service identity and timestamps before updating a friend. He writes that Platform Three is the latest stated platform as of fourteen twenty, while departure is still uncertain. He avoids combining Platform One from the earlier notice with a made-up fifteen-ten departure from the old possible delay. If a further update appears, he will check its service reference and time before treating it as relevant. The word 'latest' in his message is tied to a stated timestamp, rather than presented as a permanent fact.\n\n14:05虚构通知：15:00往Eastbridge预计一号台，可能延十分钟。14:20同班新通知改三号台，出发时间仍复核，上车前再查。后者替换站台但没确认新时刻或取消。Sam核同班与时间戳后说截至14:20最新三号台、出发未知，不把旧一号台与猜出的15:10混合。后续更新还要查车次与时间，“最新”限定时间点。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "as of fourteen twenty限定信息时点，supersedes表示后文替换某项旧信息，但不代表所有字段都有新值。remains under review表示仍待定，不等于取消。possible delay不能直接改写成confirmed departure。核实通知先看service identity再看timestamp，最后按字段对比；对朋友说明哪些变了、哪些仍未知，避免拼接不同时点的碎片。",
  "examples": [
    {
      "english": "As of fourteen twenty, the stated platform is Three.",
      "chinese": "截至十四点二十，通知站台为三号。"
    },
    {
      "english": "The later notice replaces the platform information only.",
      "chinese": "后通知只替换了站台信息。"
    },
    {
      "english": "The departure time remains under review.",
      "chinese": "出发时间仍待复核。"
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
  "prompt": "截至14:20最新通知明确改变了什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Platform from One to Three"
    },
    {
      "id": "option-2",
      "text": "Departure definitely to fifteen ten"
    },
    {
      "id": "option-3",
      "text": "Cancellation of the entire service"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "新通知直接改三号站台，时间仍复核，没说取消。不能从旧的可能十分钟延误推算出已确认15:10，更不能把待定当取消。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Sam为何核对service identity？",
  "choices": [
    {
      "id": "option-1",
      "text": "Any newer notice applies to every train"
    },
    {
      "id": "option-2",
      "text": "To ensure the update refers to the same service"
    },
    {
      "id": "option-3",
      "text": "Timestamps replace the need to know the route"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "较新消息也可能属于别班，需先确认同一服务再判断更新。时间戳只说明发布顺序，不能取代车次目的地等身份信息。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给朋友写当前更新，说明同一15:00 Eastbridge班，截至14:20三号站台、出发仍未知、旧可能延误不当确认，上车前继续查。不要虚构新时刻或取消。",
  "successCriteria": [
    "服务身份和时点",
    "站台变更与时间待定",
    "后续核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the fifteen-hundred Eastbridge service, the latest notice as of fourteen twenty changes the platform from One to Three. Departure time is still under review. The earlier possible ten-minute delay does not confirm a fifteen-ten departure, and the service has not been described as cancelled. Please check for a further update before boarding, making sure it refers to this same service.",
  "minimumWords": 55,
  "maximumWords": 125
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "比较两条合成通知，按身份、时间戳、已变字段、仍未知字段四步解释。",
  "successCriteria": [
    "不拼接旧新矛盾信息",
    "可能与确认分开",
    "最新有时点限定"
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
  "prompt": "新情境：10:05展览通知活动X在A室可能晚十分钟，10:20改B室、开始仍待定。写给团队更新，不把其他活动Y新消息当X信息，也不把可能延误变成新确认时间。",
  "successCriteria": [
    "X身份与10:20",
    "B室已变开始未知",
    "Y不混入及继续查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "As of ten twenty, the update for activity X changes the room from A to B, but the start time is still under review. The earlier possible ten-minute delay does not establish a confirmed new start. Please check that any further notice names X rather than activity Y before using it to update the team. We'll keep the time marked as unconfirmed until a relevant notice states it.",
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
  "markdown": "合上通知回答：14:20是否确认15:10发车？较新但不同车次的通知能更新本班吗？核对均不能。画旧新两列，只把明确变化的站台替换，时间标待定。明天换活动房间通知，练习as of加时点，再说明继续核实的字段；“最新”只在特定身份和查看时刻成立，不应变成永久保证或混合消息的借口。"
}
```
