-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 22-12-2025 a las 04:31:01
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `viajes_mejorado`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `destino`
--

CREATE TABLE `destino` (
  `des_id` int(11) NOT NULL,
  `nombre` varchar(254) NOT NULL,
  `descripcion` varchar(254) NOT NULL,
  `actividades` varchar(254) NOT NULL,
  `costo` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `destino`
--

INSERT INTO `destino` (`des_id`, `nombre`, `descripcion`, `actividades`, `costo`) VALUES
(1, 'San Pedro de Atacama', 'Desierto más árido del mundo, turismo astronómico y paisajes únicos', 'Tours astronómicos, Valle de la Luna, Géiseres del Tatio', 15000),
(2, 'Torres del Paine', 'Parque nacional con montañas, lagos y glaciares', 'Senderismo, trekking, fotografía', 20000),
(3, 'Isla de Pascua', 'Isla con patrimonio arqueológico y cultural', 'Tours históricos, museos, playas', 30000),
(4, 'Valparaíso', 'Ciudad puerto con cerros y arte urbano', 'City tour, museos, paseos en ascensor', 10000),
(5, 'Pucón', 'Destino turístico rodeado de volcanes y lagos', 'Rafting, termas, ascenso volcán Villarrica', 18000);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `paqueteturistico`
--

CREATE TABLE `paqueteturistico` (
  `paq_id` int(11) NOT NULL,
  `des_id` int(11) NOT NULL,
  `nombre_paquete` varchar(235) NOT NULL,
  `fecha_inicio` date NOT NULL,
  `fecha_fin` date NOT NULL,
  `precio_total` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `paqueteturistico`
--

INSERT INTO `paqueteturistico` (`paq_id`, `des_id`, `nombre_paquete`, `fecha_inicio`, `fecha_fin`, `precio_total`) VALUES
(1, 1, 'Aventura en el Desierto', '2026-01-10', '2026-01-15', 120000),
(2, 2, 'Trekking Patagonia', '2026-02-05', '2026-02-12', 250000),
(3, 3, 'Cultura Rapa Nui', '2026-03-01', '2026-03-07', 300000),
(4, 4, 'Escapada Cultural', '2026-01-20', '2026-01-23', 80000),
(5, 5, 'Naturaleza y Aventura', '2026-02-18', '2026-02-25', 180000);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reserva`
--

CREATE TABLE `reserva` (
  `res_id` int(11) NOT NULL,
  `paq_id` int(11) NOT NULL,
  `usu_id` int(11) NOT NULL,
  `fecha_reserva` datetime DEFAULT current_timestamp(),
  `cantidad_pax` int(11) NOT NULL,
  `total_reserva` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `reserva`
--

INSERT INTO `reserva` (`res_id`, `paq_id`, `usu_id`, `fecha_reserva`, `cantidad_pax`, `total_reserva`) VALUES
(1, 1, 2, '2025-12-21 21:57:29', 2, 161000),
(2, 5, 3, '2025-12-21 22:05:39', 1, 218500),
(3, 4, 2, '2025-12-21 23:35:08', 2, 195500);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `rol`
--

CREATE TABLE `rol` (
  `rol_id` int(11) NOT NULL,
  `rol_nombre` varchar(30) NOT NULL,
  `descripcion` varchar(254) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `rol`
--

INSERT INTO `rol` (`rol_id`, `rol_nombre`, `descripcion`) VALUES
(1, 'admin', 'Administrador '),
(2, 'cliente', 'Cliente');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `usu_id` int(11) NOT NULL,
  `username` varchar(254) NOT NULL,
  `password_hash` varchar(254) NOT NULL,
  `email` varchar(254) NOT NULL,
  `salt` varchar(254) NOT NULL,
  `nombre_completo` varchar(254) NOT NULL,
  `rol_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`usu_id`, `username`, `password_hash`, `email`, `salt`, `nombre_completo`, `rol_id`) VALUES
(1, 'Josue', 'c08080d644868567689f6fea9d606743c4a37864212e1d5b08d2ad216e0942e6', 'josue@gmail.com', '9d6d5a67c2b72ac6eecc9b52e77b6c31', 'Josue Araya Peschke', 1),
(2, 'Juan', 'c9b7fd278a6d92a5736b14c41c67e624ff125cc3c5b9d659d87e8ca99eb7f054', 'juan@gmail.com', '30d784b411087ffca9c9118699cd4762', 'Juan Pablo Torres', 2),
(3, 'camila.torres', '307063c93cb7f835698f241ccd04c6f3ad4734518e0c82d26f281dacf076ff9d', 'camila.torres@gmail.com', 'ef7458095808c0c086def95641fbe708', 'Camila Torres Rojas', 2),
(4, 'Admin', '3a1d61e7dddfa35b600cc9c2888df09a64c7e5be15989b5558e26d574caa2863', 'admin@gmail.com', '89024e61198b18722ae9f625d51024c6', 'Administrador', 1),
(5, 'diego.munoz', '5bf2a8323211c334833c2a7cbc0e8307d7cebfa30f565d10df369bcfe9b4f9aa', 'diego.munoz@hotmail.com', '7b0f328ab660848dd3e5861a00adb21a', 'Diego Muñoz Fernández', 2),
(6, 'valentina.silva', 'f5d21a6347c61f08c5332d3599a0e058750a58ec3e8d527bae0734caea0825c0', 'valentina.silva@gmail.com', 'f303c4c1d6e0fe2d898033231a4c4e6c', 'Valentina Silva Arancibia', 2),
(7, 'sebastian.reyes', '411c43985ed26929f4d92c7cb7d2b3fc6259698bc70291a5dbd7452eaee3bb58', 'sebastian.reyes@yahoo.com', '615df6187fafca878aa6304b128a0b84', 'Sebastián Reyes Campos', 2),
(8, 'mario.lopez', '960ad0d520ed5f1159bafd094a5a4dacb80c10b74af099b62ea7b44c882825a0', 'maria.lopez@gmail.com', '70ddefd2a7fe94aef2c68a4844a49e20', 'María José López Núñez', 2);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `destino`
--
ALTER TABLE `destino`
  ADD PRIMARY KEY (`des_id`);

--
-- Indices de la tabla `paqueteturistico`
--
ALTER TABLE `paqueteturistico`
  ADD PRIMARY KEY (`paq_id`),
  ADD KEY `FK_PAQUETET_DESTINO` (`des_id`);

--
-- Indices de la tabla `reserva`
--
ALTER TABLE `reserva`
  ADD PRIMARY KEY (`res_id`),
  ADD KEY `FK_RESERVA_PAQUETE` (`paq_id`),
  ADD KEY `FK_RESERVA_USUARIO` (`usu_id`);

--
-- Indices de la tabla `rol`
--
ALTER TABLE `rol`
  ADD PRIMARY KEY (`rol_id`),
  ADD UNIQUE KEY `nombre` (`rol_nombre`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`usu_id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `FK_USUARIO_ROL` (`rol_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `destino`
--
ALTER TABLE `destino`
  MODIFY `des_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `paqueteturistico`
--
ALTER TABLE `paqueteturistico`
  MODIFY `paq_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `reserva`
--
ALTER TABLE `reserva`
  MODIFY `res_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `rol`
--
ALTER TABLE `rol`
  MODIFY `rol_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `usu_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `paqueteturistico`
--
ALTER TABLE `paqueteturistico`
  ADD CONSTRAINT `FK_PAQUETET_DESTINO` FOREIGN KEY (`des_id`) REFERENCES `destino` (`des_id`);

--
-- Filtros para la tabla `reserva`
--
ALTER TABLE `reserva`
  ADD CONSTRAINT `FK_RESERVA_PAQUETE` FOREIGN KEY (`paq_id`) REFERENCES `paqueteturistico` (`paq_id`),
  ADD CONSTRAINT `FK_RESERVA_USUARIO` FOREIGN KEY (`usu_id`) REFERENCES `usuario` (`usu_id`);

--
-- Filtros para la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD CONSTRAINT `FK_USUARIO_ROL` FOREIGN KEY (`rol_id`) REFERENCES `rol` (`rol_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
