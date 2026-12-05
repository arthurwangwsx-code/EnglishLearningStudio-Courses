# EnglishLearningStudio Courses

成人 A1–B2 原创英语课程与内容协议仓库，日常与职场并重。**这是公开的课程仓库，不包含 App 源码、凭据、学习数据或录音。**

## 当前真实进度

- **400／400 节成人课程已正式发布：** 20类各20课，A1–B2各100课。所有课程状态为 published；人工教学审校仍如实为 pending／0，与教材发布分开记录。
- **[正式课程包0.3.0](https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/tag/courses-v0.3.0)／stable5已公开：** 四项原始资产已匿名HTTPS下载回读，摘要全部匹配，并独立验证Ed25519签名。87项工具测试、22项原生签名检查及该发布源码的远端CI均通过。
- 新包使用renderer3、course.published.v1和独立正式签名身份，需兼容的新App。新App已包含同一签名包；原生175项中174通过／1精确环境条件跳过，iPad组合10项及iPhone4项通过。正式通道记录见[激活证据](docs/evidence/20261205-stable-channel.json)；本人TestFlight交付与设备实际安装分别记录。
- 课程正文、107份插画及原始pilot资产均保留。最新证据和客户端交付边界见[正式发布记录](docs/PUBLISHED_RELEASE.md)。
- 本仓库400节属于成人A1–B2课程。新版App另提供20节原创亲子启蒙课，由家长陪伴约3岁孩子看图、听短句、点选和做动作；它们是独立App资源，不计入本仓库400节，参与记录不等于口语掌握。

## 历史试用记录

以下保留2026-12-03的试用交付事实；旧draft、pilot和当时的零稳定发布数量不代表当前0.3.0教材状态。

- 目标是20 个分类、每类20节，共400节完整可学课程。用户2026-12-05进一步决定正式发布以便先正常使用并反馈；教学审校状态与发布状态分开记录。
- **400／400实质课程已逐课制作并自检**：20类各20节，A1–B2各100节；153对话、140分页、107插画，全部生成图已原生解码回读。76项工具测试通过。新400课0.2.0／pilot4已发布并回读四资产原字节，人工审校0；App已实际下载激活400课、原生可学／保全及课程规模回归77项通过，三呈现课程页面、作答保存、复习条目和冷重开已核对。见[制作台账](docs/CONTENT_PRODUCTION_STATUS.md)、[实际课程](lessons/)与[逐课素材](authoring/)。
- 日常8类160节、职场8类160节、基础能力4类80节。每类4单元×5节，对应 A1/A2/B1/B2 的编辑目标；等级不是学习者测评或认证结果。
- 4 份原创 Markdown 格式样课：对话、分页语法、插画交互及读写草稿。办公室样课修订2已附AI生成的原创插画、文字替代及来源/摘要记录；邮件008提供阅读理解、语法、写作与参考，供新版App试学。四份均待独立教学审核，不计为正式课程。
- **当时0节稳定教学发布课。** 本人TestFlight1.0(22)已固定既有pilot公钥并开放本人试用渠道；同一工程候选已实测固定HTTPS A→B→重复B→回退A与两次强杀保全。实际22本人装机、真人听感和教学反馈仍独立记录，不能用工程检查替代。
- 提供[本机忽略文件签名工具](docs/SIGNING.md)。私钥留在工程Git忽略目录，公钥记录位于`publisher/public-keys/`；工具不自动发Release、改渠道或授权App信任。已有身份后续直接复用，不重复索要存储权限。
- 打包与签名工具可显式准备pilot草稿预览，保留真实draft并声明`course.pilot-draft.v1`；默认／stable仍拒绝草稿，缺图或资源授权不通过。76项Python流程通过，既有20项原生签名检查保留。TestFlight22已支持pilot所需能力，旧21会拒绝该能力。见[打包说明](docs/PACKAGES.md)。

- 已公开两份本人试学预发布包：[A0.1.0](https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/tag/courses-v0.1.0)／[B0.1.1](https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/tag/courses-v0.1.1)。仍是同四份draft，邮件修订1→2，其余三课／插画原字节不变；四项发布资产均已下载回读匹配原件。新[400课0.2.0](https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/tag/courses-v0.2.0)已用pilot4签发并发布，固定渠道现为该原封套，App已实际下载400课。原A/B保留；后续新内容序号至少5。详见[全量试用记录](docs/FULL400_PILOT.md)。

## 导航

- [完整400课蓝图](planning/CURRICULUM.md) / [机器可读规划](planning/curriculum-v1.json)
- [Markdown内容协议草案](docs/FORMAT.md)
- [版本、审核和发布流程](docs/RELEASES.md)
- [签名与私钥文件复用](docs/SIGNING.md)
- [不可变签发台账与原签名恢复](docs/ISSUANCE.md)
- [四课本人试学范围与素材声明](docs/PILOT_PREVIEW.md)
- [课程草稿样例](examples/)
- [办公室插画与来源记录](assets/office/) / [原始生成提示词](docs/media/office-floor-plan-v1-prompt.txt)
- [保留的修订1格式夹具](fixtures/legacy/workplace-collaboration-003-v1.md)：缺图负例和历史兼容，不属于额外课程。

```sh
python3 -B scripts/validate.py
python3 -B -m unittest discover -s tests
```

## 内容边界

只发布原创内容或有明确分发授权的素材。借鉴常见的卡片发现、分级和渐进学习方式，不复制其他产品的课程、视觉资源或文案。此公开仓库尚未选定通用开源/开放内容许可证；不得把 public 自动解释为课程可任意再分发。本批已在每课与素材声明中登记所有者授权的分发条款。

后续仅用稳定内容包更新教材；新增交互类型、可执行行为或 App 功能仍须更新 App。GitHub 下载不需要用户提交个人访问令牌，学习事实始终保留本机。

技术支持、反馈与隐私请求：arthur.wang.wsx@gmail.com。

### 历史客户端记录

以下1.0(23)与0.2.0／pilot4保留当时交付事实；当前正式教材为0.3.0／stable5。新版客户端运行验证、TestFlight可用和用户实际安装分别记录。

本人TestFlight1.0(23)已另修400课修订查找效率，并经Apple回读VALID／INTERNAL_ONLY／IN_BETA_TESTING及唯一本人组就绪；该批教材是原0.2.0／pilot4，未重签或覆盖。用户确认现有实时语音正常，本批不再复测语音。

[400课原pilot交付回执](docs/FULL400_DELIVERY_RECEIPT.json)记录其历史范围，人工审校仍为0，原0.2.0和A/B资产保全。
