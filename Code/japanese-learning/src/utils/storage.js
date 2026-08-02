// src/utils/storage.js
const KEY = "reading_sessions_v1";

export function saveReadingSession(records = []) {
  // records: [{ kana, time }]
  const prev = JSON.parse(localStorage.getItem(KEY) || "[]");
  const now = new Date().toISOString();
  prev.push({ createdAt: now, records });
  localStorage.setItem(KEY, JSON.stringify(prev));
}

export function loadReadingSessions() {
  return JSON.parse(localStorage.getItem(KEY) || "[]");
}
