<template>
  <div class="sidebar">
    <div class="logo">BookingEstilista</div>
    <nav>
      <router-link to="/dashboard">Dashboard</router-link>
      <router-link to="/appointments">Citas</router-link>
      <router-link to="/clients">Clientes</router-link>
      <router-link to="/settings">Configuración</router-link>
    </nav>
  </div>
</template>

<style>
.sidebar {
  width: 240px;
  background: #2c3e50;
  color: white;
  padding: 20px;
  height: 100vh;
}
.logo {
  font-size: 1.5rem;
  font-weight: bold;
  margin-bottom: 30px;
}
nav a {
  display: block;
  color: #ecf0f1;
  text-decoration: none;
  padding: 10px 15px;
  margin: 5px 0;
  border-radius: 5px;
}
nav a:hover, nav a.router-link-active {
  background: #34495e;
}
</style>