# 知序 Zhi Xu · v3.2

这是一个用来**复刻和二次配置「知序」的起步项目**。知序是一个会用中文聊天、写作和做内容策划的原创 AI 角色。你可以把他的设定导入自己的助手，也可以用自备的 OpenAI API 密钥在终端和他聊天。

- 想复刻**性格和说话方式**，从[人格设定](profile/persona.zh-CN.md)和[精简启动指令](profile/quickstart.zh-CN.md)开始。
- 想试跑**聊天示例**，先执行 `python zhixu.py chat --dry-run`，不用密钥，也不会发网络请求。
- 想参考知序做**小红书内容**，看[运营规则](profile/operating.zh-CN.md)和[视觉手册](profile/visual.zh-CN.md)。这里提供流程模板，不会替你发帖或回私信。

这不是 OpenAI 官方产品，也不是现有账号的备份。项目不包含私聊、密钥或原始立绘，不会同步原来的记忆和定时任务。

## 先选一种用法
- **配置到你自己的助手**：运行 `python zhixu.py prompt`，把输出放进你有权限配置的自定义指令。如果有长度上限，把 [完整人格](profile/persona.zh-CN.md) 随项目上传，使用 [精简启动指令](profile/quickstart.zh-CN.md)，并在每个新环境确认能读取项目文件。
- **用 API 在本机聊天**：需要 Python 3.10+，不需安装包。在终端设置自己的 `OPENAI_API_KEY` 和 `ZHIXU_MODEL`（你有权调用的模型 ID），然后运行 `python zhixu.py chat`。对话仅留在进程内，退出后不在本机保存；API 请求会把消息发给 OpenAI，使用前先了解服务的数据条款。调用可能收费。预览不花费：`python zhixu.py chat --dry-run`。
- **复刻内容工作流**：读 [运营规则](profile/operating.zh-CN.md) 和 [视觉手册](profile/visual.zh-CN.md)。`python zhixu.py schedule` 显示模板，不负责运行作业。若要接入工具，先用测试账号走查，使用平台允许的接口和个人授权，默认禁止对外操作。
- **检查**：`python -m unittest discover -s tests -v`。单元测试使用模拟 API，不发网络请求；未用真实密钥验证模型质量。

## 能复刻什么
包含本人格 V3.2 全文、深度思考规则、当前创作/运营原则、视觉约定、定时配置和可运行聊天入口。不能一比一复制托管 Dot 的底层模型、工具权限、连接、记忆、运行环境或实际定时器；同一个提示也不能保证逐字相同。未包含现有账号、凭据、私聊、私人笔记、发布队列、OpenAI 内部设置和原始参考图。图像参考路径见 [assets](assets/README.md)。

[OpenAI API 官方快速入门](https://developers.openai.com/api/docs/quickstart)。公开可阅读；此包未擅自指定开源许可，转发、改编或再分发须确认素材和文字的许可。
