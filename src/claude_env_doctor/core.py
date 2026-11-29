"""Core local environment risk & Claude Pro/Max vs API cost doctor."""
from __future__ import annotations

import datetime
import json
import locale
import os
from pathlib import Path
from typing import Any, Dict, List

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "configs" / "claude_risk_rules.json"


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def diagnose_environment(daily_hours: float = 3.0, usd_cny: float = 7.25) -> Dict[str, Any]:
    cfg = load_config()
    now = datetime.datetime.now().astimezone()
    offset_h = round((now.utcoffset().total_seconds() / 3600.0), 1) if now.utcoffset() else 0.0
    tz_name = now.tzname() or "Unknown"
    sys_loc = locale.getlocale()[0] or os.environ.get("LANG") or "Unknown"
    proxy_vars = [k for k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy") if os.environ.get(k)]

    risks: List[Dict[str, str]] = []
    risk_score = 0
    if offset_h == 8.0:
        risk_score += 25
        risks.append({
            "level": "WARN",
            "code": "TZ_UTC8",
            "detail": "本机系统时区为 UTC+8，若直接挂美欧节点登 Claude 网页版易产生时区割裂，建议独立浏览器 Profile 对齐或改用软路由/API。",
        })
    if "zh" in sys_loc.lower() or "china" in sys_loc.lower():
        risk_score += 15
        risks.append({
            "level": "WARN",
            "code": "LOCALE_ZH",
            "detail": "本机系统语言为中文，建议 Claude 专用浏览器将首选语言设为 en-US。",
        })
    if proxy_vars:
        risk_score += 15
        risks.append({
            "level": "INFO",
            "code": "PROXY_ENV",
            "detail": f"检测到代理环境变量 ({', '.join(proxy_vars)})：运行 Claude Code 期间务必固定单一国家静态出口，切忌跨国切换。",
        })

    # Heavy agentic coding with Claude Code averages ~$6/hr in raw API tokens
    est_api_cny_month = round(max(0.5, daily_hours) * 22 * 6.0 * usd_cny, 0)
    plans = cfg["plans"]
    max_plus_ip_cny = plans["claude_max_sub"]["price_cny"] + plans["static_residential_ip"]["price_cny"]

    if daily_hours >= 4.0:
        recommendation = "claude_max_plus_static_ip"
        summary = f"每天重度跑 Claude Code ≥ 4 小时（等效直连 API 约 ¥{est_api_cny_month:.0f}/月）：选 Claude Max (¥{plans['claude_max_sub']['price_cny']}/月) + 专享静态家宽 (¥{plans['static_residential_ip']['price_cny']}/月) 合计 ¥{max_plus_ip_cny}/月，明显省钱且防封。"
    elif daily_hours >= 2.0:
        recommendation = "claude_pro_or_hybrid"
        summary = f"中高频开发（约 {daily_hours}h/天）：选 Claude Pro 高存活独享稳号 (¥{plans['claude_pro_account']['price_cny']}/月) 配固定静态家宽，或搭配多模型 API 中转作为 Claude Code 零封号主力。"
    else:
        recommendation = "api_relay_zero_ban"
        summary = "轻中度写代码或极度不想操心封号/KYC：直接用多模型统一 API 中转（¥29起永不过期，原生 Anthropic 协议，零封号风险）。"

    return {
        "updated_at": cfg["updated_at"],
        "timezone_utc_offset": offset_h,
        "timezone_name": tz_name,
        "locale": sys_loc,
        "proxy_env_vars": proxy_vars,
        "local_risk_score": min(100, risk_score),
        "risks": risks,
        "daily_hours": daily_hours,
        "estimated_raw_api_cny_month": est_api_cny_month,
        "recommendation": recommendation,
        "summary": summary,
        "portal_url": cfg["portal_url"],
    }


def format_markdown(data: Dict[str, Any]) -> str:
    lines = [
        f"# 2026 Claude Pro / Max / Claude Code 本机环境体检报告（{data['updated_at']}）",
        f"- 本机时区: `UTC{data['timezone_utc_offset']:+g}` ({data['timezone_name']}) | Locale: `{data['locale']}`",
        f"- 每日编程强度: `{data['daily_hours']} 小时/天`（等效直连 API 估算约 **¥{data['estimated_raw_api_cny_month']:.0f}/月**）",
        f"- 本地静态环境风险分: **{data['local_risk_score']} / 100**",
        "",
        "## 环境排查项",
    ]
    if data["risks"]:
        for r in data["risks"]:
            lines.append(f"- **[{r['level']}] {r['code']}**: {r['detail']}")
    else:
        lines.append("- **[PASS]** 未检出明显本机时区/语言割裂。")
    lines += [
        "",
        f"**推荐落地组合**：{data['summary']}",
        "- Claude 稳号与 KYC 协助：https://ai.wanhe.info/p/claude-pro-max/",
        "- 免费在线测速/指纹/WebRTC 体检：https://ai.wanhe.info/tools/network-check/",
    ]
    return "\n".join(lines)
