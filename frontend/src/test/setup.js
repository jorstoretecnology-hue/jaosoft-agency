import { beforeAll } from "vitest";

// Configuración global para los tests
beforeAll(() => {
  // Mock de fetch para tests
  global.fetch = vi.fn();

  // Mock de console methods para evitar ruido en tests
  global.console = {
    ...console,
    log: vi.fn(),
    warn: vi.fn(),
    error: vi.fn(),
  };
});
