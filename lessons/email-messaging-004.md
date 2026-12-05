# 询问文件位置 · Ask Where a File Is

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-004",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "询问文件位置",
  "titleEnglish": "Ask Where a File Is",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "dialogue",
  "objectives": [
    "清楚询问文件夹和文件名",
    "复述位置并区分草稿与最终文件"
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
  "markdown": "虚构共享文件夹名称仅用于语言任务，不连接真实文档或提供计算机操作授权。"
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
      "id": "l",
      "name": "Luca"
    },
    {
      "id": "m",
      "name": "Maya"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "l",
      "english": "Hi Maya, where is the final lunch menu? I can only see a draft.",
      "chinese": "最终午餐菜单在哪？我只看到草稿。"
    },
    {
      "id": "turn-02",
      "roleId": "m",
      "english": "It's in the Events folder, inside Friday Lunch.",
      "chinese": "Events里的Friday Lunch文件夹。"
    },
    {
      "id": "turn-03",
      "roleId": "l",
      "english": "Thank you. What is the file called? There are two menus there.",
      "chinese": "谢谢，文件叫什么？里面有两个菜单。"
    },
    {
      "id": "turn-04",
      "roleId": "m",
      "english": "The file is called Menu Final. Please use that one, not Menu Draft.",
      "chinese": "叫Menu Final，用这份不是Menu Draft。"
    },
    {
      "id": "turn-05",
      "roleId": "l",
      "english": "So I need Events, then Friday Lunch, then Menu Final. Is that right?",
      "chinese": "所以Events、Friday Lunch、Menu Final，对吗？"
    },
    {
      "id": "turn-06",
      "roleId": "m",
      "english": "Yes, that's right. Please tell me if you still can't find it.",
      "chinese": "对，仍找不到就告诉我。"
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
  "explanation": "Where is…?问位置，What is it called?问名称；二者不能互相替代。inside说明文件夹层级，then依次复述路径。final与draft代表此题不同文件，名字要照对方给的准确说。Is that right?让对方核实，别只说找到了却拿错仍未确认的版本。",
  "examples": [
    {
      "english": "Where is the final menu?",
      "chinese": "最终菜单在哪里？"
    },
    {
      "english": "What is the file called?",
      "chinese": "文件叫什么？"
    },
    {
      "english": "Events, then Friday Lunch, then Menu Final. Is that right?",
      "chinese": "依次进入这三个位置，对吗？"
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
  "prompt": "应使用哪个文件？",
  "choices": [
    {
      "id": "option-1",
      "text": "Menu Final inside Friday Lunch"
    },
    {
      "id": "option-2",
      "text": "Menu Draft because it appears first"
    },
    {
      "id": "option-3",
      "text": "Any file with the word menu"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Maya明确给出最终文件名及所在层级，并排除草稿。文件显示先后或含同一个关键词不能代替对版本的确认，否则可能用错内容。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "What is the file called?在问什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Its name"
    },
    {
      "id": "option-2",
      "text": "The writer's lunch time"
    },
    {
      "id": "option-3",
      "text": "Whether the file is already approved by everyone"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "该问句询问文件叫什么，帮助在两份菜单中准确选中一份。没有询问午餐时间，也不能因此推出所有人的批准状态；范围要读清楚。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写给Maya的简短询问，先说明只看到草稿，再问最终菜单所在文件夹和准确文件名，请对方确认。不要自行创造一个新的文件名。",
  "successCriteria": [
    "说明只见草稿",
    "同时问位置名称",
    "请求明确确认"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Maya, I can only see a draft of the lunch menu. Could you tell me which folder has the final menu and what the file is called? Thank you.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "扮两人问答位置和名称，最后从记忆复述三层路径，请对方确认。",
  "successCriteria": [
    "位置与名称分开",
    "顺序正确",
    "草稿最终分清"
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
  "prompt": "新情境：你找不到周六课程的最终时间表，只见旧表。写给Iris的消息，问文件夹与名称，不复用午餐菜单路径也不声称已经拿到新表。",
  "successCriteria": [
    "课程时间表情境",
    "问夹名和文件名",
    "未找到状态诚实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Iris, I can only find the old timetable for Saturday's course. Where is the final timetable, and what is the file called? Please tell me the folder name too. Thanks.",
  "minimumWords": 25,
  "maximumWords": 55
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "闭书回答：where与what is it called分别问什么？Menu Draft和Menu Final是否可随便互换？核对位置与名称，不可。明天改找课程时间表，用自己的话说明只见旧版，准确问两个信息，再复述确认；不要把文件夹路径熟悉当成选中正确版本的证据。"
}
```
