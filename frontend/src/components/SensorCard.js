export default function SensorCard({ name, value, unit, anomaly }) {
  return (
    <div
      className={`p-4 rounded-lg shadow-md w-60 ${
        anomaly ? "bg-red-100 border border-red-500" : "bg-white"
      }`}
    >
      <h3 className="text-lg font-bold mb-2">{name}</h3>
      <p className="text-2xl">
        {value} {unit}
      </p>
      {anomaly && <p className="text-red-600 font-semibold mt-2">⚠️ Anomalie détectée</p>}
    </div>
  );
}
