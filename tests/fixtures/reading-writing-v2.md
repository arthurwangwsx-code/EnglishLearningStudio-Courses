# Team message: moving a workshop

```els-meta
{"schemaVersion":1,"minRendererVersion":2,"id":"reading-writing-fixture-001","revision":1,"categoryId":"workplace-collaboration","title":"调整工作坊时间","titleEnglish":"Moving a workshop","targetLevel":"A2","minutes":10,"presentation":"paged","objectives":["Find a changed date and write a clear reply."],"skills":["reading","writing","grammar"],"status":"draft","rights":"original"}
```

```els-block
{"id":"notice","type":"text","page":1,"required":true,"markdown":"Team, our workshop has moved from Tuesday to Thursday. It starts at ten in Room B. Please reply by Monday if you can attend. — Alex"}
```

```els-block
{"id":"reply-day","type":"choice","page":1,"required":true,"skill":"reading","prompt":"By which day should you reply?","choices":[{"id":"monday","text":"Monday"},{"id":"thursday","text":"Thursday"}],"correctChoiceId":"monday","explanation":"The message asks for a reply by Monday. Thursday is the workshop date."}
```

```els-block
{"id":"time-preposition","type":"choice","page":2,"required":true,"skill":"grammar","prompt":"Complete the sentence: The workshop starts ___ ten.","choices":[{"id":"at","text":"at"},{"id":"on","text":"on"}],"correctChoiceId":"at","explanation":"Use at with a clock time: at ten. Use on with a day: on Thursday."}
```

```els-block
{"id":"write-reply","type":"writing","page":3,"required":true,"prompt":"Reply to Alex. Confirm that you can attend, and check the room and time.","successCriteria":["Confirm attendance clearly.","Check both the room and time.","Use a suitable greeting and closing."],"referenceActivityIds":["notice"],"referenceAnswer":"Hi Alex, thanks for the update. I can attend on Thursday. Just to check, is the workshop in Room B at ten? Best, Sam","minimumWords":20,"maximumWords":40}
```
