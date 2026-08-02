import KanaCard from "./KanaCard";

export default function KanaTable({ list }) {
  if (!list.length) {
    return <p className="text-center text-gray-500">Không có mục nào</p>;
  }

  return (
    <div className="grid grid-cols-3 sm:grid-cols-5 md:grid-cols-8 gap-4">
      {list.map((item, index) => (
        <KanaCard key={index} item={item} />
      ))}
    </div>
  );
}
