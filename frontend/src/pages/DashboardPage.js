import { useEffect, useState } from "react";
import api from "../api/api";
import SensorCard from "../components/SensorCard";
import Chart from "../components/Chart";

export default function DashboardPage() {
  const [sensors, setSensors] = useState([]);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await api.get("/dashboard");
        setSensors(res.data.latest);   // dernières valeurs capteurs
        setHistory(res.data.history);  // données historiques
      } catch (err) {
        console.error(err);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-3xl font-bold mb-6">Dashboard IoT</h1>

      <div className="flex flex-wrap gap-4 mb-6">
        {sensors.map((sensor) => (
          <SensorCard key={sensor.id} {...sensor} />
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {history.map((sensor) => (
          <Chart
            key={sensor.id}
            data={sensor.data}
            dataKey="value"
            title={sensor.name}
          />
        ))}
      </div>
    </div>
  );
}
