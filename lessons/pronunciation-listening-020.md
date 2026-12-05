# 多口音听辨综合挑战 · Complete a Cross-voice Listening and Clarification Challenge

> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 3,
  "id": "pronunciation-listening-020",
  "revision": 2,
  "categoryId": "pronunciation-listening",
  "title": "多口音听辨综合挑战",
  "titleEnglish": "Complete a Cross-voice Listening and Clarification Challenge",
  "targetLevel": "B2",
  "minutes": 18,
  "presentation": "dialogue",
  "objectives": [
    "在两种实际地区合成声中保持关键关系理解",
    "综合数字词界转折条件作可执行复述"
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
  "markdown": "先选Apple本地音源，为Reader A/B分别配置两个地区不同且实际可播的英语声。两人读同文，先各听记再核；只换名字或同一声重复不算多地区对照。合成样本不覆盖全部真实口音，目标理解非身份模仿。"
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
      "id": "g",
      "name": "Guide"
    },
    {
      "id": "a",
      "name": "Reader A"
    },
    {
      "id": "b",
      "name": "Reader B"
    }
  ],
  "turns": [
    {
      "id": "turn-01",
      "roleId": "g",
      "english": "Listen to the same workplace message in two genuinely selected regional voices. First capture the plan without the transcript, then replay any unclear detail. Do not infer different facts just because a voice is less familiar.",
      "chinese": "实际两地区声同文先无稿听，再核未清，不因声陌生改事实。"
    },
    {
      "id": "turn-02",
      "roleId": "a",
      "english": "On Friday, meet at the west entrance at eight forty. Bring the current draft, not the earlier version. We will visit the materials studio first and the service office afterwards. The cost sheet stays internal until accounts confirms the code. If that reply is missing by Thursday noon, tell Sam which field remains open rather than fill in a guess. The visit time is already confirmed; only the cost-code information is still being checked.",
      "chinese": "周五八点四十西门现稿非旧，先材料室后服务办；成本表内留待会计核代码，周四午未回报Sam缺项不猜；访问时已定只代码待核。"
    },
    {
      "id": "turn-03",
      "roleId": "b",
      "english": "On Friday, meet at the west entrance at eight forty. Bring the current draft, not the earlier version. We will visit the materials studio first and the service office afterwards. The cost sheet stays internal until accounts confirms the code. If that reply is missing by Thursday noon, tell Sam which field remains open rather than fill in a guess. The visit time is already confirmed; only the cost-code information is still being checked.",
      "chinese": "另一实际地区声读相同信息。"
    },
    {
      "id": "turn-04",
      "roleId": "g",
      "english": "Now compare the meeting point and time, sequence of rooms, document version, internal-use condition and missing-reply action. Both texts give the same plan, even if some vowels or rhythm differ.",
      "chinese": "比地点时顺序版本内用条件缺回动作，同计划声可异。"
    },
    {
      "id": "turn-05",
      "roleId": "a",
      "english": "If a phrase remains unclear, ask a targeted question or request a paraphrase. Do not treat unfamiliar pronunciation as proof of an incorrect instruction or a person's nationality.",
      "chinese": "不清定向问改述，不熟非错令或国籍证据。"
    },
    {
      "id": "turn-06",
      "roleId": "b",
      "english": "Finally, record a complete handover in your own voice. Preserve the confirmed visit time and the unresolved cost-code field instead of turning every detail into either fully done or fully uncertain.",
      "chinese": "录完整交接，保已定访问与未决代码非一律全定全未定。"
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
  "explanation": "综合听辨要同时保not earlier、first/afterwards、until、if reply missing等关系，不止八点四十关键词。same text across actual voices便比较地区声的理解，不代表两样本覆盖全部口音。confirmed visit与open cost code状态不同，复述别全改。未清用targeted question/paraphrase，自己的录音核意义和可懂度，不作国籍或声学发音等级推断。",
  "examples": [
    {
      "english": "Meet at the west entrance at eight forty on Friday.",
      "chinese": "周五八点四十西门。"
    },
    {
      "english": "Keep the cost sheet internal until accounts confirms the code.",
      "chinese": "会计核代码前成本表内留。"
    },
    {
      "english": "If no reply arrives by Thursday noon, report the open field to Sam.",
      "chinese": "周四午未回向Sam报缺项。"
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
  "prompt": "哪些是已确认，哪些仍待核？",
  "choices": [
    {
      "id": "option-1",
      "text": "Every visit detail is uncertain because a code is missing"
    },
    {
      "id": "option-2",
      "text": "Visit time is confirmed; the cost code remains open"
    },
    {
      "id": "option-3",
      "text": "All costs and all documents may already be released"
    }
  ],
  "correctChoiceId": "option-2",
  "explanation": "同文末明确访问时间已定，仅成本代码核中，成本表until条件还限制外发。不能一未决抹去所有已知，也不能因时间已定就把其他条件全当通过。",
  "skill": "listening"
}
```

```els-block
{
  "id": "check-02",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "周四午仍无代码回复时应怎么做？",
  "choices": [
    {
      "id": "option-1",
      "text": "Guess it and release the sheet"
    },
    {
      "id": "option-2",
      "text": "Change the visit to a different day without asking"
    },
    {
      "id": "option-3",
      "text": "Tell Sam the open field, keeping the sheet internal pending confirmation"
    }
  ],
  "correctChoiceId": "option-3",
  "explanation": "指令明确报Sam未决字段非猜，表仍内留直到确认。访问时间已定不用自行改日，跨声音听辨也应保条件，不能因听到陌生声线就重写业务事实。",
  "skill": "listening"
}
```

```els-block
{
  "id": "guided-response",
  "type": "writing",
  "page": 3,
  "required": true,
  "prompt": "写跨声音听后完整交接，周五八点四十西门带现稿、先材料室后服务办，表内留待会计代码、周四午未回报Sam不猜，访问时已定代码未决。说清两声同信息非全口音覆盖。",
  "successCriteria": [
    "地点时顺序版本准确",
    "条件人与缺回动作",
    "声音范围和状态不混"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "Both selected voices give Friday at eight forty at the west entrance, current draft in hand, with the materials studio before the service office. Keep the cost sheet internal until accounts confirms the code. If no reply arrives by Thursday noon, tell Sam the open field rather than guess. The visit time is confirmed; only the code remains open. I'll clarify any unclear phrase and record this handover without treating two synthetic samples as coverage of all accents.",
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
  "prompt": "实际播放两地区角色后，不看稿录一分钟交接，再核关键关系。若某句不懂先重听或问改述；确认实际选声不同，不以声线推国籍或要求抹自身口音。",
  "successCriteria": [
    "实际双地区而非改名",
    "关键信息可行动",
    "澄清和可懂优先"
  ],
  "referenceTurnIds": [
    "turn-02",
    "turn-03"
  ]
}
```

```els-block
{
  "id": "transfer-response",
  "type": "writing",
  "page": 4,
  "required": true,
  "prompt": "新情境：周三十点十五北门带新版样稿，先展示室后办公室；价表内留待行政核标签，周二三点无回报Jo，时间已定标签未决。写跨声音同义交接及澄清计划，不抄原西门周五。",
  "successCriteria": [
    "新地点时间顺序版本",
    "行政Jo与周二三点",
    "两样本范围诚实"
  ],
  "referenceActivityIds": [
    "lesson-input",
    "language-focus"
  ],
  "referenceAnswer": "For the new plan, confirm Wednesday at ten fifteen at the north entrance with the current sample, then the display room before the office. Keep the price sheet internal until administration checks the label. If no reply arrives by three Tuesday, report the open item to Jo. Time is confirmed while the label remains unresolved. Across two available regional voices, I'll check the same meaning and ask about any unclear phrase, without claiming that two synthetic readings represent every real accent.",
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
  "markdown": "闭书回答：同文换地区声是否应改事实？一代码未决是否访问时间也未定？核对不应，状态分别保。明天用北门周三新消息做听记核稿录回四步，遇陌生声音先澄清。多地区练习必须实际有不同地区可播声音，样本仍有限；最终可执行复述比猜身份、排口音等级或只数听对几个关键词更重要。"
}
```
