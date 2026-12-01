# 认识办公地点

> 原创格式样课，待教学审核；当前 App 尚未接入此课程包协议。

```els-meta
{
  "schemaVersion": 1,
  "minRendererVersion": 1,
  "id": "workplace-collaboration-003",
  "revision": 1,
  "categoryId": "workplace-collaboration",
  "title": "认识办公地点",
  "titleEnglish": "Finding your way around the office",
  "targetLevel": "A1",
  "minutes": 8,
  "presentation": "illustrated",
  "objectives": [
    "能用英语完成“认识办公地点”的基础任务"
  ],
  "skills": [
    "listening",
    "vocabulary",
    "speaking"
  ],
  "status": "draft",
  "rights": "original"
}
```

```els-block
{
  "id": "floor-plan",
  "type": "illustration",
  "page": 1,
  "required": true,
  "asset": null,
  "alt": "从入口看，左边是前台，右边是会议室，厨房在会议室后面。",
  "brief": "待制作原创办公室平面插画，标注 Entrance、Reception、Meeting room、Kitchen；不含公司商标。草稿不作为可发布插画验收。"
}
```

```els-block
{
  "id": "directions",
  "type": "text",
  "page": 1,
  "required": true,
  "markdown": "The reception desk is on the left. The meeting room is on the right. The kitchen is behind the meeting room.\n\n前台在左边，会议室在右边，厨房在会议室后面。"
}
```

```els-block
{
  "id": "find-kitchen",
  "type": "choice",
  "page": 2,
  "required": true,
  "prompt": "Where is the kitchen?",
  "choices": [
    {
      "id": "behind",
      "text": "Behind the meeting room."
    },
    {
      "id": "entrance",
      "text": "In front of the entrance."
    }
  ],
  "correctChoiceId": "behind",
  "explanation": "图片的文字说明和本课描述都指出厨房在会议室后面。"
}
```

```els-block
{
  "id": "guide-visitor",
  "type": "speaking",
  "page": 2,
  "required": true,
  "prompt": "向来访者说明前台和会议室的位置。",
  "successCriteria": [
    "使用 on the left",
    "使用 on the right",
    "说明两个不同地点"
  ]
}
```
