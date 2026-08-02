export default function KanaCard({ item }) {
  return (
    <div className="p-6 border rounded-xl hover:bg-gray-50 text-center text-3xl font-bold shadow">
      {item.kana}
      <div className="text-sm text-gray-500">{item.roman}</div>
    </div>
  );
}
