// API service for JaoSoft Agency
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export const apiService = {
  async ping() {
    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 segundos timeout

      const response = await fetch(`${API_BASE_URL}/ping`, {
        signal: controller.signal,
        headers: {
          "Content-Type": "application/json",
        },
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Error pinging API:", error);
      if (error.name === "AbortError") {
        throw new Error("Timeout: La API no responde");
      }
      throw new Error(`No se pudo conectar con la API: ${error.message}`);
    }
  },

  async generateProject(projectData) {
    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 30000); // 30 segundos timeout para generación

      const response = await fetch(
        `${API_BASE_URL}/api/generate/generar-proyecto`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(projectData),
          signal: controller.signal,
        }
      );

      clearTimeout(timeoutId);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.detail || `HTTP error! status: ${response.status}`
        );
      }

      return await response.json();
    } catch (error) {
      console.error("Error generating project:", error);
      if (error.name === "AbortError") {
        throw new Error("Timeout: La generación está tardando demasiado");
      }
      if (
        error.message.includes("Failed to fetch") ||
        error.message.includes("NetworkError")
      ) {
        throw new Error(
          `No se pudo conectar con el servidor. Verifica que el backend esté disponible en ${API_BASE_URL}`
        );
      }
      throw error;
    }
  },

  // User management API calls
  async getUsers() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/users`
      );
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error("Error getting users:", error);
      throw new Error(`Error obteniendo usuarios: ${error.message}`);
    }
  },

  async createUser(userData) {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/users`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(userData),
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.error || `HTTP error! status: ${response.status}`
        );
      }

      return await response.json();
    } catch (error) {
      console.error("Error creating user:", error);
      throw new Error(`Error creando usuario: ${error.message}`);
    }
  },

  async updateUser(userId, userData) {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/users/${userId}`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(userData),
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.error || `HTTP error! status: ${response.status}`
        );
      }

      return await response.json();
    } catch (error) {
      console.error("Error updating user:", error);
      throw new Error(`Error actualizando usuario: ${error.message}`);
    }
  },

  async deleteUser(userId) {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/users/${userId}`,
        {
          method: "DELETE",
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.error || `HTTP error! status: ${response.status}`
        );
      }

      return await response.json();
    } catch (error) {
      console.error("Error deleting user:", error);
      throw new Error(`Error eliminando usuario: ${error.message}`);
    }
  },

  async activateUser(userId) {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/users/${userId}/activate`,
        {
          method: "POST",
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.error || `HTTP error! status: ${response.status}`
        );
      }

      return await response.json();
    } catch (error) {
      console.error("Error activating user:", error);
      throw new Error(`Error activando usuario: ${error.message}`);
    }
  },

  // System status and configuration
  async getEnvironmentStatus() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/environment-status`
      );
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error("Error getting environment status:", error);
      throw new Error(`Error obteniendo estado del entorno: ${error.message}`);
    }
  },

  async getMetrics() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/metrics`
      );
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error("Error getting metrics:", error);
      throw new Error(`Error obteniendo métricas: ${error.message}`);
    }
  },

  async getActivityLogs() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/activity-logs`
      );
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error("Error getting activity logs:", error);
      throw new Error(`Error obteniendo logs de actividad: ${error.message}`);
    }
  },

  async getConfig() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/api/generate/jaosoft/config`
      );
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error("Error getting config:", error);
      throw new Error(`Error obteniendo configuración: ${error.message}`);
    }
  },
};









