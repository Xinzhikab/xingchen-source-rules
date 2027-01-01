#!/usr/bin/env python3
"""Offline validator mirroring Xingchen v1.1.48 network-source importer bounds.
Usage: validate_rule.py rule.json [more.json ...]  (also accepts a JSON array / index-less list)
Checks structure only; does not fetch any site."""
import json, sys, ipaddress
from urllib.parse import urlparse

def public_url(u):
    if not isinstance(u, str) or not u: return False
    p = urlparse(u)
    if p.scheme not in ("http", "https") or not p.hostname: return False
    host = p.hostname
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_global
    except ValueError:
        return host not in ("localhost",) and "." in host

def check(d, label):
    errs, warns = [], []
    if not isinstance(d, dict): return [f"{label}: 不是 JSON 对象"], warns
    api = str(d.get("api", ""))
    if not api.isdigit() or int(api) < 1: errs.append(f"{label}: api 必须是正整数")
    elif int(api) > 10: errs.append(f"{label}: api={api} 超过星辰当前等级 10，需升级客户端")
    if not d.get("name"): errs.append(f"{label}: name 为空")
    if not public_url(d.get("baseURL", "")): errs.append(f"{label}: baseURL 必须是公网 HTTP/HTTPS")
    sm = d.get("searchMode", "xpath"); cm = d.get("chapterMode", "xpath")
    if sm == "api":
        req = (d.get("searchApiConfig") or {}).get("request") or {}
        if not public_url(req.get("url", "")): errs.append(f"{label}: searchApiConfig.request.url 必须是公网 URL")
        blob = json.dumps(d.get("searchApiConfig") or {})
        if "@keyword" not in blob: warns.append(f"{label}: 搜索 API 未见 @keyword 占位")
        for k in ("listPath", "namePath", "sourcePath"):
            if not (d.get("searchApiConfig") or {}).get(k): warns.append(f"{label}: searchApiConfig.{k} 为空")
    else:
        if not public_url(d.get("searchURL", "")): errs.append(f"{label}: searchURL 必须是公网 HTTP/HTTPS")
        if "@keyword" not in d.get("searchURL", ""): warns.append(f"{label}: searchURL 未见 @keyword")
        for k in ("searchList", "searchName", "searchResult"):
            if not d.get(k): errs.append(f"{label}: {k} 为空（XPath 搜索必填）")
    if cm == "api":
        cfg = d.get("chapterApiConfig") or {}
        req = cfg.get("request") or {}
        if not public_url(req.get("url", "")): errs.append(f"{label}: chapterApiConfig.request.url 必须是公网 URL")
        if "@source" not in json.dumps(cfg): warns.append(f"{label}: 选集 API 未见 @source 占位")
        if cfg.get("format") == "delimited":
            for k in ("roadNamesPath", "roadEpisodesPath"):
                if not cfg.get(k): errs.append(f"{label}: delimited 模式 {k} 为空")
    else:
        for k in ("chapterRoads", "chapterResult"):
            if not d.get(k): errs.append(f"{label}: {k} 为空（XPath 选集必填）")
    if d.get("deprecated"): warns.append(f"{label}: 已标 deprecated，官方仓库已下架")
    return errs, warns

def main(paths):
    total_e = total_w = n = 0
    for path in paths:
        raw = open(path, encoding="utf-8").read()
        if len(raw.encode()) > 5 * 1024 * 1024:
            print(f"ERR {path}: 超过 5 MiB 导入上限"); total_e += 1; continue
        data = json.loads(raw)
        rules = data if isinstance(data, list) else [data]
        if len(rules) > 200: print(f"ERR {path}: 超过单次 200 条上限"); total_e += 1
        for i, d in enumerate(rules):
            n += 1
            e, w = check(d, f"{path}[{i}] {d.get('name','?') if isinstance(d,dict) else '?'}")
            for x in e: print("ERR ", x)
            for x in w: print("WARN", x)
            total_e += len(e); total_w += len(w)
    print(f"共 {n} 条：错误 {total_e}，警告 {total_w}")
    return 1 if total_e else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
