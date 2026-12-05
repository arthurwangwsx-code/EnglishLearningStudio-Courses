# 完成生活信息听辨 · Listen, Follow a Short Route and Confirm the Meeting

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-010",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "完成生活信息听辨",
  "titleEnglish": "Listen, Follow a Short Route and Confirm the Meeting",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "illustrated",
  "objectives": [
    "从生活说明听取地点路线时间信息",
    "用地图和整体复述核对所听内容"
  ],
  "skills": [
    "grammar",
    "vocabulary",
    "writing",
    "speaking",
    "pronunciation",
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
  "markdown": "虚构场地图只供听读，非真实导航。先不看图听一遍记路线，再看图核；三分钟加两分钟是本例给定时长，不是现实步行保证。"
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
      "name": "Host — Noor"
    },
    {
      "id": "v",
      "name": "Visitor — Eli"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "h",
      "english": "Please arrive at Gate B at ten ten. From the gate, walk east to the help desk; that part takes three minutes in our practice map. Then go north to Room C, another two minutes.",
      "chinese": "十点十分B门，向东服务台三分钟，再北C室两分钟。"
    },
    {
      "id": "turn-02",
      "roleId": "v",
      "english": "So I go from Gate B to the help desk, then north to Room C. Does the meeting start at ten fifteen?",
      "chinese": "门到台北到C，会议十点十五？"
    },
    {
      "id": "turn-03",
      "roleId": "h",
      "english": "No, ten fifteen is your expected arrival after the five-minute walk. The meeting starts at ten twenty, leaving five minutes before it begins.",
      "chinese": "十五是走五分钟后到，会议二十，留五分钟。"
    },
    {
      "id": "turn-04",
      "roleId": "v",
      "english": "Thanks. Could you confirm the gate letter? I heard B, not D.",
      "chinese": "门字母B非D？"
    },
    {
      "id": "turn-05",
      "roleId": "h",
      "english": "B is correct. Keep the gate arrival, room arrival and meeting start as three different points in your notes.",
      "chinese": "对，门到房到开会三时点分开。"
    },
    {
      "id": "turn-06",
      "roleId": "v",
      "english": "I'll arrive at Gate B at ten ten, walk east to the desk and north to Room C, arrive around ten fifteen and be ready for the ten twenty meeting.",
      "chinese": "十点十B门东台北C约十五到备二十会。"
    }
  ]
}
```

```els-block
{
  "id": "scene-visual",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": "assets/diagrams/pronunciation-listening-010.png",
  "alt": "虚构路线北朝上：十点十B门向东三分钟服务台，再北两分钟C室约十点十五，会议十点二十，留五分钟；非真实导航。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "arrive at the gate与meeting starts是不同事件，east then north给路线顺序，another two minutes加前段三共五。expected arrival around ten fifteen是按本例时长算而非真实保证。复述门、两段方向、到房、开会分别核，可避免把路到时当开会时。地图帮助验证听到关系，不应先看答案后称已独立听对。",
  "examples": [
    {
      "english": "Walk east to the help desk, then north to Room C.",
      "chinese": "东到台再北到C。"
    },
    {
      "english": "The walk takes five minutes in this practice map.",
      "chinese": "本图给定步行五分钟。"
    },
    {
      "english": "Room arrival is ten fifteen; the meeting starts at ten twenty.",
      "chinese": "房到十五会二十。"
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
  "prompt": "十点十五代表什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The meeting start"
    },
    {
      "id": "option-2",
      "text": "Expected room arrival after the given walk"
    },
    {
      "id": "option-3",
      "text": "A ticket price"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "B门十点十加三再二分钟，约十五到房；会议二十，二者差五。Eli最初误会已被纠正，最终确认要用最新消息而非保留第一次猜测。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "从帮助台去C室走哪个方向？",
  "choices": [
    {
      "id": "option-1",
      "text": "South"
    },
    {
      "id": "option-2",
      "text": "East again"
    },
    {
      "id": "option-3",
      "text": "North"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "对话与北朝上示意图一致，首段东到台，第二段北到C。路线听辨应保分段顺序，不能因最先听到east就把每一段都当同方向。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给同伴写完整见面确认，B门十点十分、东三分钟台再北二C、约十五到、二十会。说明按练习图给时，不把预计到房和开会混同。",
  "successCriteria": [
    "字母路线顺序",
    "三加二五分钟",
    "三个时点分开"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'll reach Gate B at ten ten, walk east to the help desk for the given three minutes, then north to Room C for another two. That gives an expected room arrival around ten fifteen in the practice map. The meeting starts at ten twenty, not ten fifteen, so the notes should keep gate arrival, room arrival and start time separate.",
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
  "prompt": "先只听复述路线时间，再看图核方向并录确认；伙伴按录音画简图与填时点，找是否把门房开会混成一个。",
  "successCriteria": [
    "听后图核分阶段",
    "方向可画出",
    "时间关系可计算"
  ],
  "referenceTurnIds": [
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
  "prompt": "新情境：虚构D门下午一点到，向西四分钟到信息台，再北三分钟A室，约一点零七到，会议一点十五。写确认并说明七分钟路线，不能把原东三北二照抄。",
  "successCriteria": [
    "D西四北三A",
    "13:07到13:15会",
    "练习时间非真实保证"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the new practice route, I'll arrive at Gate D at one, walk west for four minutes to the information desk and north for three more to Room A. The given walk totals seven minutes, so expected arrival is one oh seven. The meeting begins at one fifteen. I'll keep those events separate rather than reuse the earlier map's directions and times.",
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
  "markdown": "关图回答：门到、房到、会开是同一时点吗？第二段为何不是继续东？核对三事件不同，说明和北向图指北。明天用D门西四北三的新路线先听再画再读回，按给定七分钟算到时。生活听辨要把方向、字母、数字连成可执行关系，而不是只收集孤立关键词后凭熟悉地图猜。"
}
```
