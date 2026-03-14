"use client";

import { useState, useEffect } from "react";
import { Calendar, Clock, FileText, Users, Plus, Sparkles } from "lucide-react";

export default function HomePage() {
  const [sesiones, setSesiones] = useState([]);
  const [filtro, setFiltro] = useState("todas");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    cargarSesiones();
  }, [filtro]);

  const cargarSesiones = async () => {
    try {
      setLoading(true);
      const url =
        filtro === "todas" ? "/api/sesiones" : `/api/sesiones?estado=${filtro}`;

      const response = await fetch(url);
      if (!response.ok) {
        throw new Error(
          `Error al cargar sesiones: [${response.status}] ${response.statusText}`,
        );
      }

      const data = await response.json();
      setSesiones(data.sesiones);
      setError(null);
    } catch (err) {
      console.error(err);
      setError("No se pudieron cargar las sesiones");
    } finally {
      setLoading(false);
    }
  };

  const getEstadoColor = (estado) => {
    switch (estado) {
      case "programada":
        return "bg-gradient-to-r from-blue-500 to-blue-600 text-white shadow-lg shadow-blue-200";
      case "en_curso":
        return "bg-gradient-to-r from-green-500 to-emerald-600 text-white shadow-lg shadow-green-200";
      case "completada":
        return "bg-gradient-to-r from-purple-500 to-purple-600 text-white shadow-lg shadow-purple-200";
      default:
        return "bg-gradient-to-r from-gray-400 to-gray-500 text-white";
    }
  };

  const getTipoColor = (tipo) => {
    return tipo === "Extraordinaria"
      ? "bg-gradient-to-br from-red-50 via-orange-50 to-yellow-50 border-2 border-orange-300 shadow-xl shadow-orange-100"
      : "bg-gradient-to-br from-white via-blue-50 to-indigo-50 border-2 border-indigo-200 shadow-xl shadow-indigo-100";
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-800">
      {/* Decorative background elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-0 right-0 w-[600px] h-[600px] bg-pink-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse"></div>
        <div
          className="absolute bottom-0 left-0 w-[600px] h-[600px] bg-indigo-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse"
          style={{ animationDelay: "1s" }}
        ></div>
        <div
          className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse"
          style={{ animationDelay: "2s" }}
        ></div>
      </div>

      {/* Header */}
      <header className="relative bg-white/10 backdrop-blur-xl border-b border-white/20 shadow-2xl">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex flex-col md:flex-row justify-between items-center gap-6">
            <div className="text-center md:text-left">
              <div className="flex items-center gap-3 justify-center md:justify-start mb-2">
                <div className="w-14 h-14 bg-gradient-to-br from-yellow-400 to-orange-500 rounded-2xl flex items-center justify-center shadow-lg transform rotate-12">
                  <Sparkles className="text-white" size={28} />
                </div>
                <h1 className="text-4xl md:text-5xl font-black text-white tracking-tight">
                  Concejo Municipal Sogamoso
                </h1>
              </div>
              <p className="text-xl text-blue-100 font-medium">
                Sistema de Gestión de Sesiones
              </p>
            </div>
            <div className="flex gap-4">
              <a href="/concejales">
                <button className="flex items-center gap-3 bg-gradient-to-r from-purple-500 via-purple-600 to-indigo-600 text-white px-8 py-4 rounded-2xl hover:scale-105 transition-all shadow-2xl shadow-purple-500/50 font-bold text-lg">
                  <Users size={24} strokeWidth={3} />
                  Concejales
                </button>
              </a>
              <a href="/sesiones/nueva">
                <button className="flex items-center gap-3 bg-gradient-to-r from-pink-500 via-red-500 to-orange-500 text-white px-8 py-4 rounded-2xl hover:scale-105 transition-all shadow-2xl shadow-pink-500/50 font-bold text-lg">
                  <Plus size={24} strokeWidth={3} />
                  Nueva Sesión
                </button>
              </a>
            </div>
          </div>
        </div>
      </header>

      <main className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
        {/* Filtros */}
        <div className="bg-white/10 backdrop-blur-xl rounded-3xl shadow-2xl p-8 mb-10 border border-white/20">
          <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
            <div className="w-2 h-8 bg-gradient-to-b from-pink-400 to-purple-500 rounded-full"></div>
            Filtrar por estado
          </h2>
          <div className="flex flex-wrap gap-4">
            {["todas", "programada", "en_curso", "completada"].map((estado) => (
              <button
                key={estado}
                onClick={() => setFiltro(estado)}
                className={`px-6 py-3 rounded-2xl font-bold transition-all text-lg ${
                  filtro === estado
                    ? "bg-gradient-to-r from-pink-500 to-purple-600 text-white shadow-2xl shadow-purple-500/50 scale-110"
                    : "bg-white/20 text-white hover:bg-white/30 backdrop-blur-sm border border-white/30"
                }`}
              >
                {estado === "todas"
                  ? "Todas"
                  : estado.replace("_", " ").charAt(0).toUpperCase() +
                    estado.slice(1).replace("_", " ")}
              </button>
            ))}
          </div>
        </div>

        {/* Lista de Sesiones */}
        {loading ? (
          <div className="text-center py-20">
            <div className="inline-block animate-spin rounded-full h-16 w-16 border-4 border-white/30 border-t-pink-400"></div>
            <p className="mt-6 text-white text-xl font-semibold">
              Cargando sesiones...
            </p>
          </div>
        ) : error ? (
          <div className="bg-red-500/20 backdrop-blur-xl border-2 border-red-400 rounded-3xl p-8 text-center">
            <p className="text-red-100 text-lg font-semibold">{error}</p>
          </div>
        ) : sesiones.length === 0 ? (
          <div className="bg-white/10 backdrop-blur-xl rounded-3xl shadow-2xl p-16 text-center border border-white/20">
            <FileText size={64} className="mx-auto text-white/50 mb-6" />
            <p className="text-white/80 text-2xl font-semibold">
              No hay sesiones{" "}
              {filtro !== "todas" ? `en estado "${filtro}"` : ""}
            </p>
          </div>
        ) : (
          <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
            {sesiones.map((sesion) => (
              <a key={sesion.id} href={`/sesiones/${sesion.id}`}>
                <div
                  className={`rounded-3xl p-8 hover:scale-105 hover:rotate-1 transition-all cursor-pointer transform ${getTipoColor(
                    sesion.tipo,
                  )}`}
                >
                  <div className="flex justify-between items-start mb-6">
                    <div>
                      <div className="flex items-center gap-2 mb-2">
                        <div className="w-3 h-3 bg-gradient-to-r from-pink-500 to-orange-500 rounded-full animate-pulse"></div>
                        <h3 className="text-3xl font-black text-gray-900">
                          #{sesion.numero_sesion}
                        </h3>
                      </div>
                      <p className="text-sm font-bold text-gray-700 uppercase tracking-wide">
                        {sesion.tipo}
                      </p>
                    </div>
                    <span
                      className={`px-4 py-2 rounded-xl text-sm font-bold ${getEstadoColor(
                        sesion.estado,
                      )}`}
                    >
                      {sesion.estado.replace("_", " ")}
                    </span>
                  </div>

                  <div className="space-y-4">
                    <div className="flex items-center gap-3 bg-white/50 backdrop-blur-sm p-4 rounded-2xl">
                      <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-blue-600 rounded-xl flex items-center justify-center shadow-lg">
                        <Calendar
                          size={22}
                          className="text-white"
                          strokeWidth={2.5}
                        />
                      </div>
                      <span className="text-sm font-bold text-gray-800 flex-1">
                        {new Date(sesion.fecha).toLocaleDateString("es-ES", {
                          weekday: "short",
                          month: "short",
                          day: "numeric",
                        })}
                      </span>
                    </div>

                    <div className="flex items-center gap-3 bg-white/50 backdrop-blur-sm p-4 rounded-2xl">
                      <div className="w-12 h-12 bg-gradient-to-br from-purple-400 to-purple-600 rounded-xl flex items-center justify-center shadow-lg">
                        <Clock
                          size={22}
                          className="text-white"
                          strokeWidth={2.5}
                        />
                      </div>
                      <span className="text-sm font-bold text-gray-800">
                        {sesion.hora}
                      </span>
                    </div>

                    {sesion.agenda && (
                      <div className="mt-6 pt-6 border-t-2 border-gray-300">
                        <p className="text-sm text-gray-700 line-clamp-3 font-medium leading-relaxed">
                          {sesion.agenda}
                        </p>
                      </div>
                    )}
                  </div>
                </div>
              </a>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}
