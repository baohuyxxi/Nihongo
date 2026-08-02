import { useState, useEffect } from "react";

const sampleKana = [
  { char: "ぱ", time: 2.8 },
  { char: "せ", time: 0.8 },
  { char: "と", time: 0.5 },
  { char: "にゃ", time: 0.4 },
  { char: "ちゃ", time: 0.4 },
  { char: "ず", time: 3.0 },
  { char: "ぎゅ", time: null },
  { char: "ぬ", time: null },
  { char: "め", time: null },
  { char: "ろ", time: null },
  { char: "べ", time: null },
  { char: "にゅ", time: null },
  { char: "りゅ", time: null },
];

export default function ReadingPage() {
  const [current, setCurrent] = useState("き");
  const [nextKana, setNextKana] = useState("ゆ"); // 2 ký tự to như bản python

  return (
    <div className="w-full h-screen bg-gray-300 flex flex-col">

      {/* Header */}
      <div className="flex items-center px-4 py-3 gap-3">
        <span className="text-xl">📢</span>
        <h1 className="text-2xl font-bold">Luyện đọc Hiragana</h1>

        <div className="ml-auto flex gap-2">
          <button className="px-3 py-1 bg-gray-200 rounded border">
            ▶ Tự động (Auto)
          </button>
          <button className="px-3 py-1 bg-gray-200 rounded border">
            ⟳ Manual
          </button>
        </div>
      </div>

      {/* Main */}
      <div className="flex flex-1">

        {/* Big Kana Area */}
        <div className="flex flex-1 items-center justify-center gap-20">
          <span className="text-[450px] font-bold">{current}</span>
          <span className="text-[450px] font-bold">{nextKana}</span>
        </div>

        {/* History (Right column) */}
        <div className="w-[220px] overflow-y-scroll p-2 space-y-2">
          {sampleKana.map((k, i) => (
            <div
              key={i}
              className={`w-full py-2 text-center text-lg font-bold rounded border 
                ${
                  k.time == null
                    ? "bg-gray-200"
                    : k.time < 1
                    ? "bg-green-600 text-white"
                    : k.time < 2
                    ? "bg-blue-500 text-white"
                    : k.time < 3
                    ? "bg-yellow-500"
                    : "bg-red-500 text-white"
                }
              `}
            >
              {k.char} {k.time ? `${k.time}s` : ""}
            </div>
          ))}
        </div>
      </div>

      {/* Bottom */}
      <div className="p-3 text-center text-sm text-gray-700">
        Nhấn phím bất kỳ để chuyển.
      </div>

      <button className="m-auto mb-4 px-4 py-2 bg-gray-200 rounded border">
        ⬅ Quay lại Menu
      </button>
    </div>
  );
}
