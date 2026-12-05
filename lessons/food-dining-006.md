# 预订餐厅座位 · A Table for Four

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "food-dining-006",
  "revision": 2,
  "categoryId": "food-dining",
  "title": "预订餐厅座位",
  "titleEnglish": "A Table for Four",
  "targetLevel": "A2",
  "minutes": 12,
  "presentation": "dialogue",
  "objectives": [
    "预订餐位并回应替代时间",
    "确认人数、姓名与到店安排"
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
  "markdown": "Rina为四位朋友预订虚构餐厅。最终预约以双方确认内容为准，不把最初提出的时间当成成功预约。"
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
      "name": "Rina"
    },
    {
      "id": "b",
      "name": "Host"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "a",
      "english": "Hello, could I book a table for four this Saturday at seven?",
      "chinese": "你好，可以订本周六七点四人桌吗？"
    },
    {
      "id": "turn-02",
      "roleId": "b",
      "english": "I'm sorry, we're full at seven. We have a table at six thirty or eight fifteen.",
      "chinese": "抱歉，七点满了。六点半或八点十五有桌。"
    },
    {
      "id": "turn-03",
      "roleId": "a",
      "english": "Six thirty would be better. Is there a quieter area away from the speakers?",
      "chinese": "六点半更好。有远离音箱、安静一点的区域吗？"
    },
    {
      "id": "turn-04",
      "roleId": "b",
      "english": "I can note the request, but I can't promise a particular table. May I have your first name?",
      "chinese": "可以备注，但无法保证某张桌子。请问名字？"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "Rina. Please note the quieter-area request. What should we do if we're running late?",
      "chinese": "Rina。请备注安静区域。如果迟到该怎么做？"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Please call us. So, four people this Saturday at six thirty, under Rina. The location request is noted, not guaranteed.",
      "chinese": "请打电话。确认一下，本周六六点半四位，Rina名下。座位位置已备注，但不保证。"
    },
    {
      "id": "turn-07",
      "roleId": "a",
      "english": "That's clear. Thank you for confirming.",
      "chinese": "明白，谢谢确认。"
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
  "explanation": "book a table for four表示订四人桌，under Rina表示以Rina名字预约。would be better用于接受更合适的替代方案。note a request只是备注需求，not guaranteed说明无法保证，不能把偏好写成已确认条件。If we're running late询问迟到处理；最终应复述人数、日期、时间和姓名，另列尚未保证的要求。",
  "examples": [
    {
      "english": "Could I book a table for four?",
      "chinese": "可以订四人桌吗？"
    },
    {
      "english": "The booking is under Rina.",
      "chinese": "预约在Rina名下。"
    },
    {
      "english": "The request is noted, but not guaranteed.",
      "chinese": "需求已备注，但不保证。"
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
  "prompt": "最终确认的时间是什么？",
  "choices": [
    {
      "id": "option-1",
      "text": "Saturday at seven"
    },
    {
      "id": "option-2",
      "text": "Saturday at six thirty"
    },
    {
      "id": "option-3",
      "text": "Sunday at eight fifteen"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "七点已满，Rina选了六点半并得到复述确认。八点十五只是另一个选项，周日没有提及；预约信息要以最后一致的内容为准。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "较安静的区域是什么状态？",
  "choices": [
    {
      "id": "option-1",
      "text": "Requested but not guaranteed"
    },
    {
      "id": "option-2",
      "text": "Guaranteed by the host"
    },
    {
      "id": "option-3",
      "text": "Not mentioned by anyone"
    }
  ],
  "correctChoiceId": "option-1",
  "explanation": "接待员两次说会备注但不能保证具体桌位。它不是没提出，也不是确定承诺；转告朋友时应保留这个限制条件。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "给三位朋友发预约结果，说明周六六点半、四人、Rina名下、安静位置仅备注及迟到需打电话。不要继续使用原先七点的时间。",
  "successCriteria": [
    "最终时间人数姓名",
    "座位需求非保证",
    "迟到电话联系"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Our table for four is booked for this Saturday at six thirty, under Rina. I asked for a quieter area away from the speakers. The restaurant has noted that request but cannot guarantee it. If we're running late, we need to call them.",
  "minimumWords": 35,
  "maximumWords": 75
}
```

```els-block
{
  "id": "say-it",
  "type": "speaking",
  "page": 3,
  "required": true,
  "prompt": "演练订位：首选时间满了后选一个替代时间，提出一项偏好，并区分确认与备注。",
  "successCriteria": [
    "接受替代时间",
    "复述四项预约信息",
    "不夸大偏好承诺"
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
  "prompt": "新情境：你订社区手工课三人位，周日两点已满，改三点半，名字Kai。靠窗座位可备注但不保证，晚到需联系前台。写给同伴的确认，不沿用餐厅人数或日期。",
  "successCriteria": [
    "周日三点半三人Kai",
    "窗边仅请求",
    "晚到联络前台"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "I've booked three places for the craft class on Sunday at three thirty, under Kai. The two o'clock session was full. They have noted our request for seats near a window, but those seats are not guaranteed. Please contact reception if you expect to arrive late.",
  "minimumWords": 35,
  "maximumWords": 75
}
```

```els-block
{
  "id": "retrieval-review",
  "type": "text",
  "page": 4,
  "required": true,
  "markdown": "不看对话回答：七点为什么没有预约成功？安静区域是否保证？核对七点满位、只备注不保证。把“已经订到安静桌”改成准确转述。明天换课程预约场景，复述人数、时间、姓名与一项待定偏好；用两句话分别说明确认项和请求项，避免向朋友转告时把所有期待都升级成对方承诺。"
}
```
