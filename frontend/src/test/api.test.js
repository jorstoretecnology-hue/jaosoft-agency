import { describe, it, expect, vi, beforeEach } from "vitest";
import { apiService } from "../services/api.js";

// Mock fetch
global.fetch = vi.fn();

describe("API Service", () => {
  beforeEach(() => {
    fetch.mockClear();
  });

  describe("getUsers", () => {
    it("should fetch users successfully", async () => {
      const mockUsers = {
        users: [
          {
            id: "1",
            username: "testuser",
            email: "test@example.com",
            role: "user",
            is_active: true,
            created_at: "2025-01-01T00:00:00Z",
          },
        ],
      };

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockUsers,
      });

      const result = await apiService.getUsers();

      expect(fetch).toHaveBeenCalledWith(
        "http://localhost:8000/api/generate/jaosoft/users"
      );
      expect(result).toEqual(mockUsers);
    });

    it("should handle API errors", async () => {
      fetch.mockResolvedValueOnce({
        ok: false,
        status: 500,
      });

      await expect(apiService.getUsers()).rejects.toThrow(
        "Error obteniendo usuarios: HTTP error! status: 500"
      );
    });
  });

  describe("createUser", () => {
    it("should create user successfully", async () => {
      const userData = {
        username: "newuser",
        email: "new@example.com",
        password: "password123",
        role: "user",
        metadata: {},
      };

      const mockResponse = {
        success: true,
        message: "Usuario creado exitosamente",
        user_id: "123",
      };

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const result = await apiService.createUser(userData);

      expect(fetch).toHaveBeenCalledWith(
        "http://localhost:8000/api/generate/jaosoft/users",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(userData),
        }
      );
      expect(result).toEqual(mockResponse);
    });

    it("should handle validation errors", async () => {
      const userData = {
        username: "newuser",
        email: "invalid-email",
        password: "123",
        role: "user",
        metadata: {},
      };

      const mockError = {
        error: "Usuario con este email ya existe",
      };

      fetch.mockResolvedValueOnce({
        ok: false,
        status: 400,
        json: async () => mockError,
      });

      await expect(apiService.createUser(userData)).rejects.toThrow(
        "Error creando usuario: Usuario con este email ya existe"
      );
    });
  });

  describe("updateUser", () => {
    it("should update user successfully", async () => {
      const userId = "123";
      const updateData = {
        username: "updateduser",
        email: "updated@example.com",
        role: "admin",
        is_active: true,
      };

      const mockResponse = {
        success: true,
        message: "Usuario actualizado exitosamente",
        user: {
          id: userId,
          username: "updateduser",
          email: "updated@example.com",
          role: "admin",
          is_active: true,
        },
      };

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const result = await apiService.updateUser(userId, updateData);

      expect(fetch).toHaveBeenCalledWith(
        `http://localhost:8000/api/generate/jaosoft/users/${userId}`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(updateData),
        }
      );
      expect(result).toEqual(mockResponse);
    });
  });

  describe("deleteUser", () => {
    it("should delete user successfully", async () => {
      const userId = "123";

      const mockResponse = {
        success: true,
        message: "Usuario desactivado exitosamente",
      };

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const result = await apiService.deleteUser(userId);

      expect(fetch).toHaveBeenCalledWith(
        `http://localhost:8000/api/generate/jaosoft/users/${userId}`,
        {
          method: "DELETE",
        }
      );
      expect(result).toEqual(mockResponse);
    });
  });

  describe("activateUser", () => {
    it("should activate user successfully", async () => {
      const userId = "123";

      const mockResponse = {
        success: true,
        message: "Usuario activado exitosamente",
      };

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockResponse,
      });

      const result = await apiService.activateUser(userId);

      expect(fetch).toHaveBeenCalledWith(
        `http://localhost:8000/api/generate/jaosoft/users/${userId}/activate`,
        {
          method: "POST",
        }
      );
      expect(result).toEqual(mockResponse);
    });
  });
});
