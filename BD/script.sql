DROP DATABASE IF EXISTS clinica;
CREATE DATABASE clinica;
USE clinica;

-- Tabla de usuarios
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(15) NOT NULL,
    password VARCHAR(100) NOT NULL,
    rol ENUM('usuario','admin') DEFAULT 'usuario'
);

-- Tabla de turnos
CREATE TABLE turnos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    estado ENUM('pendiente','aceptado','rechazado','atendido','cancelado') DEFAULT 'pendiente',
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

-- Crear admin por defecto
INSERT INTO usuarios (nombre, telefono, password, rol) VALUES ('Admin', '+56912345678', 'admin123', 'admin');