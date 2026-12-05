# 完成简短工作消息任务 · Send One Useful Work Message

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "email-messaging-005",
  "revision": 2,
  "categoryId": "email-messaging",
  "title": "完成简短工作消息任务",
  "titleEnglish": "Send One Useful Work Message",
  "targetLevel": "A1",
  "minutes": 10,
  "presentation": "paged",
  "objectives": [
    "将对象事情行动时间写成一条可用消息",
    "在简短任务中确认已知和未知"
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
  "markdown": "虚构接待工作消息综合任务，要求信息完整而非长篇客套。"
}
```

```els-block
{
  "id": "lesson-input",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "## A small message that answers the right questions\n\nHi Dan,\nThe visitor badges are ready. They are in the blue box at reception, not in the meeting room. Please collect ten badges before two today. I am still checking the room list, so this message does not confirm the visitors' rooms. I will send that list by four.\nThanks,\nElla\n\nDan，访客名牌好了，在前台蓝盒而非会议室。请今天两点前取十个。房间表仍在核，这条不确认访客房间，四点前另发。谢谢，Ella。"
}
```

```els-block
{
  "id": "language-focus",
  "type": "grammar",
  "page": 2,
  "required": true,
  "explanation": "简短工作消息可包含what、where、action、when四要素，不必写成很多孤立单词。before two要求两点以前取，by four是发房表的最晚时间。still checking解释未知状态，so连接为什么本条不能确认房间。清楚的限制能避免收件人把已好名牌与未好房表混成一件已完成事。",
  "examples": [
    {
      "english": "Please collect ten badges before two today.",
      "chinese": "请今天两点前取十个名牌。"
    },
    {
      "english": "They are in the blue box at reception.",
      "chinese": "在前台蓝盒里。"
    },
    {
      "english": "I'm still checking the room list.",
      "chinese": "我仍在核房间表。"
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
  "prompt": "Dan需要做什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Collect ten badges at reception before two"
    },
    {
      "id": "option-2",
      "text": "Wait until four to collect room keys"
    },
    {
      "id": "option-3",
      "text": "Collect all badges from the meeting room"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "正文给十个名牌、前台蓝盒、两点前三个限制。四点是Ella发房间表时间，会议室被明确排除，也没有要求领取全部或房钥匙。",
  "skill": "reading"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "什么仍未确认？",
  "choices": [
    {
      "id": "option-1",
      "text": "The visitors' rooms"
    },
    {
      "id": "option-2",
      "text": "Whether the badges are ready"
    },
    {
      "id": "option-3",
      "text": "Whether there is a blue box at reception"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "Ella说房间表仍检查，本条不确认房间；名牌已准备好及蓝盒位置是已知事实。不能把两条工作的不同进度合成同一状态。",
  "skill": "reading"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "以Dan回复，确认会在今天两点前去前台蓝盒取十个名牌，并说明理解房间表尚未确认、等四点前另发。不要说已经取走或已经确认房间。",
  "successCriteria": [
    "十个前台两点前",
    "房表待定",
    "计划不是已做"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Ella, thanks for the update. I'll collect ten badges from the blue box at reception before two today. I understand the rooms aren't confirmed yet and will wait for your list by four. Dan.",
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
  "prompt": "把消息改口头交接，伙伴分别追问地点、数量、房表是否好，逐项回答。",
  "successCriteria": [
    "四要素齐",
    "时点不混",
    "未知不乱补"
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
  "prompt": "新情境：你Jo通知Lee，六本讲义已在教室门口绿袋，请明早九点前拿；座位安排未定，明天中午前另发。写完整短消息，不照搬名牌数量地点。",
  "successCriteria": [
    "六本绿袋门口",
    "九点前领取",
    "座位中午前另发"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Hi Lee, six workbooks are ready in the green bag by the classroom door. Please collect them before nine tomorrow morning. The seating plan isn't confirmed yet; I'll send it by noon tomorrow. Thanks, Jo.",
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
  "markdown": "闭书回答：领取与发房表分别何时？名牌好了是否代表房间定了？核对两点前与四点前，不代表。用六本讲义的新情境再写四要素，补一句尚未确定的座位状态。明天重读时检查每个时间究竟修饰哪个动作，消息短也要让对方能正确执行而不是猜。再说明打算领取与已经取走的区别。"
}
```
