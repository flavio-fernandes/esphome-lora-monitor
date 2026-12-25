#!/usr/bin/env bash
# Asks for your Wi-Fi, makes every key at random, and writes secrets.yaml.
set -euo pipefail
cd "$(dirname "$0")"

if [[ -e secrets.yaml ]]; then
    echo "secrets.yaml already exists, so nothing was changed." >&2
    echo "New keys would lock out boards that use the old ones. Delete the file first if you mean it." >&2
    exit 1
fi

read -rp "Wi-Fi name (2.4 GHz): " ssid
read -rsp "Wi-Fi password (not shown): " password; echo
[[ -n $ssid && ${#password} -ge 8 ]] || { echo "Need a name, and a password of 8 characters or more." >&2; exit 1; }

quote() { local s=${1//\\/\\\\}; printf '"%s"' "${s//\"/\\\"}"; }   # safe inside YAML quotes
key()   { openssl rand -base64 32; }
pass()  { openssl rand -hex 12; }

umask 077
cat > secrets.yaml <<YAML
# Made by generate_secrets.sh. Keep a backup somewhere safe, and never share it.
wifi_ssid: $(quote "$ssid")
wifi_password: $(quote "$password")
shed_lora_key: "$(key)"
api_encryption_key: "$(key)"
ota_password: "$(pass)"
ap_password: "$(pass)"
YAML
echo "Wrote esphome/secrets.yaml"
