import fs from "node:fs/promises";

const CONFIG_PATH = "./config.json";
const BEARER_TOKEN = process.env.VIJU_BEARER_TOKEN || "";
const VISITOR_ID = process.env.VIJU_VISITOR_ID || "c10afdc0-17f0-4b19-903f-2738709b0110";

const CHANNELS = [
  { key: "viju_tv1000_novella", slug: "viju-tv1000-novella" },
];

async function fetchChannelStream(slug) {
  const url = `https://api.viju.ru/api/v1/tv/channels/${encodeURIComponent(slug)}/playlist`;
  const headers = {
    "accept": "*/*",
    "accept-language": "ru-RU",
    "origin": "https://viju.ru",
    "referer": "https://viju.ru/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "visitorid": VISITOR_ID,
  };

  if (BEARER_TOKEN) {
    headers.authorization = BEARER_TOKEN.startsWith("Bearer ")
      ? BEARER_TOKEN
      : `Bearer ${BEARER_TOKEN}`;
  }

  const res = await fetch(url, { headers });
  if (!res.ok) {
    throw new Error(`${slug}: HTTP ${res.status}`);
  }

  const data = await res.json();
  if (!data?.url) {
    throw new Error(`${slug}: поле url отсутствует в ответе`);
  }

  return data.url;
}

async function run() {
  let config = {};
  try {
    config = JSON.parse(await fs.readFile(CONFIG_PATH, "utf8"));
  } catch {
    config = {};
  }

  for (const ch of CHANNELS) {
    const streamUrl = await fetchChannelStream(ch.slug);
    config[ch.key] = streamUrl;
    console.log(`OK ${ch.key} -> ${streamUrl}`);
  }

  await fs.writeFile(CONFIG_PATH, JSON.stringify(config, null, 2) + "\n", "utf8");
}

run().catch((err) => {
  console.error("Ошибка:", err.message);
  process.exitCode = 1;
});
