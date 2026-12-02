# 约定回复时间 · Agreeing a reply deadline

```els-meta
{"schemaVersion":1,"minRendererVersion":2,"id":"email-messaging-008","revision":1,"categoryId":"email-messaging","title":"约定回复时间","titleEnglish":"Agreeing a reply deadline","targetLevel":"A2","minutes":10,"presentation":"paged","objectives":["区分活动时间与回复截止时间。","写一封简短回复，确认安排并核对细节。"],"skills":["reading","grammar","writing"],"status":"draft","rights":"original"}
```

```els-block
{"id":"goal","type":"text","page":1,"required":true,"markdown":"## 本课目标\n读懂一封安排变更邮件，找出活动时间与回复期限，再写一封清楚、礼貌的确认邮件。完成后，你会把自己的回复加入复习，在新的一轮中再次表达。"}
```

```els-block
{"id":"notice","type":"text","page":1,"required":true,"markdown":"## A message from Alex\nHi Sam,\n\nOur planning workshop has moved from Tuesday to Friday. It starts at ten in Room B. Please let me know by Wednesday if you can attend.\n\nThanks,\nAlex\n\n**读前想一想：** 邮件里有三个星期名称，它们分别表示什么？"}
```

```els-block
{"id":"reply-day","type":"choice","page":2,"required":true,"skill":"reading","prompt":"By which day should Sam reply?","choices":[{"id":"wednesday","text":"Wednesday"},{"id":"friday","text":"Friday"},{"id":"tuesday","text":"Tuesday"}],"correctChoiceId":"wednesday","explanation":"Please let me know by Wednesday 表示最晚在星期三回复。Friday 是新的活动日期，Tuesday 是原来的活动日期。"}
```

```els-block
{"id":"deadline-language","type":"grammar","page":2,"required":true,"explanation":"**by + 时间**表示不晚于该时间；**on + 星期**说明事情发生在哪一天；**at + 钟点**说明具体时刻。回复截止时间与活动时间可以不同。","examples":[{"english":"Please reply by Wednesday.","chinese":"请最晚在星期三回复。"},{"english":"The workshop is on Friday at ten.","chinese":"工作坊在星期五十点举行。"}]}
```

```els-block
{"id":"time-preposition","type":"choice","page":3,"required":true,"skill":"grammar","prompt":"Complete the sentence: The workshop starts ___ ten on Friday.","choices":[{"id":"at","text":"at"},{"id":"by","text":"by"},{"id":"on","text":"on"}],"correctChoiceId":"at","explanation":"具体开始时刻用 at ten。by ten 表示不晚于十点，不能表达本题给定的开始时刻；on 用于星期或日期。"}
```

```els-block
{"id":"write-reply","type":"writing","page":3,"required":true,"prompt":"Reply to Alex in English. Confirm that you can attend on the new day, and check the room and start time.","successCriteria":["Use a greeting and confirm attendance on Friday.","Check both Room B and ten o'clock.","Use a polite closing. Minor wording differences are acceptable."],"referenceActivityIds":["notice","deadline-language"],"referenceAnswer":"Hi Alex, thanks for the update. I can attend on Friday. Just to check, is the workshop in Room B at ten? Best, Sam","minimumWords":20,"maximumWords":45}
```

```els-block
{"id":"transfer-reply","type":"writing","page":4,"required":true,"prompt":"A colleague invites you to a team lunch on Monday at twelve in the Green Cafe and asks for a reply by Saturday. Write a short reply accepting the invitation and checking the place and time.","successCriteria":["Accept the invitation for Monday, not Saturday.","Check the Green Cafe and twelve o'clock.","Write a complete, polite message in your own words."],"referenceActivityIds":["deadline-language"],"referenceAnswer":"Hi Jo, thanks for inviting me. I can join the team lunch on Monday. Is it at twelve in the Green Cafe? Best, Sam","minimumWords":20,"maximumWords":45}
```
