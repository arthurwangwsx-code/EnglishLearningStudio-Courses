# 礼貌处理邻里矛盾 · Repairing a Neighbourly Conversation

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "home-living-017",
  "revision": 2,
  "categoryId": "home-living",
  "title": "礼貌处理邻里矛盾",
  "titleEnglish": "Repairing a Neighbourly Conversation",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "在误会后承认沟通方式的问题",
    "同时表达理解与可执行边界"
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
  "markdown": "Dev与邻居Luca此前因走廊物品发生不愉快交流，现在重新沟通。场景是普通邻里协商，不判断物业或法律权利。"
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
      "name": "Dev"
    },
    {
      "id": "b",
      "name": "Luca"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Could we start again about the boxes outside your door? My message yesterday sounded sharper than I intended, and I'm sorry about that.",
      "chinese": "关于你门外的箱子，我们可以重新聊聊吗？昨天的消息比我本意更生硬，为此抱歉。"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I thought you were saying I wasn't welcome here. My brother dropped the boxes off while I was at work.",
      "chinese": "我以为你是说不欢迎我住这里。是我上班时哥哥把箱子送来的。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "I wasn't questioning whether you belong here. My concern was that I couldn't get my shopping trolley past without moving them. I should have described that more clearly.",
      "chinese": "我不是质疑你是否属于这里。我担心的是不挪箱子就推不过购物车。我本应说清楚。"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I understand. I can't take them all inside right now, but I can move them to my storage area by seven this evening.",
      "chinese": "明白。现在没法全搬进屋，但今晚七点前能移到我的储物区。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "That would help. Until then, could we leave enough room for people to pass, rather than put them beside the opposite door?",
      "chinese": "会有帮助。在那之前能留出通行空间，而不是放到对面门旁吗？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Yes. I'll move the smaller ones now. If another delivery is coming, I'll arrange somewhere inside for it first.",
      "chinese": "可以。我现在先移小箱子。下次送货前先安排室内存放处。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "Thank you. I'll check with you directly if a similar problem comes up instead of making assumptions in a group message.",
      "chinese": "谢谢。以后有类似问题我会直接问你，不在群消息中自行猜测。"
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
  "explanation": "修复沟通可以先为表达方式负责，再澄清具体关注。I'm sorry about how my message sounded承认措辞问题，不必放弃合理需求。My concern was…把人格或归属争执拉回实际影响。Until then…安排临时措施，by seven设截止时间；before another delivery提出预防。理解对方原因与同意继续堵住通道并非一回事，双方都需说清可执行下一步。",
  "examples": [
    {
      "english": "My message sounded sharper than I intended.",
      "chinese": "我的消息比我本意更生硬。"
    },
    {
      "english": "My concern was the space to get past.",
      "chinese": "我关注的是能否通过的空间。"
    },
    {
      "english": "Until then, could we keep a clear route?",
      "chinese": "在那之前，我们能留出通路吗？"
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
  "prompt": "Dev道歉的具体对象是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "The unnecessarily sharp message"
    },
    {
      "id": "option-2",
      "text": "Having any need to pass through"
    },
    {
      "id": "option-3",
      "text": "Luca's brother sending a delivery"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Dev为消息比本意生硬而道歉，同时保留通行需求。道歉不是承认自己不该通过，也不是代替对方为哥哥送货负责，责任对象要准确。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "哪项体现临时措施与最终安排的区别？",
  "choices": [
    {
      "id": "option-1",
      "text": "Leave everything until next month"
    },
    {
      "id": "option-2",
      "text": "Move smaller boxes now and all boxes by seven"
    },
    {
      "id": "option-3",
      "text": "Move boxes to the opposite door permanently"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "Luca先移小箱子留出空间，再于七点前移入储物区，分别解决眼前影响和最终存放。放到对面门旁只是转移问题，并未得到同意。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "替Dev写谈话后的确认，承认昨天语气问题，说明实际通行需要，概括立即留出空间与七点前移走的安排，并说明今后先直接联系，不把Luca描写成故意排挤他人。",
  "successCriteria": [
    "道歉与需求并存",
    "临时及最终措施明确",
    "避免动机猜测"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Thanks for talking this through. I'm sorry my earlier message sounded unwelcoming; I should have explained the difficulty getting my trolley past. We agreed to clear enough space now and move the remaining boxes to your storage area by seven. If a similar issue comes up, I'll contact you directly first so we can understand the situation and agree on a practical response.",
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
  "prompt": "演练一次修复误会的交流：承认自己的表达问题、重新描述影响、确认眼前和之后的两步安排。",
  "successCriteria": [
    "道歉具体不泛化",
    "需求仍清楚",
    "对方能复述两个行动"
  ],
  "referenceTurnIds": [
    "turn-06",
    "turn-07"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：你曾在群里指责同事霸占打印桌，后来得知是待领资料。桌面仍需留出工作空间。同事能立刻整理一半，四点前全部归档。写修复消息并约定以后直接核实。",
  "successCriteria": [
    "承认公开猜测不妥",
    "保留共享桌面需求",
    "立即和四点两步及直接核实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I'm sorry I described the papers as you taking over the desk before asking what they were for. I understand they are waiting to be collected, though we still need space to work. Thank you for offering to clear half the desk now and file everything by four. Next time, I'll check with you directly before posting an assumption in the group.",
  "minimumWords": 50,
  "maximumWords": 115
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "先回答：承认语气生硬是否等于放弃通行需求？临时移小箱子能否替代七点前全部移走？核对两者均不能混同。写出道歉、影响、临时措施、最终安排四个短语，再组织成自然消息。明天换成共享设备误会，检查是否仍在猜测动机；把“你就是故意的”改成可核实事实，再保留清楚可执行的空间或时间边界。"
}
```
