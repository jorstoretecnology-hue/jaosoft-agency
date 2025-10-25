// frontend/src/composables/useApiStatus.js
// Lógica reutilizable para verificar el estado de la API.

import { ref, onMounted, onUnmounted } from "vue";
import { apiService } from "../services/api";

/**
 * Composable para gestionar el estado de conexión con la API.
 *
 * @returns {Object} Objeto con el estado de la API y funciones.
 * @property {Ref<string>} apiStatus - Estado de la API ('conectada', 'desconectada', 'error', 'cargando').
 * @property {Function} checkApiStatus - Función para verificar el estado de la API.
 */
export function useApiStatus() {
  const apiStatus = ref("desconectada"); // 'conectada', 'desconectada', 'error', 'cargando'
  let intervalId = null;

  /**
   * Verifica el estado de la API haciendo un ping.
   * @param {boolean} autoCheck - Si es true, verifica la conexión cada 30 segundos.
   */
  const checkApiStatus = async (autoCheck = false) => {
    apiStatus.value = "cargando";
    try {
      const response = await apiService.ping();
      if (response && response.status === "ok") {
        apiStatus.value = "conectada";
      } else {
        apiStatus.value = "desconectada";
      }
    } catch (error) {
      apiStatus.value = "error";
      console.error("Error al verificar el estado de la API:", error);
    }

    if (autoCheck) {
      // Limpiar cualquier intervalo anterior para evitar duplicados
      if (intervalId) {
        clearInterval(intervalId);
      }
      intervalId = setInterval(() => {
        // No cambiar el estado a 'cargando' en cada ping automático para evitar parpadeo
        apiService
          .ping()
          .then((response) => {
            if (response && response.status === "ok") {
              apiStatus.value = "conectada";
            } else {
              apiStatus.value = "desconectada";
            }
          })
          .catch(() => {
            apiStatus.value = "error";
          });
      }, 30000); // Cada 30 segundos
    } else if (intervalId) {
      // Si autoCheck es false y hay un intervalo, limpiarlo
      clearInterval(intervalId);
      intervalId = null;
    }
  };

  onMounted(() => {
    checkApiStatus(true); // Iniciar con autoCheck en true al montar
  });

  onUnmounted(() => {
    if (intervalId) {
      clearInterval(intervalId);
    }
  });

  return {
    apiStatus,
    checkApiStatus,
  };
}
