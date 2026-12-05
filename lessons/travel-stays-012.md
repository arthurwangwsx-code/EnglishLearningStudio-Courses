# 向前台解释房间问题 · Explaining a Room Problem

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "travel-stays-012",
  "revision": 2,
  "categoryId": "travel-stays",
  "title": "向前台解释房间问题",
  "titleEnglish": "Explaining a Room Problem",
  "targetLevel": "B1",
  "minutes": 15,
  "presentation": "dialogue",
  "objectives": [
    "具体说明房间问题和实际影响",
    "比较检查、等待与换房请求"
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
  "markdown": "虚构旅客Uma就窗帘无法遮光向前台沟通。不要求学习者自行拆修，也不讨论真实酒店法律责任。"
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
      "name": "Uma"
    },
    {
      "id": "b",
      "name": "Receptionist"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could someone check the curtain in room 314? It doesn't close fully, and the light outside is making it hard to sleep.",
      "chinese": "能检查314窗帘吗？关不严，外面光让我难睡。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry. Is the issue with one curtain or both? I want to describe it accurately to the team.",
      "chinese": "抱歉，是一边还是两边？我想准确转给团队。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "The curtain on the right stops halfway. I haven't tried taking anything apart. I'd prefer a solution tonight because I have an early start.",
      "chinese": "右边停半路，我没拆。明早早起，希望今晚有处理。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I can ask someone to inspect it in about twenty minutes. If it can't be resolved then, I can check whether another room is available.",
      "chinese": "可请人约二十分钟后检查；若当时无法解决，再查其他房。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Please confirm before anyone comes to the room. Also, could you let me know if the inspection time changes? I don't want to assume a different room is already arranged.",
      "chinese": "来房前请确认；检查时间变也请告知。我不想误以为已安排换房。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Of course. The inspection is the proposed next step; a room move remains an option to check, not a confirmed arrangement.",
      "chinese": "当然，检查是拟下一步，换房只是待查选项未确认。"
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
  "explanation": "房间问题按room number、observable issue、impact、preferred timing表达。stops halfway描述现象，不猜设备原因；hard to sleep说明影响。if it can't be resolved then引出条件备选，check whether a room is available不等于already arranged。before anyone comes确认到访，estimated inspection time是检查起始估计，不是问题必定解决的时间。",
  "examples": [
    {
      "english": "The curtain on the right stops halfway.",
      "chinese": "右侧窗帘停在半路。"
    },
    {
      "english": "I'd prefer a solution tonight because I have an early start.",
      "chinese": "明早早起，希望今晚处理。"
    },
    {
      "english": "Please confirm before anyone comes to the room.",
      "chinese": "来房间前请先确认。"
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
  "prompt": "具体哪处有问题？",
  "choices": [
    {
      "id": "option-1",
      "text": "The right curtain stops halfway"
    },
    {
      "id": "option-2",
      "text": "Both beds are missing"
    },
    {
      "id": "option-3",
      "text": "The room number is unknown"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Uma明确右侧窗帘停半路，房号314也清楚。问题描述不应扩展到床缺失或两边都坏，否则转达给团队的信息就失真。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "换房现在是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "A possible option requiring availability checks"
    },
    {
      "id": "option-2",
      "text": "Already confirmed for every guest"
    },
    {
      "id": "option-3",
      "text": "The guaranteed result of a twenty-minute wait"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "前台仅说若检查不能解决再查空房，尚未安排。二十分钟是拟检查等待，不保证修好或换房，时间与结果状态要分清。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Uma写前台记录，包含314右窗帘、遮光影响、今晚需求、约二十分钟检查需来前确认，换房仅待查备选。不要把检查请求写成修好承诺。",
  "successCriteria": [
    "问题位置影响",
    "检查时点与确认",
    "换房待查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Room 314's right curtain stops halfway, letting outside light in and making it hard to sleep. I have an early start, so I'd appreciate a response tonight. Please confirm the proposed inspection in about twenty minutes before anyone visits, and update me if the time changes. A different room is only an option to check if the problem cannot be resolved.",
  "minimumWords": 50,
  "maximumWords": 110
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "描述一项虚构房间问题，说明影响与需求，听前台方案后复述拟处理和备选。",
  "successCriteria": [
    "不提供拆修指导",
    "检查与解决不同",
    "到访前确认"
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
  "prompt": "新情境：共享工作室B桌台灯无法调整角度，影响阅读，你下午两点要用。管理员可十二点先查看，若不能处理再查替代桌位。写事实和条件安排，不说替代已留好。",
  "successCriteria": [
    "B桌灯角度影响阅读",
    "两点需求十二点检查",
    "替代桌待查"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "The lamp at desk B won't hold the angle I need for reading. I need the desk from two this afternoon. Please confirm the proposed check at noon and let me know if that time changes. If the issue cannot be resolved, could you check an alternative workspace? I understand that another desk has not yet been reserved.",
  "minimumWords": 45,
  "maximumWords": 105
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：约二十分钟检查是否保证二十分钟修好？换房是否已经安排？核对都没有保证。用现象而非原因描述右窗帘，再用if连接备选。明天换工作室设施问题，保留需求截止、到访确认和替代状态；清楚表达影响不等于自行诊断设备，也不把工作人员愿意查询当成结果已完成。"
}
```
