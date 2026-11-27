import argparse

CRAWLERS = {"google": "Googlebot", "bing": "bingbot", "yandex": "YandexBot",
            "baidu": "Baiduspider", "naver": "Yeti", "seznam": "SeznamBot"}
AI = ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended")

def generate(origin, engines=(), ai_policy="allow"):
    if any(character in origin for character in "\r\n"):
        raise ValueError("Invalid origin")
    groups = ["User-agent: *\nDisallow:"]
    groups.extend(f"User-agent: {CRAWLERS[engine]}\nDisallow:" for engine in dict.fromkeys(engines))
    groups.extend(f"User-agent: {bot}\nDisallow: {'/' if ai_policy == 'block' else ''}".rstrip() for bot in AI)
    groups.append(f"Sitemap: {origin.rstrip('/')}/sitemap.xml")
    return "\n\n".join(groups) + "\n"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("origin")
    parser.add_argument("--engine", choices=CRAWLERS, action="append", default=[])
    parser.add_argument("--ai", required=True, choices=("allow", "block"))
    args = parser.parse_args()
    print(generate(args.origin, args.engine, args.ai), end="")
