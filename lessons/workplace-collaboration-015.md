# 协调跨团队工作任务 · Coordinating Across Team Boundaries

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "workplace-collaboration-015",
  "revision": 2,
  "categoryId": "workplace-collaboration",
  "title": "协调跨团队工作任务",
  "titleEnglish": "Coordinating Across Team Boundaries",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "illustrated",
  "objectives": [
    "协调不同团队的输入与输出依赖",
    "用共享摘要暴露未知并提出升级问题"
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
  "markdown": "虚构开放日的跨团队协作，数字与名称只属于课程，不使用真实来宾或组织记录。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## The invitation depends on more than good wording\n\nThree teams are preparing an open-day invitation. Operations must confirm room capacity, Communications writes the invitation, and Visitor Support answers access questions. The draft capacity is fifty, but Operations has not approved that figure. Communications can prepare the text with a clearly marked gap, but should not send fifty as a confirmed limit. Visitor Support also needs the final room choice before answering route questions. A coordinator proposes one shared summary: each team records its input, what is still unknown, the person who can answer and the next reply time. If the capacity remains unconfirmed before the planned sending point, the event lead must decide whether to delay or change the invitation scope. The goal is not to make one team speak for all the others. It is to make the dependencies visible, preserve each team's expertise and avoid different teams giving visitors incompatible details.\n\n开放日三组：运营核容量，传播写邀请，访客支持答通行。草稿50未经运营确认，传播可标缺口备文，不可当已定上限；支持还需最终房间才答路。协调人提共享摘要，列各输入、未知、能答人、下次回复。若发出节点仍未知，负责人决定延后或改范围，不让一组代全部答，避免给访客矛盾信息。"
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/workplace-collaboration-015.png",
  "alt": "跨组表：运营容量草稿50未确认；传播写邀请依赖容量；支持答通行依赖最终房间；关键输入未决时负责人定发送范围。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "depends on与needs…before…表达跨组依赖，draft figure与confirmed limit不同。speak for another team需慎重，不应越过专长替答。shared summary可用input、unknown、owner、reply time结构，if remains unconfirmed引升级条件。把问题交能回答的人，同时由有权限者决定发送取舍；协调不是把每个未知都自己猜掉。",
  "examples": [
    {
      "english": "The invitation depends on confirmed capacity.",
      "chinese": "邀请依赖确认容量。"
    },
    {
      "english": "Visitor Support needs the final room before answering route questions.",
      "chinese": "支持答路线前需最终房间。"
    },
    {
      "english": "If the input stays unconfirmed, the lead must review the sending scope.",
      "chinese": "若输入未确认，负责人复查发送范围。"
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
  "prompt": "传播组能否把草稿50写成已确认上限？",
  "choices": [
    {
      "id": "option-1",
      "text": "Yes, drafting automatically approves it"
    },
    {
      "id": "option-2",
      "text": "No, Operations still needs to confirm the figure"
    },
    {
      "id": "option-3",
      "text": "Only if no one records the uncertainty"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "50明确是草稿，未获负责组确认。传播可先起草但要标缺口，不能通过写进漂亮文案或不记录未知来制造真实容量结论。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "支持组答通行问题前缺什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The final room choice"
    },
    {
      "id": "option-2",
      "text": "Every visitor's private history"
    },
    {
      "id": "option-3",
      "text": "A replacement for all teams"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "路线与房间有关，最终房间未定就不该给固定通行说明。材料不要求全部私人信息，更不把支持组变成替所有团队决定的人。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替协调人写共享摘要，列运营确认容量、传播可标缺口备稿、支持待房间、每项能答人与回复时点待填，若发前未决由负责人选择，不把50当事实。",
  "successCriteria": [
    "三组依赖准确",
    "草稿与确认分开",
    "升级问题与负责人"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Operations needs to confirm capacity; fifty is still a draft figure. Communications can prepare the invitation with the gap clearly marked, but must not send that figure as a confirmed limit. Visitor Support needs the final room to answer route questions. Let's record each missing input, its answering owner and next reply time in one summary. If key details remain unresolved at the sending point, the event lead should decide whether to delay or narrow the invitation.",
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
  "prompt": "看表主持跨组确认，分别问输入、未知、能答人、回复时点，再复述需要负责人决定的条件。",
  "successCriteria": [
    "不替专门组编答案",
    "共享信息一致",
    "提前暴露依赖"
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
  "prompt": "新情境：社区课程册由场地组核房间、教学组核人数、编辑组排版；草稿人数30未定，支持需房间才给路线。写协调摘要与发送前未决的升级，不机械沿用开放日50。",
  "successCriteria": [
    "各输入不同负责人",
    "30草稿非确定",
    "路线依赖与发送升级"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The venue team must confirm rooms and the teaching team must confirm group size; thirty remains a draft number. Editors can lay out the booklet with those gaps visible, while support waits for room details before giving directions. We'll record the answering person and next reply for each input. If the key facts are still missing before sending, the coordinator should ask the responsible lead to review timing or scope rather than invent a complete version.",
  "minimumWords": 60,
  "maximumWords": 135
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "合上表回答：文案写得好是否使容量自动确认？支持答路线为何依赖房间？核对不能、通行与位置有关。为三组各写输入与缺口，再选一个需负责人决定的问题。明天换课程册场景，保留不同专长和统一信息；跨组协调的目标是使依赖可处理，不是让每个人对所有事作同样但未经核实的承诺。"
}
```
