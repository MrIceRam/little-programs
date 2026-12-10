-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: coffee
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `coffee`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `coffee` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `coffee`;

--
-- Table structure for table `brak`
--

DROP TABLE IF EXISTS `brak`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `brak` (
  `id` int NOT NULL AUTO_INCREMENT,
  `info` varchar(45) DEFAULT NULL,
  `size` int DEFAULT NULL,
  `product_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `product_id` (`product_id`),
  CONSTRAINT `brak_ibfk_1` FOREIGN KEY (`product_id`) REFERENCES `product` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `brak`
--

LOCK TABLES `brak` WRITE;
/*!40000 ALTER TABLE `brak` DISABLE KEYS */;
INSERT INTO `brak` VALUES (1,'порван мешок, зерно отсырело',15,1),(2,'плесень на зернах',10,3),(3,'много битых зерен',6,4),(4,'посторонний запах',4,5),(5,NULL,2,6);
/*!40000 ALTER TABLE `brak` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cooking`
--

DROP TABLE IF EXISTS `cooking`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cooking` (
  `idcooking` int NOT NULL AUTO_INCREMENT,
  `product_id` int NOT NULL,
  `quantity_kg` int DEFAULT NULL,
  PRIMARY KEY (`idcooking`),
  KEY `product_id` (`product_id`),
  CONSTRAINT `cooking_ibfk_1` FOREIGN KEY (`product_id`) REFERENCES `product` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cooking`
--

LOCK TABLES `cooking` WRITE;
/*!40000 ALTER TABLE `cooking` DISABLE KEYS */;
INSERT INTO `cooking` VALUES (1,1,120),(2,3,100),(3,4,90),(4,1,50),(5,2,40);
/*!40000 ALTER TABLE `cooking` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `delivery`
--

DROP TABLE IF EXISTS `delivery`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `delivery` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_id` int NOT NULL,
  `time` datetime NOT NULL,
  `location` varchar(45) NOT NULL,
  `ready_product_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `order_id` (`order_id`),
  KEY `ready_product_id` (`ready_product_id`),
  CONSTRAINT `delivery_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `order` (`id`),
  CONSTRAINT `delivery_ibfk_2` FOREIGN KEY (`ready_product_id`) REFERENCES `ready_product` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `delivery`
--

LOCK TABLES `delivery` WRITE;
/*!40000 ALTER TABLE `delivery` DISABLE KEYS */;
INSERT INTO `delivery` VALUES (1,1,'2026-10-13 07:30:00','Москва, ул. Ленина, 10',1),(2,2,'2026-10-13 08:10:00','Москва, ул. Мира, 25',2),(3,3,'2026-10-14 09:00:00','Химки, ул. Садовая, 3',3),(4,4,'2026-10-14 12:40:00','Люберцы, ул. Парковая, 7',4),(5,5,'2026-10-15 07:15:00','Москва, ул. Лесная, 14',1);
/*!40000 ALTER TABLE `delivery` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `delivery_to`
--

DROP TABLE IF EXISTS `delivery_to`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `delivery_to` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(45) NOT NULL,
  `quantity_kg` int NOT NULL,
  `time` datetime NOT NULL,
  `from_location` varchar(45) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `delivery_to`
--

LOCK TABLES `delivery_to` WRITE;
/*!40000 ALTER TABLE `delivery_to` DISABLE KEYS */;
INSERT INTO `delivery_to` VALUES (1,'ООО Кофе Импорт',500,'2026-10-05 08:30:00','Бразилия'),(2,'ООО Зерно Трейд',300,'2026-10-05 10:15:00','Колумбия'),(3,'ООО Южный порт',150,'2026-10-06 09:00:00','Эфиопия'),(4,'ООО Восток Импорт',80,'2026-10-06 11:40:00','Вьетнам'),(5,'ООО Кофейный двор',20,'2026-10-07 13:05:00','Индия');
/*!40000 ALTER TABLE `delivery_to` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `logi`
--

DROP TABLE IF EXISTS `logi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `logi` (
  `id` int NOT NULL AUTO_INCREMENT,
  `delivery_id` int NOT NULL,
  `time` datetime DEFAULT NULL,
  `info` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `delivery_id` (`delivery_id`),
  CONSTRAINT `logi_ibfk_1` FOREIGN KEY (`delivery_id`) REFERENCES `delivery` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `logi`
--

LOCK TABLES `logi` WRITE;
/*!40000 ALTER TABLE `logi` DISABLE KEYS */;
INSERT INTO `logi` VALUES (1,1,'2026-10-13 07:35:00','выезд: Шершнев Алексей Русланович'),(2,1,'2026-10-13 09:10:00','доставлено: Шершнев Алексей Русланович'),(3,2,'2026-10-13 10:05:00','доставлено: Шпакович Николай Янович'),(4,3,'2026-10-14 10:20:00','доставлено: Яременко Иван Анатольевич'),(5,4,NULL,'в пути: Семагина Алина Александровна'),(6,5,'2026-10-15 07:20:00','выезд: Шершнев Алексей Русланович');
/*!40000 ALTER TABLE `logi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `order`
--

DROP TABLE IF EXISTS `order`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `order` (
  `id` int NOT NULL AUTO_INCREMENT,
  `time` datetime NOT NULL,
  `info` varchar(45) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `order`
--

LOCK TABLES `order` WRITE;
/*!40000 ALTER TABLE `order` DISABLE KEYS */;
INSERT INTO `order` VALUES (1,'2026-10-12 09:00:00','Абрамова Виктория Владимировна, 150 пакетов'),(2,'2026-10-12 11:30:00','Астарханов Алим Гаджимурадович, 200 пакетов'),(3,'2026-10-13 10:00:00','Будаев Ярослав Андреевич, 80 пакетов'),(4,'2026-10-13 15:20:00','Бызин Григорий Максимович, 120 пакетов'),(5,'2026-10-14 08:45:00','Васильев Иван Ильич, 100 пакетов'),(6,'2026-10-14 12:10:00','Гейн Андрей Владимирович, 40 пакетов'),(7,'2026-10-15 09:30:00','Григорьев Антон Евгеньевич, 30 пакетов'),(8,'2026-10-15 14:00:00','Гусейнов Артём Яшарович, 25 пакетов'),(9,'2026-10-16 10:15:00','Дедков Никита Дмитриевич, 50 пакетов'),(10,'2026-10-16 16:40:00','Демидов Константин Андреевич, 20 пакетов'),(11,'2026-10-17 09:05:00','Жилина Карина Самуровна, 35 пакетов'),(12,'2026-10-17 13:25:00','Иванов Никита Александрович, 45 пакетов'),(13,'2026-10-19 08:50:00','Ивашова Мария Дмитриевна, 30 пакетов'),(14,'2026-10-19 11:20:00','Изотов Сергей Максимович, 25 пакетов'),(15,'2026-10-19 15:45:00','Иргит Александр Николаевич, 40 пакетов'),(16,'2026-10-20 09:40:00','Логачёв Егор Андреевич, 20 пакетов'),(17,'2026-10-20 12:55:00','Насуров Ильяс Арсенович, 30 пакетов'),(18,'2026-10-21 10:30:00','Новиков Константин Сергеевич, 50 пакетов'),(19,'2026-10-21 14:15:00','Оськин Владислав Андреевич, 25 пакетов'),(20,'2026-10-22 09:10:00','Рахмедов Дамир Рустемович, 35 пакетов'),(21,'2026-10-22 13:35:00','Романенко Алина Олеговна, 40 пакетов');
/*!40000 ALTER TABLE `order` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `package`
--

DROP TABLE IF EXISTS `package`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `package` (
  `id` int NOT NULL AUTO_INCREMENT,
  `cooking_idcooking` int NOT NULL,
  `quantity` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `cooking_idcooking` (`cooking_idcooking`),
  CONSTRAINT `package_ibfk_1` FOREIGN KEY (`cooking_idcooking`) REFERENCES `cooking` (`idcooking`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `package`
--

LOCK TABLES `package` WRITE;
/*!40000 ALTER TABLE `package` DISABLE KEYS */;
INSERT INTO `package` VALUES (1,1,400),(2,2,330),(3,3,300),(4,4,165),(5,5,130);
/*!40000 ALTER TABLE `package` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pasport`
--

DROP TABLE IF EXISTS `pasport`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pasport` (
  `id` int NOT NULL AUTO_INCREMENT,
  `info` varchar(45) NOT NULL,
  `cooking_idcooking` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `cooking_idcooking` (`cooking_idcooking`),
  CONSTRAINT `pasport_ibfk_1` FOREIGN KEY (`cooking_idcooking`) REFERENCES `cooking` (`idcooking`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pasport`
--

LOCK TABLES `pasport` WRITE;
/*!40000 ALTER TABLE `pasport` DISABLE KEYS */;
INSERT INTO `pasport` VALUES (1,'Арабика Сантос, партия 1, по ГОСТ',1),(2,'Арабика Супремо, партия 2, по ГОСТ',2),(3,'Арабика Сидамо, партия 3, по ГОСТ',3),(4,'Арабика Сантос, партия 4, по ГОСТ',4),(5,'Робуста Конилон, партия 5, по ГОСТ',5);
/*!40000 ALTER TABLE `pasport` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `product`
--

DROP TABLE IF EXISTS `product`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `product` (
  `id` int NOT NULL AUTO_INCREMENT,
  `delivery_to_id` int NOT NULL,
  `name` varchar(45) NOT NULL,
  `info` varchar(45) NOT NULL,
  `size` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `delivery_to_id` (`delivery_to_id`),
  CONSTRAINT `product_ibfk_1` FOREIGN KEY (`delivery_to_id`) REFERENCES `delivery_to` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `product`
--

LOCK TABLES `product` WRITE;
/*!40000 ALTER TABLE `product` DISABLE KEYS */;
INSERT INTO `product` VALUES (1,1,'Арабика Сантос','сухая обработка',300),(2,1,'Робуста Конилон','сухая обработка',200),(3,2,'Арабика Супремо','мытая обработка',300),(4,3,'Арабика Сидамо','мытая обработка',150),(5,4,'Робуста Вьетнам','сухая обработка',80),(6,5,'Робуста Черри','сухая обработка',20);
/*!40000 ALTER TABLE `product` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ready_product`
--

DROP TABLE IF EXISTS `ready_product`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ready_product` (
  `id` int NOT NULL AUTO_INCREMENT,
  `ready_status` varchar(10) NOT NULL,
  `quantity` int NOT NULL,
  `package_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `package_id` (`package_id`),
  CONSTRAINT `ready_product_ibfk_1` FOREIGN KEY (`package_id`) REFERENCES `package` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ready_product`
--

LOCK TABLES `ready_product` WRITE;
/*!40000 ALTER TABLE `ready_product` DISABLE KEYS */;
INSERT INTO `ready_product` VALUES (1,'готов',400,1),(2,'готов',330,2),(3,'готов',300,3),(4,'готов',165,4),(5,'не готов',130,5);
/*!40000 ALTER TABLE `ready_product` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed
