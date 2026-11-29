# Claude Code CLI 国内防封与零封号接入实战

> 在线深度对比：[https://ai.wanhe.info/compare/claude-code-max-vs-api-relay/](https://ai.wanhe.info/compare/claude-code-max-vs-api-relay/)

## 一、路线 A：Claude Pro / Max 官方订阅登录 Claude Code（重度省钱）
适合每天持续写代码 4 小时以上的工程师：
1. **出口绝对固定**：不要使用自动负载均衡或按延迟自动切国家的代理规则！必须把 `anthropic.com` / `claude.ai` 固定锁定在单一国家的纯净静态住宅 IP（或预调软路由专属 LAN 口）。
2. **终端与浏览器同出口**：很多人浏览器走美区静态 IP，但终端忘记走同一出口直连或落到另一个国家节点，导致同一账号 1 分钟内两地登录直接触发封号。
3. **验证出口一致性**：上号前跑一次 `python scripts/claude_env_doctor.py` 并访问 [https://ai.wanhe.info/tools/network-check/](https://ai.wanhe.info/tools/network-check/) 确认无 WebRTC 泄漏。

## 二、路线 B：多模型统一 API 中转接入 Claude Code（100% 零封号）
适合不想操心海外住宅 IP、团队多人协作或中轻度开发：
1. 开通支持原生 Anthropic Messages 协议的统一 API Key（[WANHE 多模型 API 网关](https://ai.wanhe.info/api-gateway/)，¥29 起永不过期）；
2. 在终端配置标准环境变量：
   ```bash
   export ANTHROPIC_BASE_URL="https://你的网关地址"
   export ANTHROPIC_AUTH_TOKEN="sk-你的密钥"
   ```
3. 国内低延迟直连，永不触发个人号 KYC 或 Disabled 封禁，一套 Key 还能无缝切 GPT / Gemini 对比代码。
