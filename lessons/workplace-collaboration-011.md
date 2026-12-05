# 解释协作阻碍 · Explaining What Is Blocking Cooperation

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-011",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "解释协作阻碍",
  "titleEnglish": "Explaining What Is Blocking Cooperation",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "paged",
  "objectives": [
    "描述依赖信息缺口与具体影响",
    "提出可推进部分和有针对性的求助"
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
  "markdown": "虚构团队制作访客指南，不指向真实组织或工作记录。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A blocker is not a character judgement\n\nA team is preparing a visitor guide. Chen has finished the page layout, but cannot complete the transport section because the venue has not yet supplied the confirmed entrance route. A colleague calls the task 'late because the design team is slow'. Chen responds with a short factual update: the layout is ready, the route information is missing, and printing an unverified direction could mislead visitors. Chen can continue checking headings while waiting, but needs someone to contact the venue about the route and expected reply time. The message does not blame an individual or claim that every part of the project has stopped. It distinguishes completed work, a specific dependency and useful next action. If the route arrives later than expected, the team lead will need to review the printing plan rather than hide the missing detail inside a supposedly final guide.\n\n访客指南Chen已做版式，交通段缺场地确认入口路线不能完成。同事说设计慢，Chen事实说明布局就绪、缺路线、未核方向印出会误导；可继续查标题，需人联系场地问路线与回复时点。不责个人或说全停，分完成、依赖、行动；晚到需负责人复查印刷，而非假最终藏缺项。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "blocked by或waiting for说明依赖，because引具体原因而非slow等人格标签。can continue…while waiting说明还能推进部分，need someone to…给明确协助。unverified与final状态不同，expected reply time是获取信息的时点不等于成品完成。阻碍说明可按完成、缺口、影响、请求组织，让对方知道怎样帮忙而非只听一句“卡住了”。",
  "examples": [
    {
      "english": "The layout is ready, but the route is waiting for venue confirmation.",
      "chinese": "版式就绪，路线待场地确认。"
    },
    {
      "english": "I can check headings while we wait.",
      "chinese": "等时可核标题。"
    },
    {
      "english": "Could someone confirm when the route information will arrive?",
      "chinese": "能有人确认路线资料何时来吗？"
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
  "prompt": "什么具体阻碍交通段完成？",
  "choices": [
    {
      "id": "option-1",
      "text": "Missing confirmed entrance-route information"
    },
    {
      "id": "option-2",
      "text": "Every design task being unfinished"
    },
    {
      "id": "option-3",
      "text": "Chen refusing to identify any issue"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "布局已完成，缺的是场地确认入口路线，不是所有设计都没做。Chen也清楚指出缺口，不能把依赖外部信息简化成某组性格慢或不肯说问题。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "等待时仍可推进什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Checking headings"
    },
    {
      "id": "option-2",
      "text": "Printing guessed directions as final"
    },
    {
      "id": "option-3",
      "text": "Claiming the entire project is finished"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Chen可继续核标题，这是与路线缺口不冲突的工作。未核方向不能标最终直接印，也不能用部分完成冒充整体完成，阻碍与可并行部分需分开。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Chen写协作更新，包含布局完成、路线待确认及误导风险、可先查标题、求助联系场地问回复，晚到需复查印刷。不责人格、不夸大全停或全完。",
  "successCriteria": [
    "依赖事实具体",
    "影响与可推进部分",
    "针对求助与升级"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The layout is ready, but the transport section is waiting for the venue's confirmed entrance route. Printing a guessed direction could mislead visitors. I can check headings while we wait. Could someone contact the venue for the route and an expected reply time? If it arrives too late, we should ask the lead to review the printing plan rather than describe the guide as final.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "用一分钟说明一个虚构阻碍，分别说完成、缺口、影响和需要谁做什么。",
  "successCriteria": [
    "不用人格标签代原因",
    "可推进部分清楚",
    "求助可执行"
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
  "prompt": "新情境：社区课表版式已好，但讲师未确认一课房间，可先核其他课程名；要联系人问房间与回复时点，若晚需负责人复查发布。写事实更新，不套入口路线。",
  "successCriteria": [
    "版式与房间依赖分开",
    "其他名可核",
    "联系人与发布复查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The timetable layout is complete, but one class still needs its room confirmed by the instructor. I can check the other course names now. Could the contact person ask for the missing room and a reply time? If that information arrives after the planned release point, the coordinator should review publication rather than hide a placeholder inside a final timetable.",
  "minimumWords": 45,
  "maximumWords": 110
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看材料回答：一段缺路线是否全项目停了？说设计慢能替代依赖说明吗？核对不是、不能。把已做、缺口、影响、求助写四句，再去掉人格判断。明天换课表房间问题，指出可并行工作与需要负责人决定的部分；阻碍报告的价值在推动协作，不在让所有人接受一个模糊“卡住”标签。"
}
```
