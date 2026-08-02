// src/components/ReadingMode.jsx
import React, { useEffect, useRef, useState } from "react";
import { toListByTypes } from "../mock/hiragana";
import { saveReadingSession } from "../utils/storage";

// color classes for time thresholds
const COLOR_NEUTRAL = "bg-gray-200";
const COLOR_PASS = "bg-emerald-500 text-white";
const COLOR_BLUE = "bg-sky-500 text-white";
const COLOR_BACK1 = "bg-amber-400";
const COLOR_BACK2 = "bg-rose-500 text-white";

function playAudioKana(kana, romaji) {
  // Simple TTS fallback: Web Speech API
  if (window.speechSynthesis) {
    const msg = new SpeechSynthesisUtterance(kana);
    msg.lang = "ja-JP";
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(msg);
  } else {
    // fallback beep
    console.warn("No speechSynthesis available");
  }
}

export default function ReadingMode() {
  // selection screen
  const [step, setStep] = useState("select"); // 'select' | 'train'
  const [optCore, setOptCore] = useState(true);
  const [optDaku, setOptDaku] = useState(false);
  const [optYoon, setOptYoon] = useState(false);

  // training state
  const [kanaList, setKanaList] = useState([]);
  const [index, setIndex] = useState(0);
  const [autoMode, setAutoMode] = useState(false);
  const [autoDelay, setAutoDelay] = useState(2000);
  const autoTimerRef = useRef(null);

  // timing & records
  const [sessionRecords, setSessionRecords] = useState([]); // { kana, time }
  const lastShownRef = useRef(null);

  // history UI
  const historyRef = useRef(null);

  // Safety: avoid updating destroyed items
  useEffect(() => {
    return () => {
      if (autoTimerRef.current) clearTimeout(autoTimerRef.current);
      if (window.speechSynthesis) window.speechSynthesis.cancel();
    };
  }, []);

  function startTraining() {
    const list = toListByTypes({ core: optCore, dakuon: optDaku, yoon: optYoon });
    if (!list.length) {
      alert("Bạn phải chọn ít nhất 1 dạng chữ!");
      return;
    }
    // shuffle
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    setKanaList(list);
    setIndex(0);
    setSessionRecords([]);
    lastShownRef.current = null;
    setStep("train");
    setAutoMode(false);
    // allow UI to mount before showing
    setTimeout(() => showCurrent(true), 50);
  }

  function showCurrent(autoStarted = false) {
    if (!(index >= 0 && index < kanaList.length)) return;
    const item = kanaList[index];
    playAudioKana(item.kana, item.romaji);

    // if first visit mark?
    lastShownRef.current = Date.now();
    // scroll history
    requestAnimationFrame(() => {
      const container = historyRef.current;
      const el = container?.querySelectorAll(".history-item")[index];
      if (el) {
        el.scrollIntoView({ block: "nearest", inline: "nearest" });
      }
    });
  }

  function startAutoLoop() {
    if (autoTimerRef.current) clearTimeout(autoTimerRef.current);
    autoTimerRef.current = setTimeout(() => {
      autoStep();
    }, autoDelay);
  }

  function autoStep() {
    // record if shown
    if (lastShownRef.current != null && index >= 0 && index < kanaList.length) {
      const duration = (Date.now() - lastShownRef.current) / 1000;
      recordTime(index, duration);
    }

    let next = index + 1;
    if (next >= kanaList.length) {
      // reshuffle and restart
      const copy = [...kanaList];
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      setKanaList(copy);
      next = 0;
    }
    setIndex(next);
    // show next after state update. use setTimeout small to ensure DOM update
    setTimeout(() => showCurrent(true), 20);

    if (autoMode) {
      startAutoLoop();
    }
  }

  function stopAuto() {
    if (autoTimerRef.current) {
      clearTimeout(autoTimerRef.current);
      autoTimerRef.current = null;
    }
  }

  function toggleAuto() {
    setAutoMode((s) => {
      const next = !s;
      if (next) {
        // start
        showCurrent(true);
        startAutoLoop();
      } else {
        stopAuto();
      }
      return next;
    });
  }

  function recordTime(idx, seconds) {
    const item = kanaList[idx];
    if (!item) return;
    setSessionRecords((prev) => {
      // replace existing for kana (by kana string)
      const copy = [...prev];
      const found = copy.findIndex((r) => r.kana === item.kana);
      const rec = { kana: item.kana, time: Math.round(seconds * 100) / 100 };
      if (found >= 0) copy[found] = rec;
      else copy.push(rec);
      return copy;
    });
  }

  function onManualNext() {
    if (lastShownRef.current != null && index >= 0 && index < kanaList.length) {
      const duration = (Date.now() - lastShownRef.current) / 1000;
      recordTime(index, duration);
    }
    const next = index + 1;
    if (next >= kanaList.length) {
      // finish
      finishSessionAndNotify();
      return;
    }
    setIndex(next);
    setTimeout(() => showCurrent(false), 20);
  }

  function onBack() {
    if (lastShownRef.current != null && index >= 0 && index < kanaList.length) {
      const duration = (Date.now() - lastShownRef.current) / 1000;
      recordTime(index, duration);
    }
    const prev = Math.max(0, index - 1);
    setIndex(prev);
    const item = kanaList[prev];
    // bump back count if you want to track
    setTimeout(() => {
      playAudioKana(item.kana, item.romaji);
      lastShownRef.current = Date.now();
      requestAnimationFrame(() => {
        const container = historyRef.current;
        const el = container?.querySelectorAll(".history-item")[prev];
        if (el) el.scrollIntoView({ block: "nearest", inline: "nearest" });
      });
    }, 10);
  }

  function jumpToIndex(i) {
    setIndex(i);
    setTimeout(() => showCurrent(false), 20);
  }

  function finishSessionAndNotify() {
    if (lastShownRef.current != null && index >= 0 && index < kanaList.length) {
      const duration = (Date.now() - lastShownRef.current) / 1000;
      recordTime(index, duration);
    }
    if (sessionRecords.length) saveReadingSession(sessionRecords);
    stopAuto();
    // Simple UI message
    alert("Hoàn thành buổi luyện — đã lưu (localStorage).");
    setStep("select");
  }

  // When index changes we should show and set lastShownRef
  useEffect(() => {
    if (step !== "train") return;
    showCurrent(false);
    // cleanup when unmount/train end
    return () => {};
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [index, step]);

  // cleanup auto when leaving train
  useEffect(() => {
    if (step !== "train") stopAuto();
    return () => stopAuto();
  }, [step]);

  // helper to compute color class from time (seconds)
  function colorFromTime(t) {
    if (t == null) return COLOR_NEUTRAL;
    if (t < 1) return COLOR_PASS;
    if (t < 2) return COLOR_BLUE;
    if (t < 3) return COLOR_BACK1;
    return COLOR_BACK2;
  }

  // Render
  if (step === "select") {
    return (
      <div className="max-w-4xl mx-auto p-6">
        <h2 className="text-2xl font-bold mb-4">Chọn dạng chữ để luyện</h2>

        <div className="bg-white p-4 rounded shadow mb-4">
          <label className="block mb-2">
            <input
              type="checkbox"
              checked={optCore}
              onChange={() => setOptCore((s) => !s)}
              className="mr-2"
            />
            Chữ nền tảng (46)
          </label>

          <label className="block mb-2">
            <input
              type="checkbox"
              checked={optDaku}
              onChange={() => setOptDaku((s) => !s)}
              className="mr-2"
            />
            Biến âm
          </label>

          <label className="block mb-2">
            <input
              type="checkbox"
              checked={optYoon}
              onChange={() => setOptYoon((s) => !s)}
              className="mr-2"
            />
            Ảo âm (ghép)
          </label>

          <div className="mt-4 flex items-center gap-3">
            <button
              onClick={startTraining}
              className="px-4 py-2 bg-sky-600 text-white rounded"
            >
              Bắt đầu luyện
            </button>

            <button
              onClick={() => {
                // optional: show previous sessions
                const sessions = JSON.parse(localStorage.getItem("reading_sessions_v1") || "[]");
                console.log("sessions", sessions);
                alert(`Đã lưu ${sessions.length} buổi (xem console).`);
              }}
              className="px-3 py-2 border rounded"
            >
              Xem lịch sử
            </button>
          </div>
        </div>
      </div>
    );
  }

  // TRAINING UI
  const currentItem = kanaList[index] || { kana: "", romaji: "" };

  return (
    <div className="max-w-6xl mx-auto p-4">
      <div className="flex gap-6">
        {/* Left: content */}
        <div className="flex-1 bg-white rounded shadow p-6 flex flex-col">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-semibold">📢 Luyện đọc Hiragana</h2>
            <div className="flex items-center gap-3">
              <label className="flex items-center gap-2">
                <input
                  type="checkbox"
                  checked={autoMode}
                  onChange={toggleAuto}
                  className="mr-1"
                />
                Auto
              </label>

              <div className="flex items-center gap-2">
                <label className="text-sm">Tốc độ (ms)</label>
                <input
                  type="number"
                  value={autoDelay}
                  onChange={(e) => setAutoDelay(Number(e.target.value) || 200)}
                  className="w-20 px-2 py-1 border rounded"
                />
              </div>
            </div>
          </div>

          {/* Big kana */}
          <div className="flex-1 flex items-center justify-center">
            <div className="text-center">
              <div className="text-9xl font-extrabold text-gray-800 select-none">
                {currentItem.kana}
              </div>
              <div className="text-lg text-gray-500 mt-2">{currentItem.romaji}</div>
            </div>
          </div>

          {/* controls */}
          <div className="mt-4 flex items-center gap-3">
            <button
              onClick={onBack}
              className="px-3 py-2 border rounded"
            >
              ← Quay lại
            </button>

            {!autoMode && (
              <button
                onClick={onManualNext}
                className="px-4 py-2 bg-sky-600 text-white rounded"
              >
                Tiếp theo (space / any key)
              </button>
            )}

            <button
              onClick={() => {
                playAudioKana(currentItem.kana, currentItem.romaji);
              }}
              className="px-3 py-2 border rounded ml-auto"
            >
              🔊 Phát âm
            </button>

            <button
              onClick={() => {
                finishSessionAndNotify();
              }}
              className="px-3 py-2 border rounded"
            >
              Kết thúc & Lưu
            </button>
          </div>
        </div>

        {/* Right: history */}
        <div className="w-48 bg-white rounded shadow p-2 overflow-auto" style={{ maxHeight: "70vh" }} ref={historyRef}>
          {kanaList.map((it, i) => {
            const rec = sessionRecords.find((r) => r.kana === it.kana);
            const color = colorFromTime(rec?.time);
            return (
              <div
                key={it.kana + i}
                className={`history-item cursor-pointer p-2 m-1 rounded flex items-center justify-center text-sm ${color}`}
                onClick={() => jumpToIndex(i)}
              >
                <div>{rec ? `${it.kana} ${rec.time.toFixed(1)}s` : it.kana}</div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
