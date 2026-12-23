"""Create or update the Bolna agent from the files in agent/.

Usage:  python deploy.py          create or update the agent
        python deploy.py --check  build the request and print it with secrets hidden
Secrets are read from .env and are never printed.
"""
import json
import pathlib
import string
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
API = "https://api.bolna.ai"
TOOL_ORDER = ["verify_loan", "record_promise_to_pay", "send_payment_link", "transfer_call"]


def load_env():
    env = {}
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                key, value = line.split("=", 1)
                env[key.strip()] = value.strip().strip('"')
    return env


def read(path, env):
    text = (ROOT / path).read_text(encoding="utf-8")
    return string.Template(text).substitute(env) if "${" in text else text


def build(env):
    agent_config = json.loads(read("agent/config.json", env))
    tools, params = [], {}
    for name in TOOL_ORDER:
        spec = json.loads(read(f"agent/tools/{name}.json", env))
        value = spec.pop("value")
        value["pre_call_message"] = spec["pre_call_message"]
        tools.append(spec)
        params[name] = value
    agent_config["tasks"][0]["tools_config"]["api_tools"] = {"tools": tools, "tools_params": params}
    prompt = (ROOT / "agent/prompt.md").read_text(encoding="utf-8")
    return {"agent_config": agent_config, "agent_prompts": {"task_1": {"system_prompt": prompt}}}


def call(method, path, key, body=None):
    request = urllib.request.Request(
        API + path,
        data=json.dumps(body).encode() if body else None,
        method=method,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                 "User-Agent": "voice-agent-deploy/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"Bolna replied {error.code}: {error.read().decode()[:1500]}")


def main():
    env = load_env()
    for name in ("MESA_API_KEY", "TRANSFER_NUMBER"):
        if not env.get(name):
            sys.exit(f"Add {name} to .env first.")
    body = build(env)
    if "--check" in sys.argv:
        text = json.dumps(body, indent=1, ensure_ascii=False)
        for secret in (env["MESA_API_KEY"], env["TRANSFER_NUMBER"]):
            text = text.replace(secret, "<hidden>")
        print(text)
        return
    key = env.get("BOLNA_API_KEY")
    if not key:
        sys.exit("Add BOLNA_API_KEY to .env first.")
    id_file = ROOT / "agent/agent_id.txt"
    if id_file.exists():
        agent_id = id_file.read_text().strip()
        result = call("PUT", f"/v2/agent/{agent_id}", key, body)
    else:
        result = call("POST", "/v2/agent", key, body)
        agent_id = result["agent_id"]
        id_file.write_text(agent_id)
    print("Agent ID:", agent_id, "|", result.get("state") or result.get("status"))


if __name__ == "__main__":
    main()
