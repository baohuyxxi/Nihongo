export default function ReadingControls({ options, setOptions }) {
  return (
    <div className="flex gap-4 mb-4 p-4 bg-gray-100 rounded-xl">
      <label className="flex items-center gap-2">
        <input
          type="checkbox"
          checked={options.basic}
          onChange={() => setOptions({ ...options, basic: !options.basic })}
        />
        46 chữ gốc
      </label>

      <label className="flex items-center gap-2">
        <input
          type="checkbox"
          checked={options.dakuon}
          onChange={() => setOptions({ ...options, dakuon: !options.dakuon })}
        />
        Biến âm (dakuten)
      </label>

      <label className="flex items-center gap-2">
        <input
          type="checkbox"
          checked={options.yoon}
          onChange={() => setOptions({ ...options, yoon: !options.yoon })}
        />
        Ảo âm (yōon)
      </label>
    </div>
  );
}
