// frontend/src/services/authService.js
// Servicio de autenticación y control de acceso por roles.

import { ref, computed } from "vue";

/**
 * @typedef {Object} User
 * @property {string} username - Nombre de usuario.
 * @property {string} role - Rol del usuario ('admin', 'developer', 'user').
 * @property {string} loginTime - Marca de tiempo del inicio de sesión.
 */

/**
 * Estado reactivo del usuario actual.
 * @type {Ref<User | null>}
 */
const user = ref(null);

/**
 * Composable para gestionar la autenticación y autorización.
 *
 * @returns {Object} Objeto con el estado de autenticación y funciones.
 * @property {Ref<User | null>} user - Usuario actual autenticado.
 * @property {Ref<string>} role - Rol del usuario actual.
 * @property {Function} loginLocal - Función para iniciar sesión local.
 * @property {Function} logout - Función para cerrar sesión.
 * @property {Function} getCurrentUser - Función para obtener el usuario actual.
 * @property {Function} getRole - Función para obtener el rol actual.
 * @property {Function} hasPermission - Función para verificar permisos.
 */
export function useAuthService() {
  /**
   * Inicia sesión con credenciales locales.
   * @param {string} username - Nombre de usuario.
   * @param {string} selectedRole - Rol seleccionado ('admin', 'developer', 'user').
   * @returns {boolean} True si el inicio de sesión fue exitoso.
   */
  const loginLocal = (username, selectedRole) => {
    // Validar que el rol sea válido
    const validRoles = ["admin", "developer", "user"];
    if (!validRoles.includes(selectedRole)) {
      console.error("Rol inválido:", selectedRole);
      return false;
    }

    // Crear objeto de usuario
    const userData = {
      username,
      role: selectedRole,
      loginTime: new Date().toISOString(),
    };

    // Guardar en localStorage para persistencia
    localStorage.setItem("jaosoft_user", JSON.stringify(userData));

    // Actualizar estado reactivo
    user.value = userData;

    console.log(`Usuario ${username} inició sesión con rol ${selectedRole}`);
    return true;
  };

  /**
   * Cierra la sesión actual.
   */
  const logout = () => {
    localStorage.removeItem("jaosoft_user");
    user.value = null;
    console.log("Usuario cerró sesión");
  };

  /**
   * Obtiene el usuario actual desde localStorage si existe.
   * @returns {User | null} Usuario actual o null.
   */
  const getCurrentUser = () => {
    if (!user.value) {
      const storedUser = localStorage.getItem("jaosoft_user");
      if (storedUser) {
        try {
          user.value = JSON.parse(storedUser);
        } catch (error) {
          console.error("Error al parsear usuario almacenado:", error);
          localStorage.removeItem("jaosoft_user");
        }
      }
    }
    return user.value;
  };

  /**
   * Obtiene el rol del usuario actual.
   * @returns {string} Rol del usuario o 'user' por defecto.
   */
  const getRole = () => {
    const currentUser = getCurrentUser();
    return currentUser ? currentUser.role : "user";
  };

  /**
   * Verifica si el usuario actual tiene permisos para acceder a un recurso.
   * @param {string} requiredRole - Rol requerido ('admin', 'developer', 'user').
   * @returns {boolean} True si tiene permisos.
   */
  const hasPermission = (requiredRole) => {
    const userRole = getRole();
    const roleHierarchy = {
      user: 1,
      developer: 2,
      admin: 3,
    };

    return roleHierarchy[userRole] >= roleHierarchy[requiredRole];
  };

  /**
   * Inicia sesión con Supabase (placeholder para futura implementación).
   * @param {string} email - Email del usuario.
   * @param {string} password - Contraseña del usuario.
   * @returns {Promise<boolean>} True si el inicio de sesión fue exitoso.
   */
  const loginSupabase = async (email, password) => {
    console.info(
      "Inicio de sesión con Supabase no implementado. Esto es un placeholder."
    );
    // Implementación futura con Supabase Auth
    // Ejemplo:
    // const { data, error } = await supabase.auth.signInWithPassword({
    //   email,
    //   password,
    // });
    // if (error) throw error;
    // user.value = { username: data.user.email, role: 'user', loginTime: new Date().toISOString() };
    return false;
  };

  /**
   * Verifica el rol remotamente con el backend (placeholder para futura implementación).
   * @param {string} agentId - ID del agente.
   * @param {string} userId - ID del usuario.
   * @returns {Promise<string>} Rol verificado.
   */
  const verifyRemoteRole = async (agentId, userId) => {
    console.info(
      "Verificación remota de roles no implementada. Esto es un placeholder."
    );
    // Implementación futura con el sistema multi-agente del backend
    // Ejemplo:
    // const response = await fetch(`/api/agents/${agentId}/verify-role`, {
    //   method: 'POST',
    //   headers: { 'Content-Type': 'application/json' },
    //   body: JSON.stringify({ userId }),
    // });
    // return response.json().role;
    return getRole();
  };

  // Inicializar usuario al cargar el servicio
  getCurrentUser();

  return {
    user,
    role: computed(() => getRole()),
    loginLocal,
    logout,
    getCurrentUser,
    getRole,
    hasPermission,
    loginSupabase,
    verifyRemoteRole,
  };
}

// FUTURA EXTENSIBILIDAD:
// 1. Integración con Supabase Auth:
//    - Sustituir localStorage por sesiones de Supabase
//    - Sincronización automática entre dispositivos
//    - Recuperación de contraseña y verificación de email
//
// 2. Autenticación multi-factor (MFA):
//    - Soporte para autenticación de dos factores
//    - Códigos TOTP y SMS
//    - Gestión de dispositivos de confianza
//
// 3. Autorización avanzada:
//    - Permisos granulares por agente específico
//    - Políticas de acceso basadas en tiempo
//    - Auditoría de accesos y cambios de permisos
//
// 4. Seguridad mejorada:
//    - Encriptación de datos sensibles en localStorage
//    - Timeouts automáticos de sesión
//    - Detección de sesiones sospechosas
//
// 5. Integración con sistemas externos:
//    - OAuth con Google, GitHub, Microsoft
//    - SAML para empresas
//    - LDAP/Active Directory
