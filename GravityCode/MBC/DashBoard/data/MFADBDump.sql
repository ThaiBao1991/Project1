-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: mfadb_main
-- ------------------------------------------------------
-- Server version	8.4.7

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `mfadb_main`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `mfadb_main` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `mfadb_main`;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=253 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_main_customuser_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_main_customuser_id` FOREIGN KEY (`user_id`) REFERENCES `main_customuser` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=406 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_apscheduler_djangojob`
--

DROP TABLE IF EXISTS `django_apscheduler_djangojob`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_apscheduler_djangojob` (
  `id` varchar(255) NOT NULL,
  `next_run_time` datetime(6) DEFAULT NULL,
  `job_state` longblob NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_apscheduler_djangojob_next_run_time_2f022619` (`next_run_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_apscheduler_djangojobexecution`
--

DROP TABLE IF EXISTS `django_apscheduler_djangojobexecution`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_apscheduler_djangojobexecution` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `status` varchar(50) NOT NULL,
  `run_time` datetime(6) NOT NULL,
  `duration` decimal(15,2) DEFAULT NULL,
  `finished` decimal(15,2) DEFAULT NULL,
  `exception` varchar(1000) DEFAULT NULL,
  `traceback` longtext,
  `job_id` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_job_executions` (`job_id`,`run_time`),
  KEY `django_apscheduler_djangojobexecution_run_time_16edd96b` (`run_time`),
  CONSTRAINT `django_apscheduler_djangojobexecution_job_id_daf5090a_fk` FOREIGN KEY (`job_id`) REFERENCES `django_apscheduler_djangojob` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1046 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=64 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=50 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_autoequipsupplyprofile`
--

DROP TABLE IF EXISTS `list_autoequipsupplyprofile`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_autoequipsupplyprofile` (
  `auto_equip_supply_profile` int NOT NULL AUTO_INCREMENT,
  `position_index` int NOT NULL,
  `position_name` varchar(100) DEFAULT NULL,
  `auto_supply_type_id` int NOT NULL,
  `equipment_id` varchar(20) NOT NULL,
  PRIMARY KEY (`auto_equip_supply_profile`),
  UNIQUE KEY `list_autoequipsupplyprof_equipment_id_position_in_5c816220_uniq` (`equipment_id`,`position_index`),
  KEY `list_autoequipsupply_auto_supply_type_id_86714d66_fk_list_auto` (`auto_supply_type_id`),
  CONSTRAINT `list_autoequipsupply_auto_supply_type_id_86714d66_fk_list_auto` FOREIGN KEY (`auto_supply_type_id`) REFERENCES `list_autosupplytype` (`auto_supply_type_id`),
  CONSTRAINT `list_autoequipsupply_equipment_id_6c713b66_fk_list_equi` FOREIGN KEY (`equipment_id`) REFERENCES `list_equipment` (`equipment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_autosupplypart`
--

DROP TABLE IF EXISTS `list_autosupplypart`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_autosupplypart` (
  `auto_supply_part_id` int NOT NULL AUTO_INCREMENT,
  `part_cd` varchar(30) NOT NULL,
  `container_spec` double NOT NULL,
  `part_unit` varchar(20) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `auto_supply_type_id` int NOT NULL,
  PRIMARY KEY (`auto_supply_part_id`),
  UNIQUE KEY `list_autosupplypart_part_cd_auto_supply_type_id_38208c3f_uniq` (`part_cd`,`auto_supply_type_id`),
  KEY `list_autosupplypart_auto_supply_type_id_4b1d15ec_fk_list_auto` (`auto_supply_type_id`),
  CONSTRAINT `list_autosupplypart_auto_supply_type_id_4b1d15ec_fk_list_auto` FOREIGN KEY (`auto_supply_type_id`) REFERENCES `list_autosupplytype` (`auto_supply_type_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_autosupplytype`
--

DROP TABLE IF EXISTS `list_autosupplytype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_autosupplytype` (
  `auto_supply_type_id` int NOT NULL,
  `auto_supply_type_name` varchar(30) NOT NULL,
  PRIMARY KEY (`auto_supply_type_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_dashboardtimelinesetting`
--

DROP TABLE IF EXISTS `list_dashboardtimelinesetting`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_dashboardtimelinesetting` (
  `timeline_id` int NOT NULL AUTO_INCREMENT,
  `time_line` time(6) NOT NULL,
  `sort_no` smallint NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_next_date` tinyint(1) NOT NULL,
  `shift_id` varchar(20) NOT NULL,
  PRIMARY KEY (`timeline_id`),
  UNIQUE KEY `list_dashboardtimelinesetting_shift_id_time_line_e0b99de2_uniq` (`shift_id`,`time_line`),
  CONSTRAINT `list_dashboardtimeli_shift_id_94e4407d_fk_list_shif` FOREIGN KEY (`shift_id`) REFERENCES `list_shift` (`shift_id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_department`
--

DROP TABLE IF EXISTS `list_department`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_department` (
  `department_id` varchar(20) NOT NULL,
  `department_name_vn` varchar(100) DEFAULT NULL,
  `department_name_en` varchar(100) NOT NULL,
  `department_name_jp` varchar(100) DEFAULT NULL,
  `department_name_cn` varchar(100) DEFAULT NULL,
  `department_name_zz` varchar(100) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `lft` int unsigned NOT NULL,
  `rght` int unsigned NOT NULL,
  `tree_id` int unsigned NOT NULL,
  `mptt_level` int unsigned NOT NULL,
  `parent_id` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`department_id`),
  KEY `list_department_tree_id_7c6c72f5` (`tree_id`),
  KEY `list_department_parent_id_7fee23d8` (`parent_id`),
  CONSTRAINT `list_department_parent_id_7fee23d8_fk_list_depa` FOREIGN KEY (`parent_id`) REFERENCES `list_department` (`department_id`),
  CONSTRAINT `list_department_chk_1` CHECK ((`lft` >= 0)),
  CONSTRAINT `list_department_chk_2` CHECK ((`rght` >= 0)),
  CONSTRAINT `list_department_chk_3` CHECK ((`tree_id` >= 0)),
  CONSTRAINT `list_department_chk_4` CHECK ((`mptt_level` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_equipment`
--

DROP TABLE IF EXISTS `list_equipment`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_equipment` (
  `equipment_id` varchar(20) NOT NULL,
  `equipment_plc_cd` varchar(20) NOT NULL,
  `equipment_name_vn` varchar(100) DEFAULT NULL,
  `equipment_name_en` varchar(100) DEFAULT NULL,
  `equipment_name_jp` varchar(100) DEFAULT NULL,
  `equipment_name_cn` varchar(100) DEFAULT NULL,
  `equipment_name_zz` varchar(100) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `sort_no` smallint NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_calculate_a` tinyint(1) NOT NULL,
  `is_calculate_p` tinyint(1) NOT NULL,
  `is_calculate_q` tinyint(1) NOT NULL,
  `is_have_scrap` tinyint(1) NOT NULL,
  `is_calculate_qty` tinyint(1) NOT NULL,
  `is_winding_equip` tinyint(1) NOT NULL,
  `standard_rate` double NOT NULL,
  `is_calculate_motor` tinyint(1) NOT NULL,
  `is_calculate_rotor` tinyint(1) NOT NULL,
  `is_calculate_housing` tinyint(1) NOT NULL,
  `is_calculate_endbell` tinyint(1) NOT NULL,
  `equipmentgroup_id` int DEFAULT NULL,
  PRIMARY KEY (`equipment_id`),
  UNIQUE KEY `equipment_plc_cd` (`equipment_plc_cd`),
  KEY `list_equipment_equipmentgroup_id_d38a3928_fk_list_equi` (`equipmentgroup_id`),
  CONSTRAINT `list_equipment_equipmentgroup_id_d38a3928_fk_list_equi` FOREIGN KEY (`equipmentgroup_id`) REFERENCES `list_equipmentgroup` (`equipment_group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_equipmenterror`
--

DROP TABLE IF EXISTS `list_equipmenterror`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_equipmenterror` (
  `error_id` int NOT NULL AUTO_INCREMENT,
  `error_cd` int NOT NULL,
  `error_name_vn` varchar(200) DEFAULT NULL,
  `error_name_en` varchar(200) NOT NULL,
  `error_name_jp` varchar(200) DEFAULT NULL,
  `error_name_cn` varchar(200) DEFAULT NULL,
  `error_name_zz` varchar(200) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `equipment_id` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`error_id`),
  KEY `list_equipmenterror_equipment_id_8a2e82b7_fk_list_equi` (`equipment_id`),
  CONSTRAINT `list_equipmenterror_equipment_id_8a2e82b7_fk_list_equi` FOREIGN KEY (`equipment_id`) REFERENCES `list_equipment` (`equipment_id`)
) ENGINE=InnoDB AUTO_INCREMENT=4181 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_equipmentgroup`
--

DROP TABLE IF EXISTS `list_equipmentgroup`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_equipmentgroup` (
  `equipment_group_id` int NOT NULL,
  `equipment_group_name` varchar(100) DEFAULT NULL,
  `sort_no` smallint NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  PRIMARY KEY (`equipment_group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_equipmentstatustype`
--

DROP TABLE IF EXISTS `list_equipmentstatustype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_equipmentstatustype` (
  `status_id` varchar(20) NOT NULL,
  `status_name_vn` varchar(100) DEFAULT NULL,
  `status_name_en` varchar(100) NOT NULL,
  `status_name_jp` varchar(100) DEFAULT NULL,
  `status_name_cn` varchar(100) DEFAULT NULL,
  `status_name_zz` varchar(100) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  PRIMARY KEY (`status_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_labelgroup`
--

DROP TABLE IF EXISTS `list_labelgroup`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_labelgroup` (
  `label_group_id` varchar(30) NOT NULL,
  `label_group_description` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`label_group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_labelsetting`
--

DROP TABLE IF EXISTS `list_labelsetting`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_labelsetting` (
  `label_id` varchar(30) NOT NULL,
  `label_name_vn` varchar(200) DEFAULT NULL,
  `label_name_en` varchar(200) DEFAULT NULL,
  `label_name_jp` varchar(200) DEFAULT NULL,
  `label_name_cn` varchar(200) DEFAULT NULL,
  `label_name_zz` varchar(200) DEFAULT NULL,
  `option_value` varchar(50) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `sort_no` smallint NOT NULL,
  `label_group_type_id` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`label_id`),
  KEY `list_labelsetting_label_group_type_id_d3f417aa_fk_list_labe` (`label_group_type_id`),
  CONSTRAINT `list_labelsetting_label_group_type_id_d3f417aa_fk_list_labe` FOREIGN KEY (`label_group_type_id`) REFERENCES `list_labelgroup` (`label_group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_language`
--

DROP TABLE IF EXISTS `list_language`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_language` (
  `language_id` varchar(10) NOT NULL,
  `language_name` varchar(100) NOT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_display` tinyint(1) NOT NULL,
  `sort_no` smallint NOT NULL,
  PRIMARY KEY (`language_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_line`
--

DROP TABLE IF EXISTS `list_line`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_line` (
  `line_id` varchar(20) NOT NULL,
  `ip_address` char(39) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_request_amr` tinyint(1) NOT NULL,
  `is_use_alarm_light` tinyint(1) NOT NULL,
  `line_type` varchar(5) DEFAULT NULL,
  `prod_target_qty` int NOT NULL,
  `design_cap_qty` int NOT NULL,
  `prod_cap_qty` int NOT NULL,
  `winding_equip_qty` int NOT NULL,
  `is_maintenance` tinyint(1) NOT NULL,
  `sort_no` smallint NOT NULL,
  `department_id` varchar(20) NOT NULL,
  `a_standard_parameter` double NOT NULL,
  `p_standard_parameter` double NOT NULL,
  `q_standard_parameter` double NOT NULL,
  `limit_pause_per_hour` int NOT NULL,
  PRIMARY KEY (`line_id`),
  KEY `list_line_department_id_68abcc50_fk_list_depa` (`department_id`),
  CONSTRAINT `list_line_department_id_68abcc50_fk_list_depa` FOREIGN KEY (`department_id`) REFERENCES `list_department` (`department_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_line_line_break_times`
--

DROP TABLE IF EXISTS `list_line_line_break_times`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_line_line_break_times` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `line_id` varchar(20) NOT NULL,
  `linebreaktime_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `list_line_line_break_tim_line_id_linebreaktime_id_3aa3a2d7_uniq` (`line_id`,`linebreaktime_id`),
  KEY `list_line_line_break_linebreaktime_id_6e3833ac_fk_list_line` (`linebreaktime_id`),
  CONSTRAINT `list_line_line_break_linebreaktime_id_6e3833ac_fk_list_line` FOREIGN KEY (`linebreaktime_id`) REFERENCES `list_linebreaktime` (`line_break_time_id`),
  CONSTRAINT `list_line_line_break_times_line_id_3a54a14f_fk_list_line_line_id` FOREIGN KEY (`line_id`) REFERENCES `list_line` (`line_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_linebreaktime`
--

DROP TABLE IF EXISTS `list_linebreaktime`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_linebreaktime` (
  `line_break_time_id` int NOT NULL AUTO_INCREMENT,
  `line_break_time_name` varchar(50) DEFAULT NULL,
  `start_time` time(6) NOT NULL,
  `end_time` time(6) NOT NULL,
  `line_event_type_id` int NOT NULL,
  `shift_id` varchar(20) NOT NULL,
  PRIMARY KEY (`line_break_time_id`),
  KEY `list_linebreaktime_line_event_type_id_9b4eeb48_fk_list_line` (`line_event_type_id`),
  KEY `list_linebreaktime_shift_id_03f9837c_fk_list_shift_shift_id` (`shift_id`),
  CONSTRAINT `list_linebreaktime_line_event_type_id_9b4eeb48_fk_list_line` FOREIGN KEY (`line_event_type_id`) REFERENCES `list_lineeventtype` (`line_event_type_id`),
  CONSTRAINT `list_linebreaktime_shift_id_03f9837c_fk_list_shift_shift_id` FOREIGN KEY (`shift_id`) REFERENCES `list_shift` (`shift_id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_lineeventtype`
--

DROP TABLE IF EXISTS `list_lineeventtype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_lineeventtype` (
  `line_event_type_id` int NOT NULL,
  `line_event_type_name_vn` varchar(100) DEFAULT NULL,
  `line_event_type_name_en` varchar(100) NOT NULL,
  `line_event_type_name_jp` varchar(100) DEFAULT NULL,
  `line_event_type_name_cn` varchar(100) DEFAULT NULL,
  `line_event_type_name_zz` varchar(100) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `sort_no` smallint NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  PRIMARY KEY (`line_event_type_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_linespecification`
--

DROP TABLE IF EXISTS `list_linespecification`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_linespecification` (
  `line_spec_id` bigint NOT NULL AUTO_INCREMENT,
  `equipment_qty` int NOT NULL,
  `group_spm_rate` double NOT NULL,
  `equipmentgroup_id` int NOT NULL,
  `line_id` varchar(20) NOT NULL,
  PRIMARY KEY (`line_spec_id`),
  KEY `list_linespecificati_equipmentgroup_id_71ba4c0b_fk_list_equi` (`equipmentgroup_id`),
  KEY `list_linespecification_line_id_1037d356_fk_list_line_line_id` (`line_id`),
  CONSTRAINT `list_linespecificati_equipmentgroup_id_71ba4c0b_fk_list_equi` FOREIGN KEY (`equipmentgroup_id`) REFERENCES `list_equipmentgroup` (`equipment_group_id`),
  CONSTRAINT `list_linespecification_line_id_1037d356_fk_list_line_line_id` FOREIGN KEY (`line_id`) REFERENCES `list_line` (`line_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_meansurespecification`
--

DROP TABLE IF EXISTS `list_meansurespecification`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_meansurespecification` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `part_cd` varchar(30) NOT NULL,
  `limit_min` double DEFAULT NULL,
  `limit_max` double DEFAULT NULL,
  `meansuretypes_id` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `list_meansurespecificati_meansuretypes_id_part_cd_7b61a6a9_uniq` (`meansuretypes_id`,`part_cd`),
  CONSTRAINT `list_meansurespecifi_meansuretypes_id_70757a41_fk_list_mean` FOREIGN KEY (`meansuretypes_id`) REFERENCES `list_meansuretype` (`meansure_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_meansuretype`
--

DROP TABLE IF EXISTS `list_meansuretype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_meansuretype` (
  `meansure_id` varchar(20) NOT NULL,
  `meansure_name_vn` varchar(100) DEFAULT NULL,
  `meansure_name_en` varchar(100) NOT NULL,
  `meansure_name_jp` varchar(100) DEFAULT NULL,
  `meansure_name_cn` varchar(100) DEFAULT NULL,
  `meansure_name_zz` varchar(100) DEFAULT NULL,
  `meansure_unit` varchar(20) DEFAULT NULL,
  `meansure_warning_limit` double DEFAULT NULL,
  `meansure_overhead_limit` double DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `source_data_type` varchar(5) NOT NULL,
  `is_need_cal_avg` tinyint(1) NOT NULL,
  `is_need_cal_per_prod_qty` tinyint(1) NOT NULL,
  `sort_no` int DEFAULT NULL,
  PRIMARY KEY (`meansure_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_menusetting`
--

DROP TABLE IF EXISTS `list_menusetting`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_menusetting` (
  `menu_id` int NOT NULL AUTO_INCREMENT,
  `menu_name_vn` varchar(200) DEFAULT NULL,
  `menu_name_en` varchar(200) NOT NULL,
  `menu_name_jp` varchar(200) DEFAULT NULL,
  `menu_name_cn` varchar(200) DEFAULT NULL,
  `menu_name_zz` varchar(200) DEFAULT NULL,
  `action_name` varchar(200) DEFAULT NULL,
  `sort_no` int NOT NULL,
  `lft` int unsigned NOT NULL,
  `rght` int unsigned NOT NULL,
  `tree_id` int unsigned NOT NULL,
  `mptt_level` int unsigned NOT NULL,
  `parent_id` int DEFAULT NULL,
  PRIMARY KEY (`menu_id`),
  KEY `list_menusetting_tree_id_ca2dfa58` (`tree_id`),
  KEY `list_menusetting_parent_id_e5bd44b4` (`parent_id`),
  CONSTRAINT `list_menusetting_parent_id_e5bd44b4_fk_list_menusetting_menu_id` FOREIGN KEY (`parent_id`) REFERENCES `list_menusetting` (`menu_id`),
  CONSTRAINT `list_menusetting_chk_1` CHECK ((`lft` >= 0)),
  CONSTRAINT `list_menusetting_chk_2` CHECK ((`rght` >= 0)),
  CONSTRAINT `list_menusetting_chk_3` CHECK ((`tree_id` >= 0)),
  CONSTRAINT `list_menusetting_chk_4` CHECK ((`mptt_level` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_menusetting_groups`
--

DROP TABLE IF EXISTS `list_menusetting_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_menusetting_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `menusetting_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `list_menusetting_groups_menusetting_id_group_id_82cdd01b_uniq` (`menusetting_id`,`group_id`),
  KEY `list_menusetting_groups_group_id_c9f0e877_fk_auth_group_id` (`group_id`),
  CONSTRAINT `list_menusetting_gro_menusetting_id_f0ef9c16_fk_list_menu` FOREIGN KEY (`menusetting_id`) REFERENCES `list_menusetting` (`menu_id`),
  CONSTRAINT `list_menusetting_groups_group_id_c9f0e877_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=27 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_parametertype`
--

DROP TABLE IF EXISTS `list_parametertype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_parametertype` (
  `parameter_id` varchar(20) NOT NULL,
  `parameter_name_vn` varchar(100) DEFAULT NULL,
  `parameter_name_en` varchar(100) NOT NULL,
  `parameter_name_jp` varchar(100) DEFAULT NULL,
  `parameter_name_cn` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `data_type` varchar(5) NOT NULL,
  `sort_no` int DEFAULT NULL,
  PRIMARY KEY (`parameter_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_scraptype`
--

DROP TABLE IF EXISTS `list_scraptype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_scraptype` (
  `scrap_type_id` varchar(20) NOT NULL,
  `scrap_type_name_vn` varchar(100) DEFAULT NULL,
  `scrap_type_name_en` varchar(100) NOT NULL,
  `scrap_type_name_jp` varchar(100) DEFAULT NULL,
  `scrap_type_name_cn` varchar(100) DEFAULT NULL,
  `scrap_type_name_zz` varchar(100) DEFAULT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `equipment_id` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`scrap_type_id`),
  KEY `list_scraptype_equipment_id_9b213d54_fk_list_equi` (`equipment_id`),
  CONSTRAINT `list_scraptype_equipment_id_9b213d54_fk_list_equi` FOREIGN KEY (`equipment_id`) REFERENCES `list_equipment` (`equipment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_shift`
--

DROP TABLE IF EXISTS `list_shift`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_shift` (
  `shift_id` varchar(20) NOT NULL,
  `shift_name_vn` varchar(100) DEFAULT NULL,
  `shift_name_en` varchar(100) NOT NULL,
  `shift_name_jp` varchar(100) DEFAULT NULL,
  `shift_name_cn` varchar(100) DEFAULT NULL,
  `shift_name_zz` varchar(100) DEFAULT NULL,
  `default_from_time1` time(6) DEFAULT NULL,
  `default_to_time1` time(6) DEFAULT NULL,
  `default_from_time2` time(6) DEFAULT NULL,
  `default_to_time2` time(6) DEFAULT NULL,
  `standard_work_from_time1` time(6) DEFAULT NULL,
  `standard_work_to_time1` time(6) DEFAULT NULL,
  `standard_work_from_time2` time(6) DEFAULT NULL,
  `standard_work_to_time2` time(6) DEFAULT NULL,
  `receive_data_from_time1` time(6) DEFAULT NULL,
  `receive_data_to_time1` time(6) DEFAULT NULL,
  `receive_data_from_time2` time(6) DEFAULT NULL,
  `receive_data_to_time2` time(6) DEFAULT NULL,
  `before_start_minute` int NOT NULL,
  `after_end_minute` int NOT NULL,
  `remark` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `sort_no` smallint NOT NULL,
  PRIMARY KEY (`shift_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_standardequipmentdetail`
--

DROP TABLE IF EXISTS `list_standardequipmentdetail`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_standardequipmentdetail` (
  `standard_equipment_detail_id` int NOT NULL AUTO_INCREMENT,
  `equipment_plc_cd` varchar(200) NOT NULL,
  `standard_id` int NOT NULL,
  PRIMARY KEY (`standard_equipment_detail_id`),
  UNIQUE KEY `list_standardequipmentde_standard_id_equipment_pl_ec185125_uniq` (`standard_id`,`equipment_plc_cd`),
  CONSTRAINT `list_standardequipme_standard_id_a67b0c94_fk_list_stan` FOREIGN KEY (`standard_id`) REFERENCES `list_standardset` (`standard_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_standardprocessdetail`
--

DROP TABLE IF EXISTS `list_standardprocessdetail`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_standardprocessdetail` (
  `standard_process_detail_id` int NOT NULL AUTO_INCREMENT,
  `process_cd` varchar(30) NOT NULL,
  `process_name_vn` varchar(200) NOT NULL,
  `process_name_en` varchar(200) NOT NULL,
  `process_name_jp` varchar(200) NOT NULL,
  `process_name_cn` varchar(200) NOT NULL,
  `process_name_zz` varchar(200) NOT NULL,
  `standard_id` int NOT NULL,
  PRIMARY KEY (`standard_process_detail_id`),
  KEY `list_standardprocess_standard_id_d77c0250_fk_list_stan` (`standard_id`),
  CONSTRAINT `list_standardprocess_standard_id_d77c0250_fk_list_stan` FOREIGN KEY (`standard_id`) REFERENCES `list_standardset` (`standard_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_standardset`
--

DROP TABLE IF EXISTS `list_standardset`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_standardset` (
  `standard_id` int NOT NULL AUTO_INCREMENT,
  `cp_standard_code` varchar(30) NOT NULL,
  `mmk_standard_code` varchar(30) NOT NULL,
  `part_no` varchar(30) DEFAULT NULL,
  `mmk_crew_size` double DEFAULT NULL,
  `vnm_crew_size` double DEFAULT NULL,
  `qty_per_hour` int DEFAULT NULL,
  `compose_date` date DEFAULT NULL,
  `modify_date` date DEFAULT NULL,
  `is_valid` tinyint(1) NOT NULL,
  PRIMARY KEY (`standard_id`),
  UNIQUE KEY `list_standardset_part_no_cp_standard_code_37705d76_uniq` (`part_no`,`cp_standard_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_systemconfig`
--

DROP TABLE IF EXISTS `list_systemconfig`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_systemconfig` (
  `system_config_id` varchar(20) NOT NULL,
  `system_config_description` varchar(100) NOT NULL,
  `system_config_value` varchar(20) NOT NULL,
  PRIMARY KEY (`system_config_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_workcalendar`
--

DROP TABLE IF EXISTS `list_workcalendar`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_workcalendar` (
  `work_calendar_id` varchar(20) NOT NULL,
  `work_calendar_name_vn` varchar(100) DEFAULT NULL,
  `work_calendar_name_en` varchar(100) DEFAULT NULL,
  `work_calendar_name_jp` varchar(100) DEFAULT NULL,
  `work_calendar_name_cn` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  PRIMARY KEY (`work_calendar_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `list_workcalendardetail`
--

DROP TABLE IF EXISTS `list_workcalendardetail`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `list_workcalendardetail` (
  `work_calendar_detail_id` int NOT NULL AUTO_INCREMENT,
  `day_type` varchar(5) NOT NULL,
  `date` date NOT NULL,
  `shift_id` varchar(20) DEFAULT NULL,
  `work_calendar_id` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`work_calendar_detail_id`),
  UNIQUE KEY `list_workcalendardetail_work_calendar_id_date_id_05042fdd_uniq` (`work_calendar_id`,`date`),
  KEY `list_workcalendardetail_shift_id_d2c69d5c_fk_list_shift_shift_id` (`shift_id`),
  CONSTRAINT `list_workcalendardet_work_calendar_id_18bc8947_fk_list_work` FOREIGN KEY (`work_calendar_id`) REFERENCES `list_workcalendar` (`work_calendar_id`),
  CONSTRAINT `list_workcalendardetail_shift_id_d2c69d5c_fk_list_shift_shift_id` FOREIGN KEY (`shift_id`) REFERENCES `list_shift` (`shift_id`)
) ENGINE=InnoDB AUTO_INCREMENT=8757 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_customuser`
--

DROP TABLE IF EXISTS `main_customuser`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_customuser` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `session_key` varchar(40) DEFAULT NULL,
  `employee_code` varchar(10) DEFAULT NULL,
  `is_have_picture` tinyint(1) NOT NULL,
  `work_calendar_id` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  KEY `main_customuser_work_calendar_id_f8d64a2b_fk_list_work` (`work_calendar_id`),
  CONSTRAINT `main_customuser_work_calendar_id_f8d64a2b_fk_list_work` FOREIGN KEY (`work_calendar_id`) REFERENCES `list_workcalendar` (`work_calendar_id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_customuser_departments`
--

DROP TABLE IF EXISTS `main_customuser_departments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_customuser_departments` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `department_id` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `main_customuser_departme_customuser_id_department_b9e371fa_uniq` (`customuser_id`,`department_id`),
  KEY `main_customuser_depa_department_id_f414fc35_fk_list_depa` (`department_id`),
  CONSTRAINT `main_customuser_depa_customuser_id_0f35ad86_fk_main_cust` FOREIGN KEY (`customuser_id`) REFERENCES `main_customuser` (`id`),
  CONSTRAINT `main_customuser_depa_department_id_f414fc35_fk_list_depa` FOREIGN KEY (`department_id`) REFERENCES `list_department` (`department_id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_customuser_groups`
--

DROP TABLE IF EXISTS `main_customuser_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_customuser_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `main_customuser_groups_customuser_id_group_id_8a5023dd_uniq` (`customuser_id`,`group_id`),
  KEY `main_customuser_groups_group_id_8149f607_fk_auth_group_id` (`group_id`),
  CONSTRAINT `main_customuser_grou_customuser_id_13869e25_fk_main_cust` FOREIGN KEY (`customuser_id`) REFERENCES `main_customuser` (`id`),
  CONSTRAINT `main_customuser_groups_group_id_8149f607_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_customuser_lines`
--

DROP TABLE IF EXISTS `main_customuser_lines`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_customuser_lines` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `line_id` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `main_customuser_lines_customuser_id_line_id_c1cb3337_uniq` (`customuser_id`,`line_id`),
  KEY `main_customuser_lines_line_id_b93a3e46_fk_list_line_line_id` (`line_id`),
  CONSTRAINT `main_customuser_line_customuser_id_fc8ba481_fk_main_cust` FOREIGN KEY (`customuser_id`) REFERENCES `main_customuser` (`id`),
  CONSTRAINT `main_customuser_lines_line_id_b93a3e46_fk_list_line_line_id` FOREIGN KEY (`line_id`) REFERENCES `list_line` (`line_id`)
) ENGINE=InnoDB AUTO_INCREMENT=34 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_customuser_user_permissions`
--

DROP TABLE IF EXISTS `main_customuser_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_customuser_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `main_customuser_user_per_customuser_id_permission_06a652d8_uniq` (`customuser_id`,`permission_id`),
  KEY `main_customuser_user_permission_id_38e6f657_fk_auth_perm` (`permission_id`),
  CONSTRAINT `main_customuser_user_customuser_id_34d37f86_fk_main_cust` FOREIGN KEY (`customuser_id`) REFERENCES `main_customuser` (`id`),
  CONSTRAINT `main_customuser_user_permission_id_38e6f657_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `main_groupinfo`
--

DROP TABLE IF EXISTS `main_groupinfo`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_groupinfo` (
  `group_info_id` varchar(10) NOT NULL,
  `group_name_vn` varchar(100) DEFAULT NULL,
  `group_name_en` varchar(100) NOT NULL,
  `group_name_jp` varchar(100) DEFAULT NULL,
  `group_name_cn` varchar(100) DEFAULT NULL,
  `group_name_zz` varchar(100) DEFAULT NULL,
  `group_id` int NOT NULL,
  `group_sortno` int DEFAULT NULL,
  PRIMARY KEY (`group_info_id`),
  UNIQUE KEY `group_id` (`group_id`),
  CONSTRAINT `main_groupinfo_group_id_6d721fc9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_map_bom`
--

DROP TABLE IF EXISTS `vfa_mtr_map_bom`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_map_bom` (
  `bom_id` int NOT NULL,
  `part_code` varchar(50) DEFAULT NULL,
  `parent_part_code` varchar(50) DEFAULT NULL,
  `quantify` float DEFAULT NULL,
  `scrap` float DEFAULT NULL,
  `final_quantify` float DEFAULT NULL,
  `create_date` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`bom_id`),
  KEY `idx_vfa_mtr_map_bom_1` (`parent_part_code`) /*!80000 INVISIBLE */,
  KEY `idx_vfa_mtr_map_bom_2` (`part_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_map_part_plan`
--

DROP TABLE IF EXISTS `vfa_mtr_map_part_plan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_map_part_plan` (
  `work_date` date NOT NULL,
  `shift_cd` varchar(10) NOT NULL,
  `line_cd` varchar(30) NOT NULL,
  `part_cd` varchar(50) NOT NULL,
  `group_no` int NOT NULL,
  `plan_qty` float DEFAULT NULL,
  `create_date` datetime DEFAULT NULL,
  PRIMARY KEY (`work_date`,`shift_cd`,`line_cd`,`part_cd`,`group_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_map_wos`
--

DROP TABLE IF EXISTS `vfa_mtr_map_wos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_map_wos` (
  `wo_id` bigint NOT NULL AUTO_INCREMENT,
  `wo_no` varchar(20) DEFAULT NULL,
  `wo_prod_date` date NOT NULL,
  `wo_shift_cd` varchar(10) DEFAULT NULL,
  `wo_line_cd` varchar(10) DEFAULT NULL,
  `wo_process_cd` varchar(10) DEFAULT NULL,
  `wo_part_cd` varchar(45) DEFAULT NULL,
  `wo_lot_no` varchar(30) DEFAULT NULL,
  `wo_lot_no_expand` varchar(10) DEFAULT NULL,
  `wo_full_lot_no` varchar(50) GENERATED ALWAYS AS (concat(ifnull(`wo_lot_no`,_utf8mb3''),ifnull(`wo_lot_no_expand`,_utf8mb3''))) VIRTUAL,
  `wo_mi_no` varchar(45) DEFAULT NULL,
  `wo_pj_no` varchar(45) DEFAULT NULL,
  `wo_plan_qty` int DEFAULT NULL,
  `wo_prod_qty` int DEFAULT NULL,
  `wo_type` varchar(20) DEFAULT NULL,
  `wo_start_datetime` datetime DEFAULT NULL,
  `wo_end_datetime` datetime DEFAULT NULL,
  `wo_register_status_id` tinyint NOT NULL DEFAULT '1' COMMENT '0: huy, 1: dang cho xu ly, 2: bat dau, 9: ket thuc',
  `wo_part_revision` varchar(10) DEFAULT NULL,
  `wo_is_change_line_condition` tinyint DEFAULT NULL,
  `wo_start_prepare_datetime` datetime DEFAULT NULL COMMENT 'Thoi gian bat dau doi ma hang',
  `wo_prepare_datetime` datetime DEFAULT NULL COMMENT 'Thoi gian ket thuc doi ma hang',
  `wo_is_lock` tinyint DEFAULT NULL,
  `wo_standard_doc_id` int DEFAULT NULL,
  `wo_standard_doc_cd` varchar(50) DEFAULT NULL,
  `wo_create_user` varchar(50) DEFAULT NULL,
  `wo_create_date` datetime DEFAULT CURRENT_TIMESTAMP,
  `wo_update_date` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `wo_update_user` varchar(50) DEFAULT NULL,
  `wo_cancel_date` datetime DEFAULT NULL,
  `wo_cancel_user` varchar(50) DEFAULT NULL,
  `wo_start_plan_datetime` datetime DEFAULT NULL,
  `wo_end_plan_datetime` datetime DEFAULT NULL,
  `wo_rtr_part_cd` varchar(30) DEFAULT NULL,
  `wo_is_no_plan` tinyint DEFAULT NULL,
  PRIMARY KEY (`wo_id`,`wo_prod_date`),
  KEY `idx_vfa_mtr_map_wos2` (`wo_prod_date`,`wo_shift_cd`,`wo_line_cd`,`wo_register_status_id`) /*!80000 INVISIBLE */,
  KEY `idx_vfa_mtr_map_wos3` (`wo_prod_date`,`wo_register_status_id`) /*!80000 INVISIBLE */,
  KEY `idx_vfa_mtr_map_wos1` (`wo_no`),
  KEY `idx_vfa_mtr_map_wos4` (`wo_full_lot_no`)
) ENGINE=InnoDB AUTO_INCREMENT=14429 DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(wo_prod_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_map_wos_assembly`
--

DROP TABLE IF EXISTS `vfa_mtr_map_wos_assembly`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_map_wos_assembly` (
  `wo_id` bigint NOT NULL,
  `ass_equip_id` varchar(20) NOT NULL,
  `ass_index_no` int NOT NULL COMMENT 'Vi tri cap lieu so bao nhieu',
  `ass_part_code` varchar(30) DEFAULT NULL,
  `ass_request_qualify` float DEFAULT NULL,
  `ass_request_qty` float DEFAULT NULL,
  `ass_request_container_spec` float DEFAULT NULL,
  `ass_request_part_unit` varchar(20) DEFAULT NULL,
  `ass_create_date` datetime DEFAULT CURRENT_TIMESTAMP,
  `ass_create_user` varchar(50) DEFAULT NULL,
  `ass_update_date` datetime DEFAULT NULL,
  `ass_update_user` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`wo_id`,`ass_equip_id`,`ass_index_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_map_wos_assembly_total`
--

DROP TABLE IF EXISTS `vfa_mtr_map_wos_assembly_total`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_map_wos_assembly_total` (
  `ass_id` bigint NOT NULL AUTO_INCREMENT,
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_id` bigint DEFAULT NULL,
  `index_no` varchar(10) DEFAULT NULL,
  `part_code` varchar(30) DEFAULT NULL,
  `part_unit` varchar(20) DEFAULT NULL,
  `container_spec` float DEFAULT NULL,
  `total_init_qty` float DEFAULT NULL,
  `total_init_container_qty` float DEFAULT NULL,
  `total_request_qty` float DEFAULT NULL,
  `total_request_container_qty` int DEFAULT NULL,
  `total_used_qty` float DEFAULT NULL,
  `total_used_container_qty` int DEFAULT NULL,
  `amr_request_date` datetime DEFAULT NULL,
  `amr_response_date` datetime DEFAULT NULL,
  `is_active` tinyint DEFAULT NULL,
  `createdate` datetime DEFAULT CURRENT_TIMESTAMP,
  `createuser` varchar(50) DEFAULT NULL,
  `updatedate` datetime DEFAULT NULL,
  `updateuser` varchar(50) DEFAULT NULL,
  `active_date` datetime DEFAULT NULL,
  `active_user` varchar(50) DEFAULT NULL,
  `active_action` varchar(50) DEFAULT NULL,
  `disactive_date` datetime DEFAULT NULL,
  `disactive_user` varchar(50) DEFAULT NULL,
  `disactive_action` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`ass_id`,`mtr_mst_work_date`),
  UNIQUE KEY `idx_vfa_mtr_map_wos_assembly_total` (`mtr_mst_work_date`,`mtr_mst_id`,`index_no`,`part_code`)
) ENGINE=InnoDB AUTO_INCREMENT=421 DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(mtr_mst_work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_amrmax`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_amrmax`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_amrmax` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` varchar(45) NOT NULL,
  `mtr_mst_id` bigint NOT NULL,
  `mtr_amr_position_cd` varchar(10) NOT NULL COMMENT 'Vi tri cap lieu so bao nhieu (1, 2)',
  `mtr_amr_request_type` varchar(10) NOT NULL COMMENT 'I: cap lieu, O: tra thung',
  `mtr_amr_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_amr_priority_type` int DEFAULT NULL COMMENT 'Do uu tien, 1: binh thuong, 2: uu tien',
  `mtr_amr_value_type` varchar(10) DEFAULT NULL COMMENT '1: yeu cau cap lieu, 0: ngung yeu cau',
  `mtr_amr_reply_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_amr_error_status` tinyint DEFAULT NULL COMMENT '1: loi chua khai bao ma hang WO theo ca, 2: loi xu ly thu tuc SQL Server, 0: khong co loi',
  `mtr_amr_error_msg` varchar(1000) DEFAULT NULL,
  `mtr_amr_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_amr_update_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_amr_position_cd`,`mtr_amr_request_type`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(mtr_mst_work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_dataerror`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_dataerror`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_dataerror` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_sumer_seqno` smallint unsigned NOT NULL,
  `mtr_sumer_err_date` datetime NOT NULL,
  `mtr_sumer_err_date_end` datetime DEFAULT NULL,
  `mtr_sumer_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_sumer_errcode` int unsigned DEFAULT NULL,
  `mtr_sumer_repair_time` int unsigned DEFAULT NULL,
  `mtr_sumer_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_sumer_process_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_sumer_hh` tinyint unsigned DEFAULT NULL,
  `mtr_sumer_mm` tinyint unsigned DEFAULT NULL,
  `mtr_sumer_ss` tinyint unsigned DEFAULT NULL,
  `mtr_sumer_serial_no` varchar(30) DEFAULT NULL,
  `mtr_sumer_line_event_type_id` int DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sumer_seqno`,`mtr_sumer_err_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_sum_pro_qty` int unsigned NOT NULL COMMENT 'So luong san xuat',
  `mtr_sum_trans_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu',
  `mtr_sum_equip_status` tinyint unsigned DEFAULT NULL COMMENT 'Tinh trang thiet bi',
  `mtr_sum_reject_qty` int unsigned DEFAULT NULL COMMENT 'So luong hang loi',
  `mtr_sum_error_count` int unsigned DEFAULT NULL COMMENT 'So lan loi',
  `mtr_sum_online_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian bat may (giay)',
  `mtr_sum_errprocess_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường',
  `mtr_sum_pause_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian dung khong loi',
  `mtr_sum_pre_wait_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho hang cong doan truoc',
  `mtr_sum_reject_lst` varchar(2000) DEFAULT NULL COMMENT 'DS chi tiet phe pham (cach nhau boi dau _), so luong cua tung loai phe pham',
  `mtr_sum_errworkprocess_time` int unsigned DEFAULT NULL COMMENT 'Thoi gian nhan vien xu ly loi: Thời gian bắt đầu mở cửa -> khởi động lại máy bình thường cộng dồn tất cả các lỗi',
  `mtr_sum_online_time_spm` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho linh kien',
  `mtr_sum_wait_time_pre_process` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian day phe pham',
  `mtr_sum_wait_time_next_process` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_assembly` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_rmv_scrap` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_clear` int unsigned DEFAULT NULL,
  `mtr_sum_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_sum_process_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6) COMMENT 'Ngay gio xu ly du lieu',
  `mtr_sum_errcode` int DEFAULT NULL,
  `mtr_sum_pro_qty_uncombine` int unsigned DEFAULT NULL COMMENT 'So luong san xuat chua duoc cong don neu thay so serial thiet bi',
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sum_pro_qty`),
  KEY `idx_vfa_mtr_sum_main_1` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sum_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main_byevent`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main_byevent`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main_byevent` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `plan_event_id` bigint unsigned NOT NULL,
  `mtr_event_trans_date_start` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu thoi diem bat dau su kien',
  `mtr_event_pro_qty_start` int unsigned DEFAULT NULL COMMENT 'So luong san xuat thoi diem bat dau su kien',
  `mtr_event_error_count_start` int DEFAULT NULL COMMENT 'So lan loi thoi diem bat dau su kien',
  `mtr_event_errprocess_time_start` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường thoi diem bat dau su kien',
  `mtr_event_trans_date_end` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu thoi diem ket thuc su kien',
  `mtr_event_pro_qty_end` int unsigned DEFAULT NULL COMMENT 'So luong san xuat thoi diem ket thuc su kien',
  `mtr_event_error_count_end` int DEFAULT NULL COMMENT 'So lan loi thoi diem ket thuc su kien',
  `mtr_event_errprocess_time_end` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường thoi diem ket thuc su kien',
  `mtr_event_sum_error_count` int unsigned DEFAULT NULL COMMENT 'Tong so lan loi trong khoang thoi gian su kien',
  `mtr_event_sum_errprocess_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường trong khoang thoi gian su kien',
  `mtr_event_create_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_event_update_date` timestamp(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`plan_event_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main_bymin`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main_bymin`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main_bymin` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_sum_trans_date_minute` datetime NOT NULL,
  `mtr_sum_pro_qty` int unsigned DEFAULT NULL COMMENT 'So luong san xuat',
  `mtr_sum_trans_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu',
  `mtr_sum_equip_status` tinyint unsigned DEFAULT NULL COMMENT 'Tinh trang thiet bi',
  `mtr_sum_reject_qty` int unsigned DEFAULT NULL COMMENT 'So luong hang loi',
  `mtr_sum_error_count` int unsigned DEFAULT NULL COMMENT 'So lan loi',
  `mtr_sum_online_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian bat may (giay)',
  `mtr_sum_errprocess_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường',
  `mtr_sum_pause_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian dung khong loi',
  `mtr_sum_pre_wait_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho hang cong doan truoc',
  `mtr_sum_reject_lst` varchar(2000) DEFAULT NULL COMMENT 'DS chi tiet phe pham (cach nhau boi dau _), so luong cua tung loai phe pham',
  `mtr_sum_errworkprocess_time` int unsigned DEFAULT NULL COMMENT 'Thoi gian nhan vien xu ly loi: Thời gian bắt đầu mở cửa -> khởi động lại máy bình thường cộng dồn tất cả các lỗi',
  `mtr_sum_online_time_spm` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho linh kien',
  `mtr_sum_wait_time_pre_process` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian day phe pham',
  `mtr_sum_wait_time_next_process` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_assembly` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_rmv_scrap` int unsigned DEFAULT NULL,
  `mtr_sum_wait_time_clear` int unsigned DEFAULT NULL,
  `mtr_sum_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_sum_process_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6) COMMENT 'Ngay gio xu ly du lieu',
  `mtr_sum_errcode` int DEFAULT NULL,
  `mtr_sum_pro_qty_uncombine` int unsigned DEFAULT NULL COMMENT 'So luong san xuat chua duoc cong don neu thay so serial thiet bi',
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sum_trans_date_minute`),
  KEY `idx_vfa_mtr_sum_main_1` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sum_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main_equipstatus`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main_equipstatus`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main_equipstatus` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_sts_begin_time` datetime NOT NULL,
  `mtr_sts_end_time` datetime DEFAULT NULL,
  `mtr_sts_total_in_second` int DEFAULT NULL,
  `mtr_sts_equip_status` tinyint unsigned DEFAULT NULL,
  `mtr_sts_process_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_sts_is_wait_update` tinyint(1) DEFAULT NULL,
  `mtr_sts_line_event_type_id` int DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sts_begin_time`),
  KEY `indx_vfa_mtr_sum_main_equipstatus_1` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sts_is_wait_update`) /*!80000 INVISIBLE */,
  KEY `indx_vfa_mtr_sum_main_equipstatus_2` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sts_equip_status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(mtr_mst_work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main_oee_byshift`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main_oee_byshift`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main_oee_byshift` (
  `mtr_moee_work_date` date NOT NULL,
  `mtr_moee_shift_cd` varchar(20) NOT NULL,
  `mtr_moee_line_cd` varchar(20) NOT NULL,
  `mtr_moee_dept_cd` varchar(20) DEFAULT NULL,
  `mtr_moee_prework_time` int DEFAULT NULL COMMENT 'Thoi gian khoi dau cong viec',
  `mtr_moee_work_time` int DEFAULT NULL COMMENT 'Thoi gian san xuat thuc te',
  `mtr_moee_error_time` int DEFAULT NULL COMMENT 'Thoi gian may loi',
  `mtr_moee_qty_prod` int DEFAULT NULL COMMENT 'So luong san xuat',
  `mtr_moee_qty_ng` int DEFAULT NULL COMMENT 'So luong hang loi',
  `mtr_moee_a_value` float DEFAULT NULL,
  `mtr_moee_p_value` float DEFAULT NULL,
  `mtr_moee_q_value` float DEFAULT NULL,
  `mtr_moee_oee_value` float DEFAULT NULL,
  `mtr_moee_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_moee_update_date` timestamp(6) NULL DEFAULT NULL,
  PRIMARY KEY (`mtr_moee_work_date`,`mtr_moee_shift_cd`,`mtr_moee_line_cd`),
  KEY `idx_vfa_mtr_sum_main_oee_detail_1` (`mtr_moee_work_date`,`mtr_moee_shift_cd`,`mtr_moee_dept_cd`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_main_spm`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_main_spm`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_main_spm` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_sumspm_round_trans_date` datetime NOT NULL,
  `mtr_sumspm_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_sumspm_time` float DEFAULT NULL,
  `mtr_sumspm_qty` int DEFAULT NULL,
  `mtr_sumspm_sum_time` double DEFAULT NULL,
  `mtr_sumspm_sum_qty` bigint DEFAULT NULL,
  `mtr_sumspm_formula1` varchar(100) DEFAULT NULL,
  `mtr_sumspm_formula2` varchar(100) DEFAULT NULL,
  `mtr_sumspm_smp` float DEFAULT NULL,
  `mtr_sumspm_smpreal` float DEFAULT NULL,
  `mtr_sumspm_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_sumspm_equip_status` varchar(45) DEFAULT NULL,
  `mtr_sumspm_pause_time` int unsigned DEFAULT NULL,
  `mtr_sumspm_errprocess_time` int unsigned DEFAULT NULL,
  `mtr_sumspm_pre_wait_time` int unsigned DEFAULT NULL,
  `mtr_sumspm_online_time_spm` int DEFAULT NULL,
  `mtr_sumspm_5mavg` float DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_sumspm_round_trans_date`),
  KEY `idx_vfa_mtr_sum_main_spm` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_sumspm_round_trans_date`,`mtr_mst_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_mainmax`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_mainmax`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_mainmax` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_summx_trans_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu',
  `mtr_summx_pro_qty` int DEFAULT NULL COMMENT 'So luong san xuat',
  `mtr_summx_equip_status` tinyint unsigned DEFAULT NULL COMMENT 'Tinh trang thiet bi',
  `mtr_summx_reject_qty` int DEFAULT NULL COMMENT 'So luong hang loi',
  `mtr_summx_error_count` int DEFAULT NULL COMMENT 'So lan loi',
  `mtr_summx_online_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian bat may (giay)',
  `mtr_summx_errprocess_time` int DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường',
  `mtr_summx_pause_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian dung khong loi',
  `mtr_summx_pre_wait_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho hang cong doan truoc',
  `mtr_summx_reject_lst` varchar(2000) DEFAULT NULL COMMENT 'DS chi tiet phe pham (cach nhau boi dau _), so luong cua tung loai phe pham',
  `mtr_summx_errworkprocess_time` int unsigned DEFAULT NULL COMMENT 'Thoi gian nhan vien xu ly loi: Thời gian bắt đầu mở cửa -> khởi động lại máy bình thường cộng dồn tất cả các lỗi',
  `mtr_summx_online_time_spm` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho linh kien',
  `mtr_summx_wait_time_pre_process` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian day phe pham',
  `mtr_summx_wait_time_next_process` int unsigned DEFAULT NULL,
  `mtr_summx_wait_time_assembly` int unsigned DEFAULT NULL,
  `mtr_summx_wait_time_rmv_scrap` int unsigned DEFAULT NULL,
  `mtr_summx_wait_time_clear` int DEFAULT NULL,
  `mtr_summx_prod_qty_lst` varchar(4000) DEFAULT NULL,
  `mtr_summx_create_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_summx_update_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay gio xu ly du lieu',
  `mtr_summx_errcode` int DEFAULT NULL,
  `mtr_summx_program_code` varchar(50) DEFAULT NULL,
  `mtr_summx_serial_no` varchar(30) DEFAULT NULL,
  `mtr_summx_pro_qty_uncombine` int unsigned DEFAULT NULL COMMENT 'So luong san xuat chua duoc cong don neu thay so serial thiet bi',
  `mtr_summx_pro_spm` float DEFAULT NULL,
  `mtr_summx_pro_5avgspm` float DEFAULT NULL,
  `mtr_summx_pro_downtime_M05_sec` int DEFAULT NULL,
  `mtr_summx_pro_changeover_M04_sec` int DEFAULT NULL,
  `mtr_summx_update_m_date` datetime DEFAULT NULL COMMENT 'Ngay gio update downtime & changeover',
  `mtr_summx_error_count_new` varchar(45) DEFAULT NULL COMMENT 'So loi duoc re-caculate dua tren thoi gian trong ca & khong xay ra cac su kien trong line',
  `mtr_summx_ng_spm_count` int DEFAULT NULL COMMENT 'So lan spm khong dat trong lien tuc',
  `mtr_summx_ng_err_count` int DEFAULT NULL COMMENT 'So lan may loi lien tuc',
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_master`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_master`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_master` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint NOT NULL AUTO_INCREMENT,
  `mtr_mst_shift_cd` varchar(10) NOT NULL,
  `mtr_mst_line_cd` varchar(10) NOT NULL,
  `mtr_mst_equip_cd` varchar(10) NOT NULL,
  `mtr_mst_dept_cd` varchar(10) DEFAULT NULL,
  `mtr_mst_create_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_mst_standard_qty` int DEFAULT NULL COMMENT 'Lay tu thuoc tinh cua line',
  `mtr_mst_work_time` int DEFAULT NULL,
  `mtr_mst_update_date` datetime DEFAULT NULL,
  `mtr_mst_update_user` varchar(50) DEFAULT NULL,
  `mtr_mst_last_activity_date` datetime DEFAULT NULL,
  `mtr_mst_start_qty` int DEFAULT '0' COMMENT 'So luong phat sinh trong thoi gian kiem tra khoi dau cong viec',
  `mtr_mst_design_qty` varchar(45) DEFAULT NULL COMMENT 'Dung de tinh P, lay tu thuoc tinh cua Line',
  `mtr_mst_start_error_time` int DEFAULT NULL,
  `mtr_mst_start_error_count` int DEFAULT NULL,
  `mtr_mst_start_update_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay cap nhat so luong khoi dau cong viec',
  `mtr_mst_start_error_update_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay cap nhat thong tin loi khoi dau cong viec',
  PRIMARY KEY (`mtr_mst_id`,`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_shift_cd`,`mtr_mst_line_cd`,`mtr_mst_equip_cd`),
  KEY `idx_vfa_mtr_sum_master_1` (`mtr_mst_work_date`,`mtr_mst_shift_cd`,`mtr_mst_line_cd`,`mtr_mst_equip_cd`)
) ENGINE=InnoDB AUTO_INCREMENT=104013 DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_master_his_program`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_master_his_program`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_master_his_program` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_mhis_trans_date` timestamp(6) NOT NULL,
  `mtr_mhis_program_cd` varchar(50) DEFAULT NULL,
  `mtr_mhis_create_date` datetime(6) DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_mhis_update_date` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_id`,`mtr_mhis_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_master_his_serialno`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_master_his_serialno`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_master_his_serialno` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_id` bigint NOT NULL,
  `mtr_shis_trans_date` timestamp(6) NOT NULL,
  `mtr_shis_serial_no` varchar(30) DEFAULT NULL,
  `mtr_shis_prod_qty` int DEFAULT NULL,
  `mtr_shis_create_date` datetime(6) DEFAULT CURRENT_TIMESTAMP(6),
  `mtr_shis_update_date` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_id`,`mtr_shis_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_measure`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_measure`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_measure` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_msdt_type_id` int unsigned NOT NULL,
  `mtr_msdt_prod_qty` int unsigned NOT NULL,
  `mtr_msdt_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_msdt_real_val` float DEFAULT NULL,
  `mtr_msdt_min_val` float DEFAULT NULL,
  `mtr_msdt_max_val` float DEFAULT NULL,
  `mtr_msdt_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_msdt_process_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_msdt_part_cd` varchar(30) DEFAULT NULL,
  `mtr_msdt_rtr_cd` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_type_id`,`mtr_msdt_prod_qty`),
  KEY `idx_vfa_mtr_sum_measure_1` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_msdt_type_id`,`mtr_mst_id`) /*!80000 INVISIBLE */,
  KEY `idx_vfa_mtr_sum_measure_2` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_trans_date`,`mtr_msdt_type_id`) /*!80000 INVISIBLE */
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_measure2`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_measure2`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_measure2` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_msdt_type_id` int unsigned NOT NULL,
  `mtr_msdt_trans_date` timestamp(6) NOT NULL,
  `mtr_msdt_real_val` float DEFAULT NULL,
  `mtr_msdt_min_val` float DEFAULT NULL,
  `mtr_msdt_max_val` float DEFAULT NULL,
  `mtr_msdt_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_msdt_process_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_msdt_prod_qty` int DEFAULT NULL,
  `mtr_msdt_prod_qty_check` int DEFAULT NULL,
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_type_id`,`mtr_msdt_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_measure_spec_log`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_measure_spec_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_measure_spec_log` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint NOT NULL,
  `mtr_msdt_type_id` int NOT NULL,
  `mtr_msdt_part_cd` varchar(30) DEFAULT NULL,
  `mtr_msdt_rtr_cd` varchar(45) DEFAULT NULL,
  `mtr_msdt_srt_prod_qty` int DEFAULT NULL,
  `mtr_msdt_prod_qty` int DEFAULT NULL,
  `mtr_msdt_min_val` float DEFAULT NULL,
  `mtr_msdt_max_val` float DEFAULT NULL,
  `mtr_msdt_r_min_val` float DEFAULT NULL,
  `mtr_msdt_r_max_val` float DEFAULT NULL,
  `mtr_msdt_latest_val` float DEFAULT NULL,
  `mtr_msdt_avg_val` float DEFAULT NULL,
  `mtr_msdt_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_msdt_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_type_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(mtr_mst_work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_sum_parameter`
--

DROP TABLE IF EXISTS `vfa_mtr_sum_parameter`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_sum_parameter` (
  `mtr_mst_work_date` date NOT NULL,
  `mtr_mst_work_month` int GENERATED ALWAYS AS (month(`mtr_mst_work_date`)) STORED NOT NULL,
  `mtr_mst_id` bigint unsigned NOT NULL,
  `mtr_msdt_type_id` int unsigned NOT NULL,
  `mtr_msdt_trans_date` timestamp(6) NOT NULL,
  `mtr_msdt_program_code` varchar(50) DEFAULT NULL,
  `mtr_msdt_param_value` varchar(10) DEFAULT NULL,
  `mtr_msdt_part_cd` varchar(30) DEFAULT NULL,
  `mtr_msdt_rtr_cd` varchar(30) DEFAULT NULL,
  `mtr_msdt_create_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_msdt_process_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_type_id`,`mtr_msdt_trans_date`),
  KEY `idx_vfa_mtr_sum_measure_1` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_msdt_type_id`,`mtr_mst_id`) /*!80000 INVISIBLE */,
  KEY `idx_vfa_mtr_sum_measure_2` (`mtr_mst_work_date`,`mtr_mst_work_month`,`mtr_mst_id`,`mtr_msdt_trans_date`,`mtr_msdt_type_id`) /*!80000 INVISIBLE */
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (year(`mtr_mst_work_date`))
SUBPARTITION BY HASH (`mtr_mst_work_month`)
SUBPARTITIONS 12
(PARTITION p2025 VALUES IN (2025) ENGINE = InnoDB,
 PARTITION p2026 VALUES IN (2026) ENGINE = InnoDB,
 PARTITION p2027 VALUES IN (2027) ENGINE = InnoDB,
 PARTITION p2028 VALUES IN (2028) ENGINE = InnoDB,
 PARTITION p2029 VALUES IN (2029) ENGINE = InnoDB,
 PARTITION p2030 VALUES IN (2030) ENGINE = InnoDB,
 PARTITION p2031 VALUES IN (2031) ENGINE = InnoDB,
 PARTITION p2032 VALUES IN (2032) ENGINE = InnoDB,
 PARTITION p2033 VALUES IN (2033) ENGINE = InnoDB,
 PARTITION p2034 VALUES IN (2034) ENGINE = InnoDB,
 PARTITION p2035 VALUES IN (2035) ENGINE = InnoDB,
 PARTITION p2036 VALUES IN (2036) ENGINE = InnoDB,
 PARTITION p2037 VALUES IN (2037) ENGINE = InnoDB,
 PARTITION p2038 VALUES IN (2038) ENGINE = InnoDB,
 PARTITION p2039 VALUES IN (2039) ENGINE = InnoDB,
 PARTITION p2040 VALUES IN (2040) ENGINE = InnoDB,
 PARTITION p2041 VALUES IN (2041) ENGINE = InnoDB,
 PARTITION p2042 VALUES IN (2042) ENGINE = InnoDB,
 PARTITION p2043 VALUES IN (2043) ENGINE = InnoDB,
 PARTITION p2044 VALUES IN (2044) ENGINE = InnoDB,
 PARTITION p2045 VALUES IN (2045) ENGINE = InnoDB,
 PARTITION p2046 VALUES IN (2046) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_work_plan`
--

DROP TABLE IF EXISTS `vfa_work_plan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_work_plan` (
  `plan_id` bigint NOT NULL AUTO_INCREMENT,
  `work_date` date NOT NULL,
  `shift_cd` varchar(10) DEFAULT NULL,
  `line_cd` varchar(30) DEFAULT NULL,
  `dept_cd` varchar(30) DEFAULT NULL,
  `from_work_datetime` timestamp(6) NULL DEFAULT NULL,
  `to_work_datetime` timestamp(6) NULL DEFAULT NULL,
  `before_start_minute` int DEFAULT NULL,
  `after_end_minute` int DEFAULT NULL,
  `is_active` tinyint DEFAULT '1',
  `is_request_amr` tinyint(1) DEFAULT NULL,
  `line_event_type_id` int DEFAULT NULL,
  `create_user` varchar(50) DEFAULT NULL,
  `create_date` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `update_user` varchar(50) DEFAULT NULL,
  `update_date` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `tl_emp` varchar(100) DEFAULT NULL,
  `tl_emp_userid` varchar(20) DEFAULT NULL,
  `eng_emp` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci DEFAULT NULL,
  `eng_emp_userid` varchar(20) DEFAULT NULL,
  `ll_emp` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci DEFAULT NULL,
  `ll_emp_userid` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`plan_id`,`work_date`),
  UNIQUE KEY `idx_vfa_work_plan1` (`work_date`,`shift_cd`,`line_cd`)
) ENGINE=InnoDB AUTO_INCREMENT=1361 DEFAULT CHARSET=utf8mb3
/*!50500 PARTITION BY RANGE  COLUMNS(work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_work_plan_employee`
--

DROP TABLE IF EXISTS `vfa_work_plan_employee`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_work_plan_employee` (
  `plan_employee_id` bigint NOT NULL AUTO_INCREMENT,
  `work_date` date NOT NULL,
  `shift_cd` varchar(10) DEFAULT NULL,
  `line_cd` varchar(30) DEFAULT NULL,
  `plan_id` bigint DEFAULT NULL,
  `emp_userid` bigint DEFAULT NULL,
  `emp_code` varchar(10) DEFAULT NULL,
  `emp_firstname` varchar(100) DEFAULT NULL,
  `emp_role` varchar(10) DEFAULT NULL COMMENT 'GL: To truong, LL: Doi truong, EL: To Truong KTV, ENG: KTV',
  PRIMARY KEY (`plan_employee_id`,`work_date`),
  UNIQUE KEY `uk_vfa_work_plan_employee_1` (`work_date`,`shift_cd`,`line_cd`,`emp_userid`)
) ENGINE=InnoDB AUTO_INCREMENT=1627 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
/*!50500 PARTITION BY RANGE  COLUMNS(work_date)
(PARTITION p2025 VALUES LESS THAN ('2026-01-01') ENGINE = InnoDB,
 PARTITION p2026 VALUES LESS THAN ('2027-01-01') ENGINE = InnoDB,
 PARTITION p2027 VALUES LESS THAN ('2028-01-01') ENGINE = InnoDB,
 PARTITION p2028 VALUES LESS THAN ('2029-01-01') ENGINE = InnoDB,
 PARTITION p2029 VALUES LESS THAN ('2030-01-01') ENGINE = InnoDB,
 PARTITION p2030 VALUES LESS THAN ('2031-01-01') ENGINE = InnoDB,
 PARTITION p2031 VALUES LESS THAN ('2032-01-01') ENGINE = InnoDB,
 PARTITION p2032 VALUES LESS THAN ('2033-01-01') ENGINE = InnoDB,
 PARTITION p2033 VALUES LESS THAN ('2034-01-01') ENGINE = InnoDB,
 PARTITION p2034 VALUES LESS THAN ('2035-01-01') ENGINE = InnoDB,
 PARTITION p2035 VALUES LESS THAN ('2036-01-01') ENGINE = InnoDB,
 PARTITION p2036 VALUES LESS THAN ('2037-01-01') ENGINE = InnoDB,
 PARTITION p2037 VALUES LESS THAN ('2038-01-01') ENGINE = InnoDB,
 PARTITION p2038 VALUES LESS THAN ('2039-01-01') ENGINE = InnoDB,
 PARTITION p2039 VALUES LESS THAN ('2040-01-01') ENGINE = InnoDB,
 PARTITION p2040 VALUES LESS THAN ('2041-01-01') ENGINE = InnoDB,
 PARTITION p2041 VALUES LESS THAN ('2042-01-01') ENGINE = InnoDB,
 PARTITION p2042 VALUES LESS THAN ('2043-01-01') ENGINE = InnoDB,
 PARTITION p2043 VALUES LESS THAN ('2044-01-01') ENGINE = InnoDB,
 PARTITION p2044 VALUES LESS THAN ('2045-01-01') ENGINE = InnoDB,
 PARTITION p2045 VALUES LESS THAN ('2046-01-01') ENGINE = InnoDB,
 PARTITION p2046 VALUES LESS THAN ('2047-01-01') ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN (MAXVALUE) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_work_plan_event`
--

DROP TABLE IF EXISTS `vfa_work_plan_event`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_work_plan_event` (
  `plan_event_id` bigint NOT NULL AUTO_INCREMENT,
  `plan_id` bigint DEFAULT NULL,
  `detail_id` int DEFAULT NULL,
  `from_datetime` datetime NOT NULL,
  `to_datetime` datetime DEFAULT NULL,
  `line_event_type_id` int NOT NULL,
  `create_date` datetime DEFAULT NULL,
  `create_user` varchar(50) DEFAULT NULL,
  `update_date` datetime DEFAULT NULL,
  `update_user` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`plan_event_id`),
  UNIQUE KEY `uk_vfa_work_plan_event_1` (`plan_id`,`detail_id`),
  KEY `fk_vfa_work_plan_event_1_idx` (`line_event_type_id`) /*!80000 INVISIBLE */,
  CONSTRAINT `fk_vfa_work_plan_event_1` FOREIGN KEY (`line_event_type_id`) REFERENCES `list_lineeventtype` (`line_event_type_id`)
) ENGINE=InnoDB AUTO_INCREMENT=618 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping events for database 'mfadb_main'
--
/*!50106 SET @save_time_zone= @@TIME_ZONE */ ;
/*!50106 DROP EVENT IF EXISTS `uevt_edp_optimize_all_tables_weekly` */;
DELIMITER ;;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;;
/*!50003 SET character_set_client  = utf8mb4 */ ;;
/*!50003 SET character_set_results = utf8mb4 */ ;;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;;
/*!50003 SET @saved_time_zone      = @@time_zone */ ;;
/*!50003 SET time_zone             = 'SYSTEM' */ ;;
/*!50106 CREATE*/ /*!50117 DEFINER=`root`@`%`*/ /*!50106 EVENT `uevt_edp_optimize_all_tables_weekly` ON SCHEDULE EVERY 1 WEEK STARTS '2025-10-06 12:00:00' ON COMPLETION NOT PRESERVE ENABLE DO BEGIN
  DECLARE done INT DEFAULT FALSE;
  DECLARE tbl_name VARCHAR(255);
  DECLARE dtNow datetime;
  DECLARE cur CURSOR FOR
    SELECT table_name FROM information_schema.tables
    WHERE table_schema = 'mfadb_main' AND table_type = 'BASE TABLE';
  DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
  
  SET dtNow = NOW();
  
  OPEN cur;
  read_loop: LOOP
    FETCH cur INTO tbl_name;
    IF done THEN
      LEAVE read_loop;
    END IF;
    SET @sql = CONCAT('OPTIMIZE TABLE `your_schema_name`.`', tbl_name, '`');
    PREPARE stmt FROM @sql;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;
  END LOOP;
  CLOSE cur;
  
  UPDATE edp_event_log
	SET event_start_date_time = dtNow,
		event_end_date_time = NOW()
	WHERE event_log_type_cd = 'REBUILD_IDX';
    
END */ ;;
/*!50003 SET time_zone             = @saved_time_zone */ ;;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;;
/*!50003 SET character_set_client  = @saved_cs_client */ ;;
/*!50003 SET character_set_results = @saved_cs_results */ ;;
/*!50003 SET collation_connection  = @saved_col_connection */ ;;
DELIMITER ;
/*!50106 SET TIME_ZONE= @save_time_zone */ ;

--
-- Dumping routines for database 'mfadb_main'
--
/*!50003 DROP FUNCTION IF EXISTS `usf_convert_unsignedVietnamese` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` FUNCTION `usf_convert_unsignedVietnamese`(ps_signedVietnamese varchar(255)) RETURNS varchar(255) CHARSET utf8mb3
    DETERMINISTIC
BEGIN
	DECLARE s_en VARCHAR(255);

	SET s_en = REPLACE(ps_signedVietnamese,'à','a');
	SET s_en = REPLACE(s_en,'á','a');
	SET s_en = REPLACE(s_en,'ạ','a');
	SET s_en = REPLACE(s_en,'ả','a');
	SET s_en = REPLACE(s_en,'ạ','a');
	SET s_en = REPLACE(s_en,'ã','a');
	SET s_en = REPLACE(s_en,'â','a');
	SET s_en = REPLACE(s_en,'ầ','a');
	SET s_en = REPLACE(s_en,'ấ','a');
	SET s_en = REPLACE(s_en,'ậ','a');
	SET s_en = REPLACE(s_en,'ẩ','a');
	SET s_en = REPLACE(s_en,'ẫ','a');
	SET s_en = REPLACE(s_en,'ă','a');
	SET s_en = REPLACE(s_en,'ằ','a');
	SET s_en = REPLACE(s_en,'ắ','a');
	SET s_en = REPLACE(s_en,'ặ','a');
	SET s_en = REPLACE(s_en,'ẳ','a');
	SET s_en = REPLACE(s_en,'ẵ','a');

	SET s_en = REPLACE(s_en,'è','e');
	SET s_en = REPLACE(s_en,'é','e');
	SET s_en = REPLACE(s_en,'ẹ','e');
	SET s_en = REPLACE(s_en,'ẻ','e');
	SET s_en = REPLACE(s_en,'ẽ','e');
	SET s_en = REPLACE(s_en,'ê','e');
	SET s_en = REPLACE(s_en,'ề','e');
	SET s_en = REPLACE(s_en,'ế','e');
	SET s_en = REPLACE(s_en,'ệ','e');
	SET s_en = REPLACE(s_en,'ể','e');
	SET s_en = REPLACE(s_en,'ễ','e');

	SET s_en = REPLACE(s_en,'ì','i');
	SET s_en = REPLACE(s_en,'í','i');
	SET s_en = REPLACE(s_en,'ị','i');
	SET s_en = REPLACE(s_en,'ỉ','i');
	SET s_en = REPLACE(s_en,'ĩ','i');


	SET s_en = REPLACE(s_en,'ò','o');
	SET s_en = REPLACE(s_en,'ó','o');
	SET s_en = REPLACE(s_en,'ọ','o');
	SET s_en = REPLACE(s_en,'ỏ','o');
	SET s_en = REPLACE(s_en,'õ','o');
	SET s_en = REPLACE(s_en,'ô','o');
	SET s_en = REPLACE(s_en,'ồ','o');
	SET s_en = REPLACE(s_en,'ố','o');
	SET s_en = REPLACE(s_en,'ộ','o');
	SET s_en = REPLACE(s_en,'ổ','o');
	SET s_en = REPLACE(s_en,'ỗ','o');
	SET s_en = REPLACE(s_en,'ơ','o');
	SET s_en = REPLACE(s_en,'ờ','o');
	SET s_en = REPLACE(s_en,'ớ','o');
	SET s_en = REPLACE(s_en,'ợ','o');
	SET s_en = REPLACE(s_en,'ở','o');
	SET s_en = REPLACE(s_en,'ỡ','o');


	SET s_en = REPLACE(s_en,'ù','u');
	SET s_en = REPLACE(s_en,'ú','u');
	SET s_en = REPLACE(s_en,'ụ','u');
	SET s_en = REPLACE(s_en,'ủ','u');
	SET s_en = REPLACE(s_en,'ũ','u');
	SET s_en = REPLACE(s_en,'ư','u');
	SET s_en = REPLACE(s_en,'ừ','u');
	SET s_en = REPLACE(s_en,'ứ','u');
	SET s_en = REPLACE(s_en,'ự','u');
	SET s_en = REPLACE(s_en,'ử','u');
	SET s_en = REPLACE(s_en,'ữ','u');

	SET s_en = REPLACE(s_en,'ỳ','y');
	SET s_en = REPLACE(s_en,'ý','y');
	SET s_en = REPLACE(s_en,'ỵ','y');
	SET s_en = REPLACE(s_en,'ỷ','y');
	SET s_en = REPLACE(s_en,'ỹ','y');

	SET s_en = REPLACE(s_en,'đ','d');
    
    SET s_en = REPLACE(s_en,'Đ','D');

	RETURN s_en;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_dataamr_request_chksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_dataamr_request_chksum`(
	IN pd_mtr_amr_trans_date TIMESTAMP(6),
	IN ps_mtr_amr_line_cd varchar(30),
	IN ps_mtr_amr_dept_cd varchar(30),
    IN ps_mtr_amr_equip_cd varchar(30),
    IN ps_mtr_amr_position_cd int,
    IN ps_mtr_amr_request_type varchar(10),
    IN pi_mtr_amr_value_type int,
    IN pi_mtr_amr_priority_type int,
	
    OUT pd_WorkDate date,
    OUT ps_ShiftCd varchar(10),
    OUT pi_mst_id bigint,
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/16
        Description: yeu cau xe amr cap lieu
        Change logs:
    */
    DECLARE pi_mtr_amr_request_status int;
    DECLARE pi_work_month int;
    DECLARE pi_amr_con_count int;
    DECLARE pi_CheckTime int;

    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
    CALL usp_auto_vfa_work_plan_get(pd_mtr_amr_trans_date,
									ps_mtr_amr_line_cd,
                                    
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
   
	CALL usp_auto_vfa_work_key_get(pd_mtr_amr_trans_date,
								  @pd_work_date,
								  @ps_shift_cd,
								  ps_mtr_amr_line_cd,
								  ps_mtr_amr_equip_cd,
								  '',
								  '',
								  ps_mtr_amr_dept_cd,
                                  
								  @pi_mst_id,
								  @pi_Out,
								  @ps_Message);
                                  
	CALL usp_auto_vfa_work_datatime_checknew(pd_mtr_amr_trans_date,
											ps_mtr_amr_line_cd,
											@pd_work_date,
											@ps_shift_cd,
                                            NULL,
											@pi_Out,
											@ps_Message);
                                            
	SET pi_CheckTime = @pi_Out;
                                  
	SET pi_work_month = MONTH(@pd_work_date);
	
    -- Cap nhat du lieu vao bang chi tiet
	INSERT INTO mfadb_data.vfa_mtr_dataamr
		(mtr_damr_work_date,
		mtr_damr_shift_cd,
		mtr_damr_trans_date,
		mtr_damr_line_cd,
		mtr_damr_dept_cd,
		mtr_damr_equip_cd,
		mtr_damr_position_cd,
		mtr_damr_request_type,
		mtr_damr_value_type,
		mtr_damr_priority_type)
		VALUES
			(@pd_work_date,
			@ps_shift_cd,
			pd_mtr_amr_trans_date,
			ps_mtr_amr_line_cd,
			ps_mtr_amr_dept_cd,
			ps_mtr_amr_equip_cd,
			ps_mtr_amr_position_cd,
			ps_mtr_amr_request_type,
			pi_mtr_amr_value_type,
			pi_mtr_amr_priority_type);
	
    SET pi_Out = 0;
    
    -- Neu yeu cau cap lieu lieu thoi gian qua khu thi khong duoc cap nhat
    IF TIMESTAMPDIFF(SECOND, pd_mtr_amr_trans_date, NOW()) > 180 THEN
		LEAVE lblSP;
    END IF;
    
    -- Kiem tra line co ho tro AMR hay khong
    -- Trong gio san xuat moi goi AMR, tam thoi chi test ca ngay
    IF pi_CheckTime = 2 AND @ps_shift_cd = 'D' 
				/*AND EXISTS(SELECT 1 FROM list_line WHERE line_id = ps_mtr_amr_line_cd AND is_active = 1 AND is_request_amr = 1)*/
                AND EXISTS(SELECT 1 FROM vfa_work_plan 
									WHERE work_date = @pd_work_date 
                                    AND shift_cd = @ps_shift_cd 
                                    AND line_cd = ps_mtr_amr_line_cd 
                                    AND is_active = 1
                                    AND is_request_amr = 1) THEN
		-- Kiem tra co trung khoa chinh hay khong
		/*IF NOT EXISTS(SELECT 1 
						FROM vfa_mtr_sum_amrmax 
						WHERE mtr_mst_work_date = @pd_work_date
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_id = @pi_mst_id
							AND mtr_amr_position_cd = ps_mtr_amr_position_cd
							AND mtr_amr_request_type = ps_mtr_amr_request_type) THEN
			INSERT INTO vfa_mtr_sum_amrmax
				(mtr_mst_work_date,
				mtr_mst_work_month,
				mtr_mst_id,
				mtr_amr_trans_date,
				mtr_amr_position_cd,
				mtr_amr_request_type,
				mtr_amr_priority_type,
				mtr_amr_value_type)
				VALUES
					(@pd_work_date,
					pi_work_month,
					@pi_mst_id,
					pd_mtr_amr_trans_date,
					ps_mtr_amr_position_cd,
					ps_mtr_amr_request_type,
					pi_mtr_amr_priority_type,
					pi_mtr_amr_value_type);
		ELSE
			UPDATE vfa_mtr_sum_amrmax
				SET mtr_amr_trans_date = pd_mtr_amr_trans_date,
					mtr_amr_position_cd = ps_mtr_amr_position_cd,
					mtr_amr_request_type = ps_mtr_amr_request_type,
					mtr_amr_priority_type = pi_mtr_amr_priority_type,
					mtr_amr_value_type = pi_mtr_amr_value_type
			WHERE mtr_mst_work_date = @pd_work_date
				AND mtr_mst_work_month = pi_work_month
				AND mtr_mst_id = @pi_mst_id
				AND mtr_amr_position_cd = ps_mtr_amr_position_cd
				AND mtr_amr_request_type = ps_mtr_amr_request_type; 
		END IF;*/
		
        
		INSERT INTO vfa_mtr_sum_amrmax (
			mtr_mst_work_date,
			mtr_mst_work_month,
			mtr_mst_id,
			mtr_amr_trans_date,
			mtr_amr_position_cd,
			mtr_amr_request_type,
			mtr_amr_priority_type,
			mtr_amr_value_type
		) VALUES (
			@pd_work_date,
			pi_work_month,
			@pi_mst_id,
			pd_mtr_amr_trans_date,
			ps_mtr_amr_position_cd,
			ps_mtr_amr_request_type,
			pi_mtr_amr_priority_type,
			pi_mtr_amr_value_type
		)
		ON DUPLICATE KEY UPDATE
			mtr_amr_trans_date = VALUES(mtr_amr_trans_date),
			mtr_amr_priority_type = VALUES(mtr_amr_priority_type),
			mtr_amr_value_type = VALUES(mtr_amr_value_type);

		SET pd_WorkDate = @pd_work_date;
		SET ps_ShiftCd = @ps_shift_cd;
		SET pi_mst_id = @pi_mst_id;
		
		SET pi_Out = 1;
	ELSE 
		SET pi_Out = -1;
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_dataerror_chksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_dataerror_chksum`(
	pd_mtr_error_work_date DATE,
	ps_mtr_error_shift_cd VARCHAR(10),
    pd_mtr_error_trans_date timestamp(6),
	ps_mtr_error_line_cd varchar(30),
	ps_mtr_error_dept_cd varchar(30),
	ps_mtr_error_equip_cd varchar(30),
	ps_mtr_error_final_part_cd varchar(30),
	ps_mtr_error_part_cd varchar(30),
	pi_mtr_error_seqno smallint unsigned,
	pi_mtr_error_hh tinyint unsigned,
	pi_mtr_error_mm tinyint unsigned,
	pi_mtr_error_ss tinyint unsigned,
	ps_mtr_error_errcode int unsigned,
	pi_mtr_error_repair_time int unsigned,
    pd_mtr_error_create_date TIMESTAMP(6),
	ps_mtr_error_serial_no varchar(30),

   OUT pi_Out int,
   OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/12/10
        Description: ghi thong tin loi
        Change logs:
    */
    DECLARE pi_work_month int unsigned;
    DECLARE pd_mtr_sumer_err_date datetime;
    DECLARE pi_mtr_sumer_line_event_type_id int;
    DECLARE pd_mtr_sumer_err_date_end datetime;
    
	DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
    /*CALL usp_auto_vfa_work_datatime_check(pd_mtr_error_trans_date,
											ps_mtr_error_line_cd,
											@pi_Out,
											@ps_Message);*/
	
    CALL usp_auto_vfa_work_datatime_checknew(pd_mtr_error_trans_date,
											ps_mtr_error_line_cd,
											pd_mtr_error_work_date,
											ps_mtr_error_shift_cd,
                                            0,
											@pi_Out,
											@ps_Message);
	
    # Truong hop khong nam trong khung gio cho phep nhan du lieu thi thoat thu tuc
	IF @pi_Out IS NULL THEN
		LEAVE lblSP;
    END IF;
    
	CALL usp_auto_vfa_work_key_get(pd_mtr_error_trans_date, 
								  pd_mtr_error_work_date,
								  ps_mtr_error_shift_cd,
								  ps_mtr_error_line_cd,
								  ps_mtr_error_equip_cd,
								  ps_mtr_error_final_part_cd,
								  ps_mtr_error_part_cd,
								  ps_mtr_error_dept_cd,
                                  
								  @pi_mst_id,
								  @pi_Out,
								  @ps_Message);
                                  
	SET pi_work_month = MONTH(pd_mtr_error_work_date);
    
	SET pd_mtr_sumer_err_date = CONCAT(cast(pd_mtr_error_trans_date as date), ' ', LPAD(pi_mtr_error_hh, 2, '0'), ':', LPAD(pi_mtr_error_mm, 2, '0'), ':', LPAD(pi_mtr_error_ss, 2, '0')); 
    -- IF pd_mtr_sumer_err_date > NOW() THEN
    -- Neu gio bat dau loi > gio gui loi thi tru di 1 ngay
	IF pd_mtr_sumer_err_date > pd_mtr_error_trans_date THEN
		SET pd_mtr_sumer_err_date = DATE_SUB(pd_mtr_sumer_err_date, INTERVAL 1 DAY);
    END IF;
    
    -- Loi 9999 bi tinh thoi gian bat day phat sinh tre 60 nen phai tu tru ra
    IF ps_mtr_error_errcode = 9999 THEN
		SET pd_mtr_sumer_err_date = pd_mtr_sumer_err_date - INTERVAL 60 SECOND;
    END IF;
    
    -- Tinh ra ngay gio ket thuc loi
    SET pd_mtr_sumer_err_date_end = DATE_ADD(pd_mtr_sumer_err_date, INTERVAL pi_mtr_error_repair_time SECOND);
    
    -- Kiem tra thoi gian loi co xay ra trong ca hay khong
    IF NOT EXISTS(SELECT 1
				FROM  vfa_work_plan
				WHERE work_date = pd_mtr_error_work_date
					AND shift_cd = ps_mtr_error_shift_cd
					AND line_cd = ps_mtr_error_line_cd
					AND is_active = 1
					AND pd_mtr_sumer_err_date < to_work_datetime
                    AND pd_mtr_sumer_err_date_end > from_work_datetime) THEN
		SET pi_mtr_sumer_line_event_type_id = 0; -- Dien ra ngoai gio lam viec
	ELSE
		SELECT vpe.line_event_type_id INTO pi_mtr_sumer_line_event_type_id
		FROM vfa_work_plan_event AS vpe
		WHERE vpe.plan_id = (
			SELECT vp.plan_id FROM vfa_work_plan AS vp
			WHERE vp.work_date = pd_mtr_error_work_date
				AND vp.shift_cd  = ps_mtr_error_shift_cd
				AND vp.line_cd   = ps_mtr_error_line_cd
				AND vp.is_active = 1)
			AND vpe.from_datetime <= NOW()
			AND (vpe.to_datetime IS NULL OR vpe.to_datetime > NOW());

    END IF;
    
	INSERT IGNORE INTO vfa_mtr_sum_dataerror (
		mtr_mst_work_date,
		mtr_mst_id,
		mtr_sumer_seqno,
		mtr_sumer_hh,
		mtr_sumer_mm,
		mtr_sumer_ss,
		mtr_sumer_trans_date,
		mtr_sumer_errcode,
		mtr_sumer_repair_time,
		mtr_sumer_create_date,
		mtr_sumer_err_date,
		mtr_sumer_err_date_end,
		mtr_sumer_serial_no,
        mtr_sumer_line_event_type_id) 
			VALUES (
					pd_mtr_error_work_date,
					@pi_mst_id,
					pi_mtr_error_seqno,
					pi_mtr_error_hh,
					pi_mtr_error_mm,
					pi_mtr_error_ss,
					pd_mtr_error_trans_date,
					ps_mtr_error_errcode,
					pi_mtr_error_repair_time,
					pd_mtr_error_create_date,
					pd_mtr_sumer_err_date,
					pd_mtr_sumer_err_date_end,
					ps_mtr_error_serial_no,
                    pi_mtr_sumer_line_event_type_id
				)
				ON DUPLICATE KEY UPDATE
					mtr_sumer_repair_time = VALUES(mtr_sumer_repair_time),
					mtr_sumer_err_date_end = VALUES(mtr_sumer_err_date_end);
                    
    -- Tinh toan lai so luong loi cua may neu loi dien tra khong nam trong bat ky su kien nao
    IF pi_mtr_sumer_line_event_type_id IS NULL THEN
		UPDATE vfa_mtr_sum_mainmax
			SET mtr_summx_error_count_new = IFNULL(mtr_summx_error_count_new, 0) + 1
		WHERE mtr_mst_work_date = pd_mtr_error_work_date
        AND mtr_mst_work_month = MONTH(pd_mtr_error_work_date)
        AND mtr_mst_id = @pi_mst_id;
    END IF;

END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_datamain_chksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_datamain_chksum`(
	IN pd_mtr_main_work_date DATE,
	IN ps_mtr_main_shift_cd VARCHAR(10),
	IN pd_mtr_main_trans_date TIMESTAMP(6),
	IN ps_mtr_main_line_cd varchar(30),
	IN ps_mtr_main_dept_cd varchar(30),
    IN ps_mtr_main_final_part_cd varchar(50),
	IN ps_mtr_main_equip_cd varchar(30),
	IN ps_mtr_main_part_cd varchar(50),
	IN pi_mtr_main_pro_qty int unsigned,
	IN pi_mtr_main_equip_status tinyint unsigned,
	IN pi_mtr_main_reject_qty int unsigned,
	IN pi_mtr_main_error_count int unsigned,
	IN pi_mtr_main_online_time int unsigned,
	IN pi_mtr_main_errprocess_time int unsigned,
	IN pi_mtr_main_pause_time int unsigned,
	IN pi_mtr_main_pre_wait_time int unsigned,
	IN ps_mtr_main_reject_lst varchar(4000),
	IN pi_mtr_main_errworkprocess_time int unsigned,

	IN pi_mtr_main_online_time_spm int unsigned,
	IN pi_mtr_main_wait_time_pre_process int unsigned,
	IN pi_mtr_main_wait_time_next_process int unsigned,
	IN pi_mtr_main_wait_time_assembly int unsigned,
	IN pi_mtr_main_wait_time_rmv_scrap int unsigned,

	IN pd_mtr_main_create_date TIMESTAMP(6),

    IN pd_mtr_main_wait_time_clear int unsigned,

    IN ps_mtr_main_prod_qty_lst varchar(4000),

    IN pi_mtr_main_errcode INT,
	IN ps_mtr_main_serial_no varchar(30),



    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN


	DECLARE pd_round_trans_date datetime;
	DECLARE pd_last_round_trans_date datetime;
    DECLARE pd_round_trans_date_min datetime;


	DECLARE pi_work_month int unsigned;
	DECLARE pi_last_sumspm_time float;
	DECLARE pi_last_sumspm_qty int;
	DECLARE pi_cur_sumspm_time float;
	DECLARE pi_cur_pro_qty int;
	DECLARE pi_cur_sumspm_sum_time double;
	DECLARE pf_spm float;
	DECLARE pf_spm_real float;
	DECLARE pi_max_pro_qty int unsigned;
	DECLARE pi_max_trans_date TIMESTAMP(6);
	DECLARE pi_eqm_last_status int;
	DECLARE pi_eqm_last_pro_cd varchar(50);
	DECLARE ps_eqm_last_serial_no varchar(30);
	DECLARE pi_emq_last_serial_trans_date TIMESTAMP(6);
	DECLARE pi_TimeStatus int;
	DECLARE pi_mtr_main_pro_qty_uncombine int;
	DECLARE pi_max_pro_qty_uncombine int;
	DECLARE pi_start_error_count int;
	DECLARE pi_last_mtr_sumspm_smp float;
	DECLARE pi_last_mtr_sumspm_pause_time int;
	DECLARE pi_last_mtr_sumspm_errprocess_time int;
	DECLARE pi_last_mtr_sumspm_pre_wait_time INT;
    DECLARE pi_last_mtr_sumspm_online_time_spm INT;
    DECLARE ps_mtr_main_equip_id varchar(30);
    DECLARE pi_mtr_sumspm_5mavg float;
    DECLARE pi_mtr_sts_is_m04_wo int;
    DECLARE pi_mtr_main_equip_status_recal tinyint unsigned;
    DECLARE pi_line_event_type_id int;
    DECLARE pi_last_line_event_type_id int;
    DECLARE pi_work_plan_id bigint;
    DECLARE pi_spm_rate float;
    DECLARE pi_equipmentgroup_id INT;

    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN

    END;



    #SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;



    SELECT equipment_id, equipmentgroup_id INTO ps_mtr_main_equip_id, pi_equipmentgroup_id
		FROM list_equipment
        WHERE equipment_plc_cd = ps_mtr_main_equip_cd;

	SELECT group_spm_rate INTO pi_spm_rate
		FROM list_linespecification
        WHERE line_id = ps_mtr_main_line_cd
        AND equipmentgroup_id = pi_equipmentgroup_id;

	CALL usp_auto_vfa_work_datatime_checknew(pd_mtr_main_trans_date,
											ps_mtr_main_line_cd,
											pd_mtr_main_work_date,
											ps_mtr_main_shift_cd,
                                            pi_mtr_main_pro_qty,
											@pi_Out,
											@ps_Message);


	IF @pi_Out IS NULL THEN
		LEAVE lblSP;
    END IF;

    SET pi_TimeStatus =  @pi_Out;

	CALL usp_auto_vfa_work_key_get(pd_mtr_main_trans_date,
								  pd_mtr_main_work_date,
								  ps_mtr_main_shift_cd,
								  ps_mtr_main_line_cd,
								  ps_mtr_main_equip_id,
								  ps_mtr_main_final_part_cd,
								  ps_mtr_main_part_cd,
								  ps_mtr_main_dept_cd,

								  @pi_mst_id,
								  @pi_Out,
								  @ps_Message);

	SET pi_work_month = MONTH(pd_mtr_main_work_date);


		UPDATE vfa_mtr_sum_master
			SET mtr_mst_last_activity_date = NOW()
		WHERE mtr_mst_work_date = pd_mtr_main_work_date
			AND mtr_mst_work_month = pi_work_month
			AND mtr_mst_id = @pi_mst_id;



    SELECT mtr_summx_equip_status, mtr_summx_program_code, mtr_summx_serial_no, mtr_summx_pro_qty, mtr_summx_trans_date, mtr_summx_pro_qty_uncombine
				INTO pi_eqm_last_status, pi_eqm_last_pro_cd, ps_eqm_last_serial_no, pi_max_pro_qty, pi_max_trans_date, pi_max_pro_qty_uncombine
			FROM vfa_mtr_sum_mainmax
			WHERE mtr_mst_work_date = pd_mtr_main_work_date
				AND mtr_mst_work_month = pi_work_month
				AND mtr_mst_id = @pi_mst_id
			LIMIT 1;


	SET pi_mtr_main_pro_qty_uncombine = pi_mtr_main_pro_qty;
    IF (pi_max_trans_date < pd_mtr_main_trans_date AND IFNULL(ps_eqm_last_serial_no, '') != IFNULL(ps_mtr_main_serial_no, '') ) THEN
		SET pi_mtr_main_pro_qty = pi_mtr_main_pro_qty + IFNULL(pi_max_pro_qty, 0);
    END IF;



    SET pd_round_trans_date_min = DATE_FORMAT(pd_mtr_main_trans_date, '%Y-%m-%d %H:%i:00');

    IF NOT EXISTS(SELECT 1 FROM vfa_mtr_sum_main_bymin
						WHERE mtr_mst_work_date = pd_mtr_main_work_date
						AND mtr_mst_work_month = pi_work_month
						AND mtr_mst_id = @pi_mst_id
						AND mtr_sum_trans_date_minute = pd_round_trans_date_min) THEN

		INSERT IGNORE INTO vfa_mtr_sum_main_bymin
							(mtr_mst_work_date,
							 mtr_mst_id,
                             mtr_sum_trans_date_minute,
							 mtr_sum_trans_date,
							 mtr_sum_pro_qty,
							 mtr_sum_equip_status,
							 mtr_sum_reject_qty,
							 mtr_sum_error_count,
							 mtr_sum_online_time,
							 mtr_sum_errprocess_time,
							 mtr_sum_pause_time,
							 mtr_sum_pre_wait_time,
							 mtr_sum_reject_lst,
							 mtr_sum_errworkprocess_time,
							 mtr_sum_online_time_spm,
							 mtr_sum_wait_time_pre_process,
							 mtr_sum_wait_time_next_process,
							 mtr_sum_wait_time_assembly,
							 mtr_sum_wait_time_rmv_scrap,
                             mtr_sum_wait_time_clear,
							 mtr_sum_create_date,
                             mtr_sum_errcode,
                             mtr_sum_pro_qty_uncombine)
				VALUES(pd_mtr_main_work_date,
						@pi_mst_id,
                        pd_round_trans_date_min,
						pd_mtr_main_trans_date,
						pi_mtr_main_pro_qty,
						pi_mtr_main_equip_status,
						pi_mtr_main_reject_qty,
						pi_mtr_main_error_count,
						pi_mtr_main_online_time,
						pi_mtr_main_errprocess_time,
						pi_mtr_main_pause_time,
						pi_mtr_main_pre_wait_time,
						ps_mtr_main_reject_lst,
						pi_mtr_main_errworkprocess_time,
						pi_mtr_main_online_time_spm,
						pi_mtr_main_wait_time_pre_process,
						pi_mtr_main_wait_time_next_process,
						pi_mtr_main_wait_time_assembly,
						pi_mtr_main_wait_time_rmv_scrap,
                        pd_mtr_main_wait_time_clear,
						pd_mtr_main_create_date,
                        pi_mtr_main_errcode,
                        pi_mtr_main_pro_qty_uncombine
					);
    END IF;


	SELECT plan_id INTO pi_work_plan_id FROM vfa_work_plan
    WHERE  work_date = pd_mtr_main_work_date
        AND shift_cd = ps_mtr_main_shift_cd
        AND line_cd = ps_mtr_main_line_cd

	ORDER BY plan_id DESC
	LIMIT 1;

    IF pi_work_plan_id IS NOT NULL THEN

		INSERT INTO vfa_mtr_sum_main_byevent (
			mtr_mst_work_date,
			mtr_mst_id,
			plan_event_id,
			mtr_event_trans_date_start,
			mtr_event_pro_qty_start,
			mtr_event_error_count_start,
			mtr_event_errprocess_time_start,
			mtr_event_trans_date_end,
			mtr_event_pro_qty_end,
			mtr_event_error_count_end,
			mtr_event_errprocess_time_end,
			mtr_event_sum_error_count,
			mtr_event_sum_errprocess_time)
		SELECT pd_mtr_main_work_date,
			@pi_mst_id,
			wpe.plan_event_id,
			pd_mtr_main_trans_date,
			pi_mtr_main_pro_qty,
			pi_mtr_main_error_count,
			pi_mtr_main_errprocess_time,
			pd_mtr_main_trans_date,
			pi_mtr_main_pro_qty,
			pi_mtr_main_error_count,
			pi_mtr_main_errprocess_time,
			0,
			0
		FROM vfa_work_plan_event AS wpe
		LEFT JOIN vfa_mtr_sum_main_byevent AS mbe
			ON mbe.plan_event_id = wpe.plan_event_id
			AND mbe.mtr_mst_work_date = pd_mtr_main_work_date
			AND mbe.mtr_mst_work_month = pi_work_month
			AND mbe.mtr_mst_id = @pi_mst_id
		WHERE wpe.plan_id = pi_work_plan_id
			AND wpe.to_datetime IS NOT NULL
			AND wpe.to_datetime <= NOW()
			AND pd_mtr_main_trans_date >= wpe.to_datetime
			AND (mbe.plan_event_id IS NULL OR mbe.mtr_event_trans_date_end IS NULL)
		ON DUPLICATE KEY UPDATE
			vfa_mtr_sum_main_byevent.mtr_event_trans_date_end = pd_mtr_main_trans_date,
			vfa_mtr_sum_main_byevent.mtr_event_pro_qty_end = pi_mtr_main_pro_qty,
			vfa_mtr_sum_main_byevent.mtr_event_error_count_end = pi_mtr_main_error_count,
			vfa_mtr_sum_main_byevent.mtr_event_errprocess_time_end = pi_mtr_main_errprocess_time,
			vfa_mtr_sum_main_byevent.mtr_event_sum_error_count = GREATEST(CAST(pi_mtr_main_error_count AS SIGNED) - CAST(vfa_mtr_sum_main_byevent.mtr_event_error_count_start AS SIGNED), 0),
			vfa_mtr_sum_main_byevent.mtr_event_sum_errprocess_time = GREATEST(CAST(pi_mtr_main_errprocess_time AS SIGNED) - CAST(vfa_mtr_sum_main_byevent.mtr_event_errprocess_time_start AS SIGNED), 0);


		INSERT INTO vfa_mtr_sum_main_byevent (
			mtr_mst_work_date,
			mtr_mst_id,
			plan_event_id,
			mtr_event_trans_date_start,
			mtr_event_pro_qty_start,
			mtr_event_error_count_start,
			mtr_event_errprocess_time_start,
			mtr_event_pro_qty_end,
			mtr_event_error_count_end,
			mtr_event_errprocess_time_end,
			mtr_event_sum_error_count,
			mtr_event_sum_errprocess_time)
		SELECT pd_mtr_main_work_date,
			@pi_mst_id,
			pe.plan_event_id,
			pd_mtr_main_trans_date,
			pi_mtr_main_pro_qty,
			pi_mtr_main_error_count,
			pi_mtr_main_errprocess_time,
			pi_mtr_main_pro_qty,
			pi_mtr_main_error_count,
			pi_mtr_main_errprocess_time,
			0,
			0
		FROM (
			SELECT plan_event_id FROM vfa_work_plan_event
			WHERE plan_id = pi_work_plan_id
			  AND pd_mtr_main_trans_date >= from_datetime
			  AND (to_datetime IS NULL OR pd_mtr_main_trans_date < to_datetime)
			ORDER BY from_datetime LIMIT 1
		) AS pe
		ON DUPLICATE KEY UPDATE
			mtr_event_pro_qty_end = pi_mtr_main_pro_qty,
			mtr_event_error_count_end = pi_mtr_main_error_count,
			mtr_event_errprocess_time_end = pi_mtr_main_errprocess_time,
			mtr_event_sum_error_count = GREATEST(CAST(pi_mtr_main_error_count AS SIGNED) - CAST(mtr_event_error_count_start AS SIGNED), 0),
			mtr_event_sum_errprocess_time = GREATEST(CAST(pi_mtr_main_errprocess_time AS SIGNED) - CAST(mtr_event_errprocess_time_start AS SIGNED), 0);
    END IF;


	IF EXISTS(SELECT 1 FROM  vfa_work_plan
						WHERE work_date = pd_mtr_main_work_date
							AND shift_cd = ps_mtr_main_shift_cd
							AND line_cd = ps_mtr_main_line_cd
							AND from_work_datetime >= pd_mtr_main_trans_date) THEN
		UPDATE vfa_mtr_sum_master
			SET mtr_mst_start_qty = pi_mtr_main_pro_qty,
				mtr_mst_start_error_time = pi_mtr_main_errprocess_time,
				mtr_mst_start_error_count = pi_mtr_main_error_count,
				mtr_mst_start_update_date = pd_mtr_main_trans_date
		WHERE mtr_mst_work_date = pd_mtr_main_work_date
			AND mtr_mst_work_month = pi_work_month
			AND mtr_mst_id = @pi_mst_id;
	END IF;


	IF EXISTS(SELECT 1 FROM  vfa_work_plan
						WHERE work_date = pd_mtr_main_work_date
							AND shift_cd = ps_mtr_main_shift_cd
							AND line_cd = ps_mtr_main_line_cd
							AND pd_mtr_main_trans_date BETWEEN
									DATE_ADD(from_work_datetime, INTERVAL 1 MINUTE) AND  DATE_ADD(from_work_datetime, INTERVAL 2 MINUTE)) THEN
		WITH PLAN AS (SELECT * FROM  vfa_work_plan
						WHERE work_date = pd_mtr_main_work_date
							AND shift_cd = ps_mtr_main_shift_cd
							AND line_cd = ps_mtr_main_line_cd
							LIMIT 1)
		SELECT COUNT(*) INTO pi_start_error_count
			FROM vfa_mtr_sum_dataerror
			WHERE mtr_mst_work_date = pd_mtr_main_work_date
			AND mtr_mst_work_month = pi_work_month
			AND mtr_mst_id = @pi_mst_id

			AND mtr_sumer_err_date_end < (SELECT from_work_datetime FROM PLAN);

		UPDATE vfa_mtr_sum_master
			SET mtr_mst_start_error_count = pi_start_error_count,
				mtr_mst_start_error_update_date = pd_mtr_main_trans_date
		WHERE mtr_mst_work_date = pd_mtr_main_work_date
			AND mtr_mst_work_month = pi_work_month
			AND mtr_mst_id = @pi_mst_id;
	END IF;


    IF pi_TimeStatus = 2 OR pi_TimeStatus = 3 THEN
		INSERT INTO vfa_mtr_sum_mainmax
					(mtr_mst_work_date,
					mtr_mst_id,
					mtr_summx_trans_date,
					mtr_summx_pro_qty,
					mtr_summx_equip_status,
					mtr_summx_reject_qty,
					mtr_summx_error_count,
					mtr_summx_online_time,
					mtr_summx_errprocess_time,
					mtr_summx_pause_time,
					mtr_summx_pre_wait_time,
					mtr_summx_reject_lst,
					mtr_summx_errworkprocess_time,
					mtr_summx_online_time_spm,
					mtr_summx_wait_time_pre_process,
					mtr_summx_wait_time_next_process,
					mtr_summx_wait_time_assembly,
					mtr_summx_wait_time_rmv_scrap,
					mtr_summx_wait_time_clear,
					mtr_summx_prod_qty_lst,
					mtr_summx_create_date,
					mtr_summx_errcode,
					mtr_summx_program_code,
					mtr_summx_serial_no,
					mtr_summx_pro_qty_uncombine,
                    mtr_summx_ng_spm_count,
                    mtr_summx_ng_err_count)
					VALUES
						(pd_mtr_main_work_date,
						@pi_mst_id,
						pd_mtr_main_trans_date,
						pi_mtr_main_pro_qty,
						pi_mtr_main_equip_status,
						pi_mtr_main_reject_qty,
						pi_mtr_main_error_count,
						pi_mtr_main_online_time,
						pi_mtr_main_errprocess_time,
						pi_mtr_main_pause_time,
						pi_mtr_main_pre_wait_time,
						ps_mtr_main_reject_lst,
						pi_mtr_main_errworkprocess_time,
						pi_mtr_main_online_time_spm,
						pi_mtr_main_wait_time_pre_process,
						pi_mtr_main_wait_time_next_process,
						pi_mtr_main_wait_time_assembly,
						pi_mtr_main_wait_time_rmv_scrap,
						pd_mtr_main_wait_time_clear,
						ps_mtr_main_prod_qty_lst,
						pd_mtr_main_create_date,
						pi_mtr_main_errcode,
						ps_mtr_main_part_cd,
						ps_mtr_main_serial_no,
						pi_mtr_main_pro_qty_uncombine,
                        0,
                        0)
				ON DUPLICATE KEY UPDATE
							mtr_summx_trans_date = VALUES(mtr_summx_trans_date),
							mtr_summx_pro_qty = VALUES(mtr_summx_pro_qty),
							mtr_summx_equip_status = VALUES(mtr_summx_equip_status),
							mtr_summx_reject_qty = VALUES(mtr_summx_reject_qty),
							mtr_summx_error_count = VALUES(mtr_summx_error_count),
							mtr_summx_online_time = VALUES(mtr_summx_online_time),
							mtr_summx_errprocess_time = VALUES(mtr_summx_errprocess_time),
							mtr_summx_pause_time = VALUES(mtr_summx_pause_time),
							mtr_summx_pre_wait_time = VALUES(mtr_summx_pre_wait_time),
							mtr_summx_reject_lst = VALUES(mtr_summx_reject_lst),
							mtr_summx_errworkprocess_time = VALUES(mtr_summx_errworkprocess_time),
							mtr_summx_online_time_spm = VALUES(mtr_summx_online_time_spm),
							mtr_summx_wait_time_pre_process = VALUES(mtr_summx_wait_time_pre_process),
							mtr_summx_wait_time_next_process = VALUES(mtr_summx_wait_time_next_process),
							mtr_summx_wait_time_assembly = VALUES(mtr_summx_wait_time_assembly),
							mtr_summx_wait_time_rmv_scrap = VALUES(mtr_summx_wait_time_rmv_scrap),
							mtr_summx_wait_time_clear = VALUES(mtr_summx_wait_time_clear),
							mtr_summx_prod_qty_lst = VALUES(mtr_summx_prod_qty_lst),
							mtr_summx_update_date = NOW(),
							mtr_summx_errcode = VALUES(mtr_summx_errcode),
							mtr_summx_program_code = VALUES(mtr_summx_program_code),
							mtr_summx_serial_no = VALUES(mtr_summx_serial_no),
							mtr_summx_pro_qty_uncombine = VALUES(mtr_summx_pro_qty_uncombine);
	END IF;


    IF EXISTS(SELECT 1 FROM list_equipment WHERE equipment_id = ps_mtr_main_equip_cd AND is_active = 1)
			AND (HOUR(pd_mtr_main_trans_date) != 7 OR MINUTE(pd_mtr_main_trans_date) != 0)
			AND (HOUR(pd_mtr_main_trans_date) != 19 OR MINUTE(pd_mtr_main_trans_date) != 0)
			AND SECOND(pd_mtr_main_trans_date) = 0 THEN

		SET pd_round_trans_date = DATE_FORMAT(pd_mtr_main_trans_date, '%Y-%m-%d %H:%i:%s');

        SET pd_last_round_trans_date = pd_round_trans_date - INTERVAL 1 MINUTE;


        IF NOT EXISTS(SELECT 1 FROM vfa_mtr_sum_main_spm
														WHERE mtr_mst_work_date = pd_mtr_main_work_date
														AND mtr_mst_work_month = pi_work_month
														AND mtr_mst_id = @pi_mst_id
														AND mtr_sumspm_round_trans_date = pd_round_trans_date) THEN

                SET pi_last_sumspm_time = 0;
                SET pi_last_sumspm_qty = 0;

                SELECT mtr_sumspm_sum_time, mtr_sumspm_sum_qty, mtr_sumspm_smp, mtr_sumspm_pause_time, mtr_sumspm_errprocess_time, mtr_sumspm_pre_wait_time, pi_last_mtr_sumspm_online_time_spm
					    into pi_last_sumspm_time, pi_last_sumspm_qty, pi_last_mtr_sumspm_smp, pi_last_mtr_sumspm_pause_time, pi_last_mtr_sumspm_errprocess_time, pi_last_mtr_sumspm_pre_wait_time, pi_last_mtr_sumspm_online_time_spm
					FROM vfa_mtr_sum_main_spm
                    WHERE mtr_mst_work_date = pd_mtr_main_work_date
											AND mtr_mst_work_month = pi_work_month
											AND mtr_mst_id = @pi_mst_id
											AND mtr_sumspm_round_trans_date = pd_last_round_trans_date;

                SET pi_cur_sumspm_sum_time = pi_mtr_main_online_time_spm + pi_mtr_main_wait_time_assembly   ;

                SET pi_cur_sumspm_time = (pi_cur_sumspm_sum_time - pi_last_sumspm_time)/60;
                SET pi_cur_pro_qty = cast(pi_mtr_main_pro_qty as signed) - pi_last_sumspm_qty;

                IF pi_cur_sumspm_time = 0 THEN
					SET pi_cur_sumspm_time = pi_last_sumspm_time;
				END IF;


				IF  pi_cur_sumspm_time = 0 or pi_cur_pro_qty = 0

                    or pi_last_mtr_sumspm_pause_time != pi_mtr_main_pause_time
                    or pi_last_mtr_sumspm_errprocess_time != pi_mtr_main_errprocess_time
                    or pi_mtr_main_pre_wait_time - ifnull(pi_last_mtr_sumspm_pre_wait_time, 0) > 2
                    or pi_mtr_main_online_time_spm - ifnull(pi_last_mtr_sumspm_online_time_spm, 0) < 58
			    THEN


                    SET pf_spm_real = 0;

                    SET pf_spm = pf_spm_real;


                ELSE
					SET pf_spm = pi_cur_pro_qty / pi_cur_sumspm_time;
                    SET pf_spm_real = pf_spm;
                END IF;

				INSERT IGNORE INTO vfa_mtr_sum_main_spm
					(mtr_mst_work_date,
					mtr_mst_work_month,
					mtr_mst_id,
					mtr_sumspm_round_trans_date,
					mtr_sumspm_trans_date,
					mtr_sumspm_time,
					mtr_sumspm_qty,
                    mtr_sumspm_smp,
                    mtr_sumspm_smpreal,
                    mtr_sumspm_formula2,
                    mtr_sumspm_formula1,
                    mtr_sumspm_sum_time,
                    mtr_sumspm_sum_qty,
                    mtr_sumspm_equip_status,
                    mtr_sumspm_pause_time,
                    mtr_sumspm_errprocess_time,
                    mtr_sumspm_pre_wait_time,
                    mtr_sumspm_online_time_spm)
					VALUES(pd_mtr_main_work_date,
							pi_work_month,
							@pi_mst_id,
							pd_round_trans_date,
							pd_mtr_main_trans_date,
							pi_cur_sumspm_time,
							pi_cur_pro_qty,
							pf_spm,
                            pf_spm_real,
							concat("(", pi_mtr_main_online_time_spm, " + ", pi_mtr_main_wait_time_assembly, ' - ', pi_last_sumspm_time, ")/60"),
                            concat(pi_mtr_main_pro_qty, " - ", pi_last_sumspm_qty),
                            pi_cur_sumspm_sum_time,
                            pi_mtr_main_pro_qty,
                            pi_mtr_main_equip_status,
                            pi_mtr_main_pause_time,
                            pi_mtr_main_errprocess_time,
                            pi_mtr_main_pre_wait_time,
                            pi_mtr_main_online_time_spm
                            );


				SELECT AVG(mtr_sumspm_smp) INTO pi_mtr_sumspm_5mavg
					FROM
						(SELECT mtr_sumspm_smp
								FROM vfa_mtr_sum_main_spm
								WHERE mtr_mst_work_date = pd_mtr_main_work_date
									AND mtr_mst_work_month = pi_work_month
									AND mtr_mst_id = @pi_mst_id
									AND mtr_sumspm_smp != 0
								ORDER BY mtr_sumspm_round_trans_date DESC
							LIMIT 5) LSPM;

                UPDATE vfa_mtr_sum_main_spm
					SET mtr_sumspm_5mavg = pi_mtr_sumspm_5mavg
				WHERE mtr_mst_work_date = pd_mtr_main_work_date
					AND mtr_mst_work_month = pi_work_month
					AND mtr_mst_id = @pi_mst_id
					AND mtr_sumspm_round_trans_date = pd_round_trans_date;


                UPDATE vfa_mtr_sum_mainmax
				SET mtr_summx_pro_spm = pf_spm,
					mtr_summx_pro_5avgspm = pi_mtr_sumspm_5mavg,
                    mtr_summx_ng_spm_count = if(mtr_summx_pro_qty > 0 and pf_spm < pi_spm_rate, mtr_summx_ng_spm_count + 1, 0), #Dem so lan spm khong dat lien tuc
                    mtr_summx_ng_err_count = if(mtr_summx_pro_qty > 0 and pi_mtr_main_equip_status = 2, mtr_summx_ng_err_count + 1, 0) #Dem so lan loi lien tuc
				WHERE mtr_mst_work_date = pd_mtr_main_work_date
                    AND mtr_mst_work_month = pi_work_month
                    AND mtr_mst_id = @pi_mst_id;
        END IF;
    END IF;


    IF pi_TimeStatus = 2 THEN

			SELECT line_event_type_id INTO pi_line_event_type_id
            FROM vfa_work_plan_event
            WHERE plan_id = pi_work_plan_id
				AND from_datetime <= now()
                AND (to_datetime is null or to_datetime > now());


            SELECT mtr_sts_line_event_type_id into pi_last_line_event_type_id
            FROM vfa_mtr_sum_main_equipstatus
			WHERE mtr_mst_work_date = pd_mtr_main_work_date
				AND mtr_mst_work_month = pi_work_month
				AND mtr_mst_id = @pi_mst_id
				AND mtr_sts_is_wait_update = 1;


		IF (ifnull(pi_eqm_last_status, 0) != pi_mtr_main_equip_status
			OR ifnull(pi_last_line_event_type_id, 0) != ifnull(pi_line_event_type_id, 0))
					  THEN


			UPDATE vfa_mtr_sum_main_equipstatus
				SET mtr_sts_end_time = pd_mtr_main_trans_date,
					mtr_sts_is_wait_update = 0,
                    mtr_sts_total_in_second = TIMESTAMPDIFF(SECOND, mtr_sts_begin_time, pd_mtr_main_trans_date)
			WHERE mtr_mst_work_date = pd_mtr_main_work_date
				AND mtr_mst_work_month = pi_work_month
				AND mtr_mst_id = @pi_mst_id
				AND mtr_sts_is_wait_update = 1;

			INSERT IGNORE INTO vfa_mtr_sum_main_equipstatus
				(mtr_mst_work_date,
				mtr_mst_work_month,
				mtr_mst_id,
				mtr_sts_begin_time,
				mtr_sts_equip_status,
				mtr_sts_is_wait_update,

                mtr_sts_line_event_type_id)
				VALUES
					(pd_mtr_main_work_date,
					pi_work_month,
					@pi_mst_id,
					pd_mtr_main_trans_date,
					pi_mtr_main_equip_status,
					1,

                    pi_line_event_type_id);
		END IF;
	END IF;


    IF   ifnull(pi_eqm_last_pro_cd, '') != ps_mtr_main_part_cd
			  THEN
		INSERT IGNORE INTO vfa_mtr_sum_master_his_program
			(mtr_mst_work_date,
			mtr_mst_id,
			mtr_mhis_trans_date,
			mtr_mhis_program_cd)
			VALUES
				(pd_mtr_main_work_date,
				@pi_mst_id,
				pd_mtr_main_trans_date,
				ps_mtr_main_part_cd);
	END IF;


    IF   ifnull(ps_eqm_last_serial_no, '') != ps_mtr_main_serial_no
		  THEN


		UPDATE vfa_mtr_sum_master_his_serialno
			SET mtr_shis_prod_qty = pi_max_pro_qty_uncombine,
				mtr_shis_update_date = now()
		WHERE mtr_mst_work_date = pd_mtr_main_work_date
                                    AND mtr_mst_id = @pi_mst_id
                                    AND mtr_shis_trans_date < pd_mtr_main_trans_date
                                    AND mtr_shis_serial_no = ps_eqm_last_serial_no
                                    AND mtr_shis_prod_qty IS NULL;

        INSERT IGNORE INTO vfa_mtr_sum_master_his_serialno
			(mtr_mst_work_date,
			mtr_mst_id,
			mtr_shis_trans_date,
			mtr_shis_serial_no)
			VALUES
			(pd_mtr_main_work_date,
			@pi_mst_id,
			pd_mtr_main_trans_date,
			ps_mtr_main_serial_no);

    END IF;

	SET pi_Out = 1;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_datamain_clear` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_datamain_clear`(
    IN ps_ActionType varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/11/20
        Description: xoa du lieu sau khi chot
        Change logs:
    */
#delete from ztest_genre where id = 1;
	#SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;

	DECLARE iDayOfWeek tinyint;
    DECLARE iMonthOfYear tinyint;
    DECLARE dToday date;
    DECLARE iDayOfMonth tinyint;
    DECLARE dFromDate date;
    DECLARE dToDate date;
    DECLARE dLessFromDate date;
    
    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
    SET dToday = NOW();
    SET iDayOfWeek = dayofweek(dToday);
    SET iMonthOfYear = MONTH(dToday);
    SET iDayOfMonth = dayofmonth(dToday);
    
    # Xu ly hang tuan
	IF(ps_ActionType = 'PRO_WEEK') THEN
		/*DELETE FROM vfa_mtr_datamain
			WHERE mtr_main_create_date < DATE_SUB(NOW(), INTERVAL 24 HOUR);
		
        OPTIMIZE TABLE vfa_mtr_datamain;
        
        DELETE FROM vfa_mtr_datameasure
			WHERE mtr_measure_create_date < DATE_SUB(NOW(), INTERVAL 24 HOUR);
            
		OPTIMIZE TABLE vfa_mtr_datameasure;*/
		
		SET pi_Out = 1;
	
    # Xu ly buoi sang hang ngay
	ELSEIF(ps_ActionType = 'PRO_AM') THEN
		SET dToDate = CURDATE();
        SET dFromDate = dToDate - INTERVAL 3 DAY;
        SET dLessFromDate = dFromDate - INTERVAL 7 DAY;
        
        SET sql_safe_updates = 0;
        -- Danh dau huy cac cac WO san xuat chua duoc cap nhat
        UPDATE vfa_mtr_map_wos
			SET wo_register_status_id = 0,
                wo_cancel_date = now(),
                wo_cancel_user = 'auto_cancel'
		WHERE wo_prod_date BETWEEN dLessFromDate AND dFromDate
        AND wo_register_status_id = 1;
        
         UPDATE vfa_mtr_map_wos
			SET wo_is_lock = 1,
				wo_update_date = now(),
                wo_update_user = 'auto_lock'
		WHERE wo_prod_date BETWEEN dLessFromDate AND dFromDate
        AND wo_is_lock IS NULL;
        
        SET sql_safe_updates = 1;
        
        CALL usp_auto_vfa_work_plan_get(now(),
										'',
										@pd_work_date,
										@ps_shift_cd,
										@pi_Out,
										@ps_Message);
        
        -- Cap nhap cac WO pending ban gio cuoi ca
        /*UPDATE vfa_mtr_map_wos WOS
			INNER JOIN (SELECT * FROM vfa_work_plan WHERE work_date BETWEEN dFromDate AND dToDate) PL
				ON WOS.wo_prod_date = PL.work_date
				AND WOS.wo_shift_cd = PL.shift_cd
			INNER JOIN (SELECT * FROM vfa_mtr_sum_master 
								 WHERE mtr_mst_work_date BETWEEN dFromDate AND dToDate) MT
				ON WOS.wo_prod_date = MT.mtr_mst_work_date
				AND WOS.wo_shift_cd = MT.mtr_mst_shift_cd
			INNER JOIN (SELECT * FROM list_equipment WHERE is_calculate_qty = 1) EQ
				ON MT.mtr_mst_equip_cd = EQ.equipment_id
			INNER JOIN (SELECT * FROM vfa_mtr_sum_mainmax WHERE mtr_mst_work_date BETWEEN dFromDate AND dToDate)  MMX
				ON MT.mtr_mst_work_date = MMX.mtr_mst_work_date
                AND MT.mtr_mst_work_month = MMX.mtr_mst_work_month
                AND MT.mtr_mst_id = MMX.mtr_mst_id
                
			-- DS cac WO da dong trong ca
            LEFT JOIN (SELECT  wo_prod_date, wo_shift_cd, wo_line_cd, SUM(IFNULL(wo_prod_qty, 0)) AS wo_prod_qty
							FROM vfa_mtr_map_wos 
                            WHERE wo_prod_date BETWEEN dFromDate AND dToDate
                            AND wo_register_status_id = 9
                            GROUP BY wo_prod_date, wo_shift_cd, wo_line_cd) closed_wos
				ON WOS.wo_prod_date = closed_wos.wo_prod_date
                AND WOS.wo_shift_cd = closed_wos.wo_shift_cd
                AND WOS.wo_line_cd = closed_wos.wo_line_cd
                
			SET WOS.wo_end_datetime = PL.to_work_datetime,
				WOS.wo_register_status_id = 9,
                WOS.wo_prod_qty = MMX.mtr_summx_pro_qty - IFNULL(closed_wos.wo_prod_qty, 0),
                WOS.wo_update_date = NOW(),
                WOS.wo_update_user = 'end by system'
                
			WHERE WOS.wo_prod_date BETWEEN dFromDate AND dToDate
				AND WOS.wo_register_status_id = 2
				AND WOS.wo_end_datetime IS NULL
                AND CONCAT(WOS.wo_prod_date, WOS.wo_shift_cd) != CONCAT(@pd_work_date, @ps_shift_cd);*/
			
		-- Them thong tin ngay lam viec
        -- Lay gio chuan lam viec
	
        INSERT INTO vfa_work_plan
			(work_date,
            line_cd,
			shift_cd,
			dept_cd,
            from_work_datetime,
            to_work_datetime,
            before_start_minute,
            after_end_minute,
            is_request_amr,
			create_user)
			SELECT distinct WOS.wo_prod_date, 
						    WOS.wo_line_cd, 
                            WOS.wo_shift_cd, 
                            LINE.department_id, 
                            STR_TO_DATE(CONCAT(WOS.wo_prod_date, ' ', standard_work_from_time1), '%Y-%m-%d %H:%i:%s.%f'),
                            -- STR_TO_DATE(CONCAT( IF(LS.standard_work_to_time2 IS NOT NULL, DATE_ADD(WOS.wo_prod_date, INTERVAL 1 DAY), WOS.wo_prod_date), ' ', IF (LS.standard_work_to_time2 IS NULL, standard_work_to_time1, standard_work_to_time2)), '%Y-%m-%d %H:%i:%s.%f'),
                            STR_TO_DATE(
								CONCAT(
									CASE 
										WHEN LS.standard_work_to_time2 IS NOT NULL THEN DATE_ADD(WOS.wo_prod_date, INTERVAL 1 DAY)
										ELSE WOS.wo_prod_date
									END,
									' ',
									COALESCE(LS.standard_work_to_time2, LS.standard_work_to_time1)
								),
								'%Y-%m-%d %H:%i:%s.%f'),
							LS.before_start_minute,
                            -- Thoi gian ket thuc viec lay du lieu    
							LS.after_end_minute,
                            LINE.is_request_amr,
                            'system'
				FROM vfa_mtr_map_wos WOS
                LEFT JOIN list_line LINE
					ON WOS.wo_line_cd = LINE.line_id
				LEFT JOIN list_shift LS
					ON WOS.wo_shift_cd = LS.shift_id
				LEFT JOIN vfa_work_plan PL2
					ON WOS.wo_prod_date = PL2.work_date
                    AND WOS.wo_line_cd = PL2.line_cd
                    AND WOS.wo_shift_cd = PL2.shift_cd
                WHERE WOS.wo_prod_date >= dToday
                AND PL2.work_date IS NULL
                order by WOS.wo_line_cd, WOS.wo_prod_date;
		
        -- Cap nhat thong tin ca truoc do
		WITH PLAN AS (SELECT * FROM vfa_work_plan WHERE work_date BETWEEN dFromDate AND dToDate),
		 MAT AS (SELECT * FROM vfa_mtr_sum_master WHERE mtr_mst_work_date BETWEEN dFromDate AND dToDate
														AND mtr_mst_work_month BETWEEN MONTH(dFromDate) AND MONTH(dToDate)),
         MT AS (SELECT MAT.*, PLAN.to_work_datetime
						FROM PLAN
							INNER JOIN MAT
								ON PLAN.work_date = MAT.mtr_mst_work_date
									AND MONTH(PLAN.work_date) = MAT.mtr_mst_work_month
									AND PLAN.shift_cd = MAT.mtr_mst_shift_cd
									AND PLAN.line_cd = MAT.mtr_mst_line_cd)
			 UPDATE vfa_mtr_sum_main_equipstatus EQS
				INNER JOIN MT 
					ON EQS.mtr_mst_work_date = MT.mtr_mst_work_date
                    AND EQS.mtr_mst_work_month = MT.mtr_mst_work_month
                    AND EQS.mtr_mst_id = MT.mtr_mst_id
				SET EQS.mtr_sts_end_time = MT.to_work_datetime,
					EQS.mtr_sts_total_in_second = TIMESTAMPDIFF(SECOND, mtr_sts_begin_time, MT.to_work_datetime)
			 WHERE EQS.mtr_mst_work_date BETWEEN dFromDate AND dToDate
             AND EQS.mtr_mst_work_month BETWEEN MONTH(dFromDate) AND MONTH(dToDate)
             AND EQS.mtr_sts_is_wait_update = 1;
             
		# Tinh tong M04, M05 theo thiet bi, ca
        WITH MX AS (SELECT mtr_mst_work_date, mtr_mst_work_month, mtr_mst_id
						FROM vfa_mtr_sum_mainmax 
						WHERE mtr_mst_work_date BETWEEN dLessFromDate AND dToDate
                        AND mtr_mst_work_month BETWEEN MONTH(dLessFromDate) AND MONTH(dToDate)
                        AND (mtr_summx_pro_downtime_M05_sec IS NULL OR mtr_summx_pro_downtime_M05_sec = 0)),
        EQS AS (SELECT MX.mtr_mst_work_date, MX.mtr_mst_work_month, MX.mtr_mst_id, 
						# Loi chi tinh khi tai line khong xay ra bat cu su kien gi
						SUM(IF(S.mtr_sts_equip_status = 2 AND S.mtr_sts_line_event_type_id IS NULL, IFNULL(mtr_sts_total_in_second, 0), 0)) AS downtime_M05, 
                        # Doi hang chi tinh khi tai line co su kien doi hang
                        SUM(IF(S.mtr_sts_equip_status != 1 AND S.mtr_sts_line_event_type_id = 1, IFNULL(mtr_sts_total_in_second, 0), 0)) AS changeover_M04
						FROM vfa_mtr_sum_main_equipstatus S
						INNER JOIN MX
							ON S.mtr_mst_work_date = MX.mtr_mst_work_date
                            AND S.mtr_mst_work_month = MX.mtr_mst_work_month  
                            AND S.mtr_mst_id = MX.mtr_mst_id
						GROUP BY MX.mtr_mst_work_date, MX.mtr_mst_work_month, MX.mtr_mst_id)
		UPDATE vfa_mtr_sum_mainmax UMX
			INNER JOIN EQS
				ON UMX.mtr_mst_work_date = EQS.mtr_mst_work_date
                AND UMX.mtr_mst_work_month = EQS.mtr_mst_work_month
                AND UMX.mtr_mst_id = EQS.mtr_mst_id
			SET UMX.mtr_summx_pro_downtime_M05_sec = EQS.downtime_M05,
				UMX.mtr_summx_pro_changeover_M04_sec = EQS.changeover_M04,
                UMX.mtr_summx_update_m_date = NOW()
			WHERE UMX.mtr_mst_work_date BETWEEN dLessFromDate AND dToDate
			AND UMX.mtr_mst_work_month BETWEEN MONTH(dLessFromDate) AND MONTH(dToDate);
            
		
        -- Len ke hoach sx cho tung WO
        call usp_dj_vfa_mtr_map_wos_up_plan(
					dToday,
					dFromDate + INTERVAL 30 DAY,
				    '',
                    '',
					@pi_Out,
					@ips_Message
				);
			
		SET pi_Out = 1;
	# Xu ly buoi toi hang ngay
    ELSEIF(ps_ActionType = 'PRO_PM') THEN
		SET dToDate = CURDATE();
        
        -- Tao lich lam viec
        /*INSERT INTO vfa_work_plan
			(work_date,
            line_cd,
			shift_cd,
			dept_cd,
            from_work_datetime,
            to_work_datetime,
			create_user)
			SELECT distinct WOS.wo_prod_date, 
						    WOS.wo_line_cd, 
                            WOS.wo_shift_cd, 
                            LINE.department_id, 
                            STR_TO_DATE(CONCAT(WOS.wo_prod_date, ' ', standard_work_from_time1), '%Y-%m-%d %H:%i:%s.%f'),
                            STR_TO_DATE(CONCAT( IF(LS.standard_work_to_time2 IS NOT NULL, DATE_ADD(WOS.wo_prod_date, INTERVAL 1 DAY), WOS.wo_prod_date), ' ', IF (LS.standard_work_to_time2 IS NULL, standard_work_to_time1, standard_work_to_time2)), '%Y-%m-%d %H:%i:%s.%f'),
                            'system'
				FROM vfa_mtr_map_wos WOS
                LEFT JOIN list_line LINE
					ON WOS.wo_line_cd = LINE.line_id
				LEFT JOIN list_shift LS
					ON WOS.wo_shift_cd = LS.shift_id
				LEFT JOIN vfa_work_plan PL2
					ON WOS.wo_prod_date = PL2.work_date
                    AND WOS.wo_line_cd = PL2.line_cd
                    AND WOS.wo_shift_cd = PL2.shift_cd
                WHERE WOS.wo_prod_date >= dToday
                AND PL2.work_date IS NULL;*/
    
		# Du lieu don dep theo cac ngay trong tuan
		/*IF(iDayOfWeek = 1) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p2;
			ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p2;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p2;
		ELSEIF(iDayOfWeek = 2) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p3;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p3;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p3;
		ELSEIF(iDayOfWeek = 3) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p4;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p4;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p4;
        ELSEIF(iDayOfWeek = 4) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p5;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p5;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p5;
		ELSEIF(iDayOfWeek = 5) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p6;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p6;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p6;
		ELSEIF(iDayOfWeek = 6) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p7;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p7;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p7;
		ELSEIF(iDayOfWeek = 7) THEN
			ALTER TABLE vfa_mtr_dataconnection TRUNCATE PARTITION p1;
            ALTER TABLE vfa_mtr_dataerror TRUNCATE PARTITION p1;
            ALTER TABLE vfa_mtr_datamain TRUNCATE PARTITION p1;
        END IF;*/
        
        # Du lieu don dep theo cac thang trong nam
        # Du lieu don dep theo cac thang trong nam
        IF(iDayOfMonth = 1) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p2;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p2;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p2;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p2;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p2;
        ELSEIF(iDayOfMonth = 2) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p3;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p3;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p3;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p3;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p3;
        ELSEIF(iDayOfMonth = 3) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p4;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p4;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p4;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p4;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p4;
        ELSEIF(iDayOfMonth = 4) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p5;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p5;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p5;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p5;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p5;
        ELSEIF(iDayOfMonth = 5) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p6;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p6;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p6;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p6;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p6;
        ELSEIF(iDayOfMonth = 6) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p7;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p7;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p7;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p7;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p7;
        ELSEIF(iDayOfMonth = 7) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p8;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p8;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p8;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p8;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p8;
        ELSEIF(iDayOfMonth = 8) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p9;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p9;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p9;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p9;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p9;
        ELSEIF(iDayOfMonth = 9) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p10;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p10;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p10;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p10;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p10;
        ELSEIF(iDayOfMonth = 10) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p11;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p11;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p11;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p11;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p11;
        ELSEIF(iDayOfMonth = 11) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p12;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p12;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p12;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p12;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p12;
        ELSEIF(iDayOfMonth = 12) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p13;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p13;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p13;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p13;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p13;
		ELSEIF(iDayOfMonth = 13) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p14;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p14;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p14;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p14;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p14;
		ELSEIF(iDayOfMonth = 14) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p15;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p15;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p15;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p15;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p15;
		ELSEIF(iDayOfMonth = 15) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p16;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p16;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p16;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p16;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p16;
		ELSEIF(iDayOfMonth = 16) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p17;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p17;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p17;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p17;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p17;
		ELSEIF(iDayOfMonth = 17) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p18;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p18;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p18;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p18;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p18;
		ELSEIF(iDayOfMonth = 18) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p19;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p19;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p19;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p19;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p19;
		ELSEIF(iDayOfMonth = 19) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p20;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p20;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p20;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p20;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p20;
		ELSEIF(iDayOfMonth = 20) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p21;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p21;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p21;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p21;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p21;
		ELSEIF(iDayOfMonth = 21) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p22;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p22;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p22;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p22;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p22;
		ELSEIF(iDayOfMonth = 22) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p23;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p23;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p23;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p23;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p23;
		ELSEIF(iDayOfMonth = 23) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p24;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p24;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p24;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p24;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p24;
		ELSEIF(iDayOfMonth = 24) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p25;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p25;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p25;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p25;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p25;
		ELSEIF(iDayOfMonth = 25) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p26;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p26;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p26;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p26;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p26;
		ELSEIF(iDayOfMonth = 26) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p27;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p27;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p27;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p27;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p27;
		ELSEIF(iDayOfMonth = 27) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p28;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p28;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p28;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p28;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p28;
		ELSEIF(iDayOfMonth = 28) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p29;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p29;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p29;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p29;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p29;
		ELSEIF(iDayOfMonth = 29) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p30;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p30;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p30;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p30;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p30;
		ELSEIF(iDayOfMonth = 30) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p31;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p31;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p31;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p31;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p31;
            
            ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p1;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p1;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p1;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p1;
            ALTER TABLE mfadb_data.vfa_mtr_datameasure TRUNCATE PARTITION p1;
		/*ELSEIF(iDayOfMonth = 31) THEN
			ALTER TABLE mfadb_data.vfa_mtr_dataamr TRUNCATE PARTITION p1;
			ALTER TABLE mfadb_data.vfa_mtr_dataconnection TRUNCATE PARTITION p1;
			ALTER TABLE mfadb_data.vfa_mtr_dataerror TRUNCATE PARTITION p1;
            ALTER TABLE mfadb_data.vfa_mtr_datamain TRUNCATE PARTITION p1;
            ALTER TABLE vfa_mtr_datameasure TRUNCATE PARTITION p1;*/
        END IF;
        
		SET pi_Out = 1;
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_datameasure_chksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_datameasure_chksum`(
	pd_mtr_measure_work_date DATE,
	ps_mtr_measure_shift_cd VARCHAR(10),
    pd_mtr_measure_trans_date timestamp(6),
	ps_mtr_measure_line_cd varchar(30),
	ps_mtr_measure_dept_cd varchar(30),
	ps_mtr_measure_equip_cd varchar(30),
	ps_mtr_measure_final_part_cd varchar(30),
	ps_mtr_measure_part_cd varchar(30),
	pi_mtr_measure_type_id int unsigned,
	pi_mtr_measure_prod_qty int unsigned,
	pf_mtr_measure_real_val float,
	pf_mtr_measure_min_val float,
	pf_mtr_measure_max_val float,
	pd_mtr_measure_create_date timestamp(6),
    ps_mtr_measure_serial_no varchar(30),
    
   OUT pi_Out int,
   OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	
	/*
		Developer: Tuyen 44058
        Create Date: 2024/12/05
        Description: tinh runtime tri so do
        Change logs:
    */
	
    DECLARE pi_work_month int unsigned;
    DECLARE pi_source_data_type varchar(5);
    DECLARE pi_def_min_val float;
    DECLARE pi_def_max_val float;
    DECLARE ps_mtr_cd varchar(30);
    DECLARE ps_rtr_cd varchar(30);
    DECLARE pi_avg_val float;
    DECLARE pi_str_qty int;
    DECLARE pi_real_min_val float;
    DECLARE pi_real_max_val float; 
    DECLARE ps_is_change_part_cd float;
    DECLARE rtr_wo_line_cd VARCHAR(30);
    
    -- DECLARE pi_mtr_measure_prod_qty_cur INT;
    
    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
    /*CALL usp_auto_vfa_work_datatime_check(pd_mtr_measure_trans_date,
									ps_mtr_measure_line_cd,
									@pi_Out,
									@ps_Message);*/
                                    
	CALL usp_auto_vfa_work_datatime_checknew(pd_mtr_measure_trans_date,
											ps_mtr_measure_line_cd,
											pd_mtr_measure_work_date,
											ps_mtr_measure_shift_cd,
                                            0,
											@pi_Out,
											@ps_Message);
	
    # Truong hop khong nam trong khung gio cho phep nhan du lieu thi thoat thu tuc
	IF @pi_Out IS NULL THEN
		LEAVE lblSP;
    END IF;
    
    CALL usp_auto_vfa_work_key_get(pd_mtr_measure_trans_date,
								  pd_mtr_measure_work_date,
								  ps_mtr_measure_shift_cd,
								  ps_mtr_measure_line_cd,
								  ps_mtr_measure_equip_cd,
								  ps_mtr_measure_final_part_cd,
								  ps_mtr_measure_part_cd,
								  ps_mtr_measure_dept_cd,
                                  
								  @pi_mst_id,
								  @pi_Out,
								  @ps_Message);
                                  
	SET pi_work_month = MONTH(pd_mtr_measure_work_date);
    
    
    -- Lay thong tin cach lay Min/Max
	SELECT source_data_type, meansure_warning_limit, meansure_overhead_limit
					INTO pi_source_data_type, pi_def_min_val, pi_def_max_val
		FROM list_meansuretype
		WHERE meansure_id = pi_mtr_measure_type_id;
        
	SELECT wo_part_cd into ps_mtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_measure_work_date
				AND wo_shift_cd = ps_mtr_measure_shift_cd
				AND  wo_line_cd = ps_mtr_measure_line_cd
				AND wo_register_status_id = 2
				LIMIT 1;
                
	SET rtr_wo_line_cd = CONCAT('R', SUBSTRING(ps_mtr_measure_line_cd, 2));
	SELECT wo_part_cd into ps_rtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_measure_work_date
				AND wo_shift_cd = ps_mtr_measure_shift_cd
				AND  wo_line_cd = rtr_wo_line_cd
				AND wo_register_status_id = 2
                ORDER BY wo_start_datetime DESC
				LIMIT 1;

    -- Neu la default tu bang master
	IF pi_source_data_type = 'D' THEN
		SET pf_mtr_measure_min_val = pi_def_min_val;
        SET pf_mtr_measure_max_val = pi_def_max_val;
	-- Lay tu quy cach motor
	ELSEIF pi_source_data_type = 'SM' THEN
		/*SELECT wo_part_cd into ps_mtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_measure_work_date
				AND wo_shift_cd = ps_mtr_measure_shift_cd
				AND  wo_line_cd = ps_mtr_measure_line_cd
				AND wo_register_status_id = 2
				LIMIT 1;*/
            
		SELECT limit_min, limit_max INTO pf_mtr_measure_min_val, pf_mtr_measure_max_val
			FROM list_meansurespecification
            WHERE meansuretypes_id = pi_mtr_measure_type_id
            AND part_cd = ps_mtr_cd;
		
        -- Neu la toc do va quy cach max >= 10,000 thi thuc do * 10
		IF pi_mtr_measure_type_id = 8 AND pf_mtr_measure_max_val >= 10000 THEN
			SET pf_mtr_measure_real_val = pf_mtr_measure_real_val * 10;
        END IF;
	-- Lay tu quy cach rotor
	ELSEIF pi_source_data_type = 'SR' THEN
		/*SELECT wo_rtr_part_cd into ps_rtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_measure_work_date
				AND wo_shift_cd = ps_mtr_measure_shift_cd
				AND  wo_line_cd = ps_mtr_measure_line_cd
				AND wo_register_status_id = 2
                ORDER BY wo_start_datetime DESC
				LIMIT 1;*/
            
		SELECT limit_min, limit_max INTO pf_mtr_measure_min_val, pf_mtr_measure_max_val
			FROM list_meansurespecification
            WHERE meansuretypes_id = pi_mtr_measure_type_id
            AND part_cd = ps_rtr_cd;
	END IF;
	
	# Neu du lieu do kem may tren line thi luu vao bang 1
    IF EXISTS(SELECT 1 FROM list_equipment WHERE equipment_id = ps_mtr_measure_equip_cd AND is_active = 1) THEN
			INSERT IGNORE INTO vfa_mtr_sum_measure
						(
						mtr_mst_work_date,
						mtr_mst_id,
						mtr_msdt_trans_date,
						mtr_msdt_type_id,
						mtr_msdt_prod_qty,
						mtr_msdt_real_val,
						mtr_msdt_min_val,
						mtr_msdt_max_val,
						mtr_msdt_create_date,
                        mtr_msdt_part_cd,
                        mtr_msdt_rtr_cd)
						VALUES
						(pd_mtr_measure_work_date,
						 @pi_mst_id,
						pd_mtr_measure_trans_date,
						pi_mtr_measure_type_id,
						pi_mtr_measure_prod_qty,
						pf_mtr_measure_real_val,
						pf_mtr_measure_min_val,
						pf_mtr_measure_max_val,
						pd_mtr_measure_create_date,
                        ps_mtr_cd,
                        ps_rtr_cd);
	# Neu du lieu do khong co thiet bi thi luu vao bang 2
	ELSE 
			-- Lay so luong san xuat moi nhat
            /*WITH MS as (SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = pd_mtr_measure_work_date
						AND mtr_mst_work_month = pi_work_month
                        AND mtr_mst_shift_cd = ps_mtr_measure_shift_cd
                        AND mtr_mst_line_cd = ps_mtr_measure_line_cd)
            SELECT MX.mtr_summx_pro_qty INTO pi_mtr_measure_prod_qty_cur
				FROM MS 
				inner join (SELECT * FROM list_equipment WHERE is_calculate_qty = 1) EQM
					ON MS.mtr_mst_equip_cd = EQM.equipment_id
                inner join vfa_mtr_sum_mainmax mx
					on MS.mtr_mst_work_date = mx.mtr_mst_work_date
                    and MS.mtr_mst_work_month = mx.mtr_mst_work_month
                    and MS.mtr_mst_id = mx.mtr_mst_id;*/
               
			INSERT IGNORE INTO vfa_mtr_sum_measure2
						(mtr_mst_work_date,
						mtr_mst_id,
						mtr_msdt_trans_date,
						mtr_msdt_type_id,
						mtr_msdt_real_val,
						mtr_msdt_min_val,
						mtr_msdt_max_val,
						mtr_msdt_create_date,
                        mtr_msdt_prod_qty)
						VALUES
							(pd_mtr_measure_work_date,
							 @pi_mst_id,
							pd_mtr_measure_trans_date,
							pi_mtr_measure_type_id,
							pf_mtr_measure_real_val,
							pf_mtr_measure_min_val,
							pf_mtr_measure_max_val,
							pd_mtr_measure_create_date,
                            pi_mtr_measure_prod_qty);
	END IF;
    
    -- Co ma hang moi quan ly thong tin tri trung binh
    IF ps_mtr_cd IS NOT NULL OR ps_rtr_cd IS NOT NULL THEN
		IF NOT EXISTS(SELECT 1 FROM vfa_mtr_sum_measure_spec_log 
										WHERE mtr_mst_work_date = pd_mtr_measure_work_date
                                        AND mtr_mst_work_month = pi_work_month
                                        AND mtr_mst_id = @pi_mst_id
                                        AND mtr_msdt_type_id = pi_mtr_measure_type_id) THEN
			INSERT ignore INTO vfa_mtr_sum_measure_spec_log
						(mtr_mst_work_date,
						mtr_mst_id,
						mtr_msdt_type_id,
						mtr_msdt_part_cd,
                        mtr_msdt_rtr_cd,
						mtr_msdt_prod_qty,
                        mtr_msdt_srt_prod_qty,
						mtr_msdt_min_val,
						mtr_msdt_max_val,
						mtr_msdt_trans_date,
						mtr_msdt_latest_val,
						mtr_msdt_avg_val,
                        mtr_msdt_r_min_val,
                        mtr_msdt_r_max_val)
						VALUES
							(pd_mtr_measure_work_date, 
								@pi_mst_id, 
								pi_mtr_measure_type_id, 
								ps_mtr_cd, 
                                ps_rtr_cd,
								pi_mtr_measure_prod_qty, 
                                pi_mtr_measure_prod_qty,
								pf_mtr_measure_min_val, 
								pf_mtr_measure_max_val, 
								pd_mtr_measure_trans_date,
								pf_mtr_measure_real_val,
								pf_mtr_measure_real_val,
                                pf_mtr_measure_real_val,
                                pf_mtr_measure_real_val);
		ELSE
			IF EXISTS(SELECT 1 FROM vfa_mtr_sum_measure_spec_log 
										WHERE mtr_mst_work_date = pd_mtr_measure_work_date
                                        AND mtr_mst_work_month = pi_work_month
                                        AND mtr_mst_id = @pi_mst_id
                                        AND mtr_msdt_type_id = pi_mtr_measure_type_id
                                        AND (mtr_msdt_part_cd = ps_mtr_cd OR (ps_mtr_cd IS NULL AND mtr_msdt_part_cd IS NULL))
                                        AND (mtr_msdt_rtr_cd = ps_rtr_cd OR (ps_rtr_cd IS NULL AND mtr_msdt_rtr_cd IS NULL))) THEN
				SET ps_is_change_part_cd = 0;
			ELSE 
				SET ps_is_change_part_cd = 1;
			END IF;
            
            IF ps_is_change_part_cd = 0 THEN
				-- Lay ra so luong dau tien duoc khai bao ma hang
				SELECT mtr_msdt_srt_prod_qty INTO pi_str_qty
					FROM vfa_mtr_sum_measure_spec_log
					WHERE mtr_mst_work_date = pd_mtr_measure_work_date
					AND mtr_mst_work_month = pi_work_month
					AND mtr_mst_id = @pi_mst_id
					AND mtr_msdt_type_id = pi_mtr_measure_type_id;
			ELSE 
				-- Co thay doi ma hang thi lay so luong dau tien cua con hang do duoc
				SET pi_str_qty = pi_mtr_measure_prod_qty;
            END IF;
			
			IF EXISTS(SELECT 1 FROM list_meansuretype 
									WHERE meansure_id = pi_mtr_measure_type_id 
									AND  is_need_cal_avg = 1) THEN
				-- Lay ra gia tri trung binh tinh tu con hang khai bao ma hang dau tien
				SELECT AVG(mtr_msdt_real_val), MIN(mtr_msdt_real_val), MAX(mtr_msdt_real_val) 
							INTO pi_avg_val, pi_real_min_val, pi_real_max_val
					FROM vfa_mtr_sum_measure 
						WHERE mtr_mst_work_date = pd_mtr_measure_work_date
						AND mtr_mst_work_month = pi_work_month
						AND mtr_mst_id = @pi_mst_id
                        AND mtr_msdt_type_id = pi_mtr_measure_type_id
						AND mtr_msdt_prod_qty >= pi_str_qty;
			ELSEIF pi_mtr_measure_prod_qty > 0 AND EXISTS(SELECT 1 FROM list_meansuretype 
															WHERE meansure_id = pi_mtr_measure_type_id 
															AND is_need_cal_per_prod_qty = 1) THEN
				SET pi_avg_val = pf_mtr_measure_real_val/pi_mtr_measure_prod_qty;
			END IF;
            
			-- TH khong thay doi ma hang
            IF ps_is_change_part_cd = 0 THEN
                                        
				 UPDATE vfa_mtr_sum_measure_spec_log
					SET mtr_msdt_trans_date = pd_mtr_measure_trans_date,
						mtr_msdt_min_val = pf_mtr_measure_min_val,
						mtr_msdt_max_val = pf_mtr_measure_max_val,
						mtr_msdt_r_min_val = pi_real_min_val,
						mtr_msdt_r_max_val = pi_real_max_val,
						mtr_msdt_avg_val = pi_avg_val,
                        mtr_msdt_prod_qty = pi_mtr_measure_prod_qty
				WHERE mtr_mst_work_date = pd_mtr_measure_work_date
					AND mtr_mst_work_month = pi_work_month
					AND mtr_mst_id = @pi_mst_id
					AND mtr_msdt_type_id = pi_mtr_measure_type_id; 
			-- TH thay doi ma hang thi tinh lai tu dau
			ELSE
				UPDATE vfa_mtr_sum_measure_spec_log
					SET mtr_msdt_trans_date = pd_mtr_measure_trans_date,
						mtr_msdt_min_val = pf_mtr_measure_min_val,
						mtr_msdt_max_val = pf_mtr_measure_max_val,
						mtr_msdt_r_min_val = pi_real_min_val,
						mtr_msdt_r_max_val = pi_real_max_val,
						mtr_msdt_avg_val = pi_avg_val,
                        mtr_msdt_part_cd = ps_mtr_cd,
                        mtr_msdt_rtr_cd = ps_rtr_cd,
						mtr_msdt_prod_qty = pi_mtr_measure_prod_qty,
                        mtr_msdt_srt_prod_qty = pi_mtr_measure_prod_qty
				WHERE mtr_mst_work_date = pd_mtr_measure_work_date
					AND mtr_mst_work_month = pi_work_month
					AND mtr_mst_id = @pi_mst_id
					AND mtr_msdt_type_id = pi_mtr_measure_type_id; 
			END IF;
		END IF;
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_mtr_dataparameter_chksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_mtr_dataparameter_chksum`(
	pd_mtr_parameter_work_date DATE,
	ps_mtr_parameter_shift_cd VARCHAR(10),
    pd_mtr_parameter_trans_date timestamp(6),
	ps_mtr_parameter_line_cd varchar(30),
	ps_mtr_parameter_dept_cd varchar(30),
	ps_mtr_parameter_equip_cd varchar(30),
	ps_mtr_parameter_final_part_cd varchar(30),
	ps_mtr_parameter_part_cd varchar(30),
	pi_mtr_parameter_type_id int unsigned,
	pf_mtr_parameter_value varchar(10),
	pd_mtr_parameter_create_date timestamp(6),
    ps_mtr_parameter_serial_no varchar(30),
    
   OUT pi_Out int,
   OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	
	/*
		Developer: Nhat 12252
        Create Date: 2026/01/21
        Description: tinh runtim thong so 
        Change logs:
    */
	
    DECLARE pi_work_month int unsigned;
    DECLARE pi_data_type varchar(5);
    DECLARE ps_mtr_cd varchar(30);
    DECLARE ps_rtr_cd varchar(30);
    DECLARE rtr_wo_line_cd VARCHAR(30);
	
    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
	CALL usp_auto_vfa_work_datatime_checknew(pd_mtr_parameter_trans_date,
											ps_mtr_parameter_line_cd,
											pd_mtr_parameter_work_date,
											ps_mtr_parameter_shift_cd,
                                            0,
											@pi_Out,
											@ps_Message);
	
    # Truong hop khong nam trong khung gio cho phep nhan du lieu thi thoat thu tuc
	IF @pi_Out IS NULL THEN
		LEAVE lblSP;
    END IF;
    
    CALL usp_auto_vfa_work_key_get(pd_mtr_parameter_trans_date,
								  pd_mtr_parameter_work_date,
								  ps_mtr_parameter_shift_cd,
								  ps_mtr_parameter_line_cd,
								  ps_mtr_parameter_equip_cd,
								  ps_mtr_parameter_final_part_cd,
								  ps_mtr_parameter_part_cd,
								  ps_mtr_parameter_dept_cd,
                                  
								  @pi_mst_id,
								  @pi_Out,
								  @ps_Message);
                                  
	SET pi_work_month = MONTH(pd_mtr_parameter_work_date);
        
	SELECT wo_part_cd into ps_mtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_parameter_work_date
				AND wo_shift_cd = ps_mtr_parameter_shift_cd
				AND  wo_line_cd = ps_mtr_parameter_line_cd
				AND wo_register_status_id = 2
				LIMIT 1;
                
	SET rtr_wo_line_cd = CONCAT('R', SUBSTRING(ps_mtr_parameter_line_cd, 2));
	SELECT wo_part_cd into ps_rtr_cd
			FROM vfa_mtr_map_wos
				WHERE wo_prod_date = pd_mtr_parameter_work_date
				AND wo_shift_cd = ps_mtr_parameter_shift_cd
				AND  wo_line_cd = rtr_wo_line_cd
				AND wo_register_status_id = 2
                ORDER BY wo_start_datetime DESC
				LIMIT 1;

    -- Lay thong tin kieu du lieu cua parameter
	SELECT data_type INTO pi_data_type
		FROM list_parametertype
		WHERE parameter_id = pi_mtr_parameter_type_id;
	
    /*-- Neu data_type la boolean
	IF pi_data_type = 'B' THEN

	-- Neu data_type la character
	ELSEIF pi_data_type = 'C' THEN
    
	-- Neu data_type la number
	ELSEIF pi_data_type = 'N' THEN            

	END IF;*/
	
	# Neu du lieu parameter kem may tren line thi luu vao bang
    IF EXISTS(SELECT 1 FROM list_equipment WHERE equipment_id = ps_mtr_parameter_equip_cd AND is_active = 1) THEN
			INSERT IGNORE INTO vfa_mtr_sum_parameter
						(mtr_mst_work_date,
						mtr_mst_id,
						mtr_msdt_type_id,
                        mtr_msdt_trans_date,
                        mtr_msdt_program_code,
						mtr_msdt_param_value,
                        mtr_msdt_part_cd,
                        mtr_msdt_rtr_cd,
                        mtr_msdt_create_date)
						VALUES
						(pd_mtr_parameter_work_date,
						@pi_mst_id,
						pi_mtr_parameter_type_id,
                        pd_mtr_parameter_trans_date,
                        ps_mtr_parameter_part_cd,
						pf_mtr_parameter_value,
                        ps_mtr_cd,
                        ps_rtr_cd,
                        pd_mtr_parameter_create_date);
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_datatime_check` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_datatime_check`(
	IN pd_mtr_main_trans_date TIMESTAMP(6),
	IN ps_mtr_main_line_cd varchar(30),
	IN pd_mtr_main_work_date date,
	IN ps_mtr_main_shift_cd varchar(20),
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/11/22
        Description: kiem tra gio lay du lieu co nam trong khung gio cho phep hay khong
        Change logs:
    */
    
	SELECT 1 INTO pi_Out
			FROM  vfa_work_plan
			WHERE work_date = pd_mtr_main_work_date
			AND shift_cd = ps_mtr_main_shift_cd
			AND line_cd = ps_mtr_main_line_cd
            AND is_active = 1
			AND pd_mtr_main_trans_date BETWEEN from_work_datetime AND to_work_datetime;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_datatime_checknew` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_datatime_checknew`(
	IN pd_mtr_main_trans_date TIMESTAMP(6),
	IN ps_mtr_main_line_cd varchar(30),
    IN pd_mtr_main_work_date date,
	IN ps_mtr_main_shift_cd varchar(20),
    IN ps_mtr_main_prod_qty int unsigned,
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/11/22
        Description: kiem tra gio lay du lieu co nam trong khung gio cho phep hay khong
        Change logs:
    */
    
    DECLARE pt_mtr_main_trans_time TIME(6);
    
	# Lay thong tin ca & ngay lam viec
	SET pt_mtr_main_trans_time = CAST(pd_mtr_main_trans_date AS TIME(6));
	
    -- Khung gio san xuat
    IF EXISTS(SELECT 1
				FROM  vfa_work_plan
				WHERE work_date = pd_mtr_main_work_date
				AND shift_cd = ps_mtr_main_shift_cd
				AND line_cd = ps_mtr_main_line_cd
                AND is_active = 1
				AND pd_mtr_main_trans_date BETWEEN from_work_datetime AND to_work_datetime) THEN
		SET pi_Out = 2;
	ELSEIF EXISTS(SELECT 1
				FROM  vfa_work_plan
				WHERE work_date = pd_mtr_main_work_date
				AND shift_cd = ps_mtr_main_shift_cd
				AND line_cd = ps_mtr_main_line_cd
                AND is_active = 1
				AND pd_mtr_main_trans_date BETWEEN from_work_datetime AND DATE_ADD(to_work_datetime, INTERVAL after_end_minute MINUTE)) THEN
		SET pi_Out = 3;
	ELSEIF EXISTS(SELECT 1
				FROM  vfa_work_plan
				WHERE work_date = pd_mtr_main_work_date
				AND shift_cd = ps_mtr_main_shift_cd
				AND line_cd = ps_mtr_main_line_cd
                AND is_active = 1
				AND pd_mtr_main_trans_date BETWEEN DATE_SUB(from_work_datetime, INTERVAL before_start_minute MINUTE) AND DATE_ADD(to_work_datetime, INTERVAL after_end_minute MINUTE)) THEN
		SET pi_Out = 1;
	/*ELSEIF 
		-- Khung gio lay du lieu
		(WITH PLAN AS (SELECT * FROM  vfa_work_plan P
								WHERE work_date = pd_mtr_main_work_date
								AND shift_cd = ps_mtr_main_shift_cd
								AND line_cd = ps_mtr_main_line_cd
                                AND is_active = 1)
                    SELECT 1 
						FROM  PLAN P
                        INNER JOIN list_shift S 
							ON P.shift_cd = S.shift_id
						AND pd_mtr_main_trans_date BETWEEN DATE_SUB(from_work_datetime, INTERVAL S.before_start_minute MINUTE) AND DATE_ADD(to_work_datetime, INTERVAL S.after_end_minute MINUTE)) THEN
		SET pi_Out = 1;*/
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_key_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_key_get`(
	IN pd_strans_date TIMESTAMP(6),
    IN pd_work_date date,
	IN ps_shift_cd varchar(10),
    IN ps_line_cd varchar(30),
    IN ps_equip_cd varchar(30),
    IN ps_final_part_cd varchar(30),
    IN ps_part_cd varchar(30),
    IN ps_dept_cd varchar(30),
    
    OUT pi_mst_id bigint unsigned,
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/12/24
        Description: lay key theo ngay, line, ca, may san xuat
        Change logs:
    */
    
    DECLARE pi_standard_qty int unsigned;
	DECLARE pi_design_qty int unsigned;
    DECLARE pi_work_time int unsigned;
    DECLARE pi_last_mst_id bigint unsigned;
    DECLARE pi_last_workd_date bigint unsigned;
    DECLARE pd_standard_start_time datetime;
    -- DECLARE pd_now datetime;
    
    DECLARE CONTINUE HANDLER FOR 1062
    BEGIN
        -- Handle the unique constraint violation
        # SET @error_message = 'Unique constraint violation, continuing execution.';
    END;
    
    -- SET pd_now = now();
    
    -- Lay key moi nhat cua ngay sx, ca, line, thiet bi
    /*SELECT mtr_mst_id, mtr_mst_work_date
		into pi_last_mst_id, pi_last_workd_date
		FROM vfa_mtr_sum_master
        WHERE mtr_mst_work_date BETWEEN DATE_SUB(cast(pd_strans_date as date), INTERVAL 1 DAY) AND pd_now
                        AND mtr_mst_line_cd = ps_line_cd
                        AND mtr_mst_equip_cd = ps_equip_cd
					ORDER BY mtr_mst_work_date DESC, mtr_mst_shift_cd desc, mtr_mst_create_date DESC
					LIMIT 1;*/
    
    -- Neu key nay khong co cung ngay sx, ca, line, ma hang thi phat sinh key moi
    IF NOT EXISTS(SELECT * FROM vfa_mtr_sum_master 
								WHERE mtr_mst_work_date = pd_work_date
                                AND mtr_mst_work_month = MONTH(pd_work_date)
								AND mtr_mst_shift_cd = ps_shift_cd
								AND mtr_mst_line_cd = ps_line_cd
								AND mtr_mst_equip_cd = ps_equip_cd) THEN
		-- Lay so luong tieu chuan, so luong thiet ke
        SELECT design_cap_qty, prod_target_qty INTO pi_design_qty, pi_standard_qty
			FROM list_line
			WHERE line_id = ps_line_cd;
      
        -- Lay thoi gian bat dau chuan cua ca
        SELECT standard_work_from_time1 into pd_standard_start_time
			FROM list_shift
            WHERE shift_id = ps_shift_cd;
        
		INSERT IGNORE INTO vfa_mtr_sum_master
				(mtr_mst_work_date,
				mtr_mst_shift_cd,
				mtr_mst_line_cd,
                mtr_mst_equip_cd,
				mtr_mst_dept_cd,
                mtr_mst_standard_qty,
                mtr_mst_design_qty)
			VALUES
				(pd_work_date,
				 ps_shift_cd,
				 ps_line_cd,
                 ps_equip_cd,
				 ps_dept_cd,
                 pi_standard_qty,
                 pi_design_qty); -- Gio bat dau lay du lieu cua key hien tai
                 
		 SELECT LAST_INSERT_ID() INTO pi_mst_id;
         
		-- Tao thong tin ma linh kien cap lieu tu dong
        /*CALL usp_dj_vfa_mtr_map_wos_assembly_gen01(pd_work_date,
											ps_shift_cd,
											ps_line_cd,
											@pi_Out1,
											@ps_Message1);
                                            
		CALL usp_dj_vfa_mtr_map_wos_assembly_gen02(pd_work_date,
													ps_shift_cd,
													ps_line_cd,
													@pi_Out2,
													@ps_Message2);*/
    ELSE
		SELECT max(mtr_mst_id)
			into pi_mst_id
		FROM vfa_mtr_sum_master
        WHERE mtr_mst_work_date = pd_work_date
        AND mtr_mst_work_month = MONTH(pd_work_date)
                        AND mtr_mst_shift_cd = ps_shift_cd
                        AND mtr_mst_line_cd = ps_line_cd
                        AND mtr_mst_equip_cd = ps_equip_cd;
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_planex_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_planex_get`(
    IN pd_checkdatetime datetime,
    IN ps_line_cd varchar(30),
    
	OUT pd_work_date date,
    OUT ps_shift_cd varchar(10), 
	OUT pd_start_shift_time datetime,
    OUT pd_end_shift_time datetime,
   
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/11/22
        Description: lay ngay san xuat & ca, uu tien lay ke hoach doi truong lap, neu khong thi lay gio config he thong
        Change logs:
    */
    
    -- Lay ngay hien tai
   DECLARE pt_standard_work_from_time time;
   DECLARE pt_standard_work_to_time time;
   DECLARE ps_checkdate varchar(20);
   DECLARE ps_endcheckdate varchar(20);
   DECLARE ps_standard_work_from_time varchar(20);
   DECLARE ps_standard_work_to_time varchar(20);
   DECLARE ps_start_shift_time varchar(50);
   DECLARE ps_end_shift_time varchar(50);
    
    -- Lay ngay ca san xuat theo he thong
	CALL usp_auto_vfa_work_plan_get(pd_checkdatetime,
								   '',
								   @pd_work_date,
								   @ps_shift_cd,
								   @pi_Out,
								  @ps_Message);
	 
     SET pd_work_date = @pd_work_date;
     SET ps_shift_cd = @ps_shift_cd;
     
     -- Lay gio bat dau va ket thu ca
     SELECT from_work_datetime, to_work_datetime into pd_start_shift_time, pd_end_shift_time
		FROM vfa_work_plan
		WHERE line_cd = ps_line_cd
		AND pd_checkdatetime BETWEEN from_work_datetime AND to_work_datetime;
     
     IF pd_start_shift_time IS NULL THEN
		 -- Lay thoi gian bat dau ca
		 SELECT standard_work_from_time1,
			    IF(standard_work_to_time2 IS NULL, standard_work_to_time1, standard_work_to_time2)
				INTO pt_standard_work_from_time, pt_standard_work_to_time
			FROM list_shift
			WHERE shift_id = @ps_shift_cd;
	
		 -- Lay ngay gio bat dau ca
		 SET ps_checkdate = cast(cast(pd_checkdatetime as date) as char);
         
		 SET ps_standard_work_from_time = cast(pt_standard_work_from_time as char);
		 SET ps_start_shift_time = CONCAT(ps_checkdate , ' ' , ps_standard_work_from_time); 
		 SET pd_start_shift_time = STR_TO_DATE(ps_start_shift_time, '%Y-%m-%d %H:%i:%s');
         
		 IF @ps_shift_cd = 'N' THEN
			SET ps_endcheckdate = cast(cast(DATE_ADD(pd_checkdatetime, INTERVAL 1 DAY) as date) as char);
		 ELSE
			SET ps_endcheckdate = ps_checkdate;
         END IF;
         
         SET ps_standard_work_to_time = cast(pt_standard_work_to_time as char);
         SET ps_end_shift_time = CONCAT(ps_endcheckdate , ' ' , ps_standard_work_to_time); 
		 SET pd_end_shift_time = STR_TO_DATE(ps_end_shift_time, '%Y-%m-%d %H:%i:%s');
		
	 END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_plan_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_plan_get`(
	IN pd_mtr_main_trans_date TIMESTAMP(6),
	IN ps_mtr_main_line_cd varchar(30),
    OUT pd_work_date date,
    OUT ps_shift_cd varchar(10),
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/11/22
        Description: lay ngay san xuat & ca
        Change logs:
    */
    
    DECLARE pt_mtr_main_trans_time TIME(6);
    
    #SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
    
     # Lay thong tin ca & ngay lam viec theo ke hoach dang ky: danh gia khong phu hop de lay du lieu realtime nen khong su dung
	/*SELECT work_date, shift_id INTO pd_work_date, ps_shift_cd
		FROM vfa_work_plan
		WHERE line_cd = ps_mtr_main_line_cd
		AND pd_checkdatetime BETWEEN from_work_datetime AND to_work_datetime;*/
    
	# Lay thong tin ca & ngay lam viec
	SET pt_mtr_main_trans_time = CAST(pd_mtr_main_trans_date AS TIME(6));
	
	SELECT CASE WHEN shift_id = 'D' THEN CAST(pd_mtr_main_trans_date AS DATE)
				WHEN pt_mtr_main_trans_time BETWEEN default_from_time1 AND default_to_time1 THEN CAST(pd_mtr_main_trans_date AS DATE) 
				WHEN pt_mtr_main_trans_time BETWEEN default_from_time2 AND default_to_time2 THEN DATE_SUB(CAST(pd_mtr_main_trans_date AS DATE), INTERVAL 1 DAY)
			END,
			shift_id/*,
            CASE WHEN pt_mtr_main_trans_time BETWEEN receive_data_from_time1 AND receive_data_to_time1 THEN 1
				 WHEN pt_mtr_main_trans_time BETWEEN receive_data_from_time2 AND receive_data_to_time2 THEN 1
			     ELSE 0 END*/
		INTO pd_work_date, ps_shift_cd/*, pi_Out*/
		FROM list_shift
		WHERE (pt_mtr_main_trans_time BETWEEN default_from_time1 AND default_to_time1 
				OR pt_mtr_main_trans_time BETWEEN default_from_time2 AND default_to_time2)
		AND is_active = 1
        LIMIT 1;
            
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_auto_vfa_work_timeblock_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_auto_vfa_work_timeblock_get`(
	IN pd_strans_date TIMESTAMP(6),
    IN pi_minute_block_type smallint,
    
    OUT pd_strans_time_block INT unsigned,
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2024/12/24
        Description: lay block theo gio
        Change logs:
    */
	
    DECLARE pd_strans_date_block DATETIME;

	set pd_strans_date_block = TIMESTAMPADD(MINUTE, FLOOR(TIMESTAMPDIFF(MINUTE, '1970-01-01 00:00:00', pd_strans_date) / 5) * 5, '1970-01-01 00:00:00');
    set pd_strans_time_block = HOUR(pd_strans_date_block) * 60 + MINUTE(pd_strans_date_block);
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_assembly_exc` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_assembly_exc`(
	ps_ActionType varchar(10),
    ps_LanguageCd varchar(10),
    
    ps_UserCd varchar(50),
    ps_UserName varchar(50),
    
    pi_PlanId bigint,
    pi_AssId bigint,
    pi_InputQty float,
   
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/06/19
        Description: tao thong tin cap lieu tu dong
        Change logs:
    */
    
    DECLARE pd_WordDate date;
    DECLARE pd_ShiftCd varchar(30);
    DECLARE ps_LineCd varchar(30);
    
    -- Lay thong tin cap lieu theo line
    IF ps_ActionType = 'S01' THEN
		SELECT work_date, shift_cd, line_cd 
				INTO pd_WordDate, pd_ShiftCd, ps_LineCd
			FROM vfa_work_plan
            WHERE plan_id = pi_PlanId;
            
		WITH MS AS (SELECT * FROM vfa_mtr_sum_master 
								WHERE mtr_mst_work_date = pd_WordDate
									AND mtr_mst_work_month = MONTH(pd_WordDate)
									AND mtr_mst_shift_cd = pd_ShiftCd
									AND mtr_mst_line_cd = ps_LineCd)
			SELECT MS.mtr_mst_work_date, 
				   MS.mtr_mst_shift_cd, 
                   MS.mtr_mst_line_cd, 
                   MS.mtr_mst_equip_cd,
                   CASE 'vn' WHEN 'vn' then eq.equipment_name_vn
					 WHEN 'en' then  eq.equipment_name_en
					 WHEN 'jp' then eq.equipment_name_jp
					 WHEN 'cn' then eq.equipment_name_cn
					 ELSE eq.equipment_name_zz END as equipment_name,
				  TT.ass_id,
				  TT.index_no,
                  pf.position_name,
                  TT.part_code,
                  TT.part_unit,
                  TT.container_spec,
                  TT.total_init_qty,
                  TT.total_init_container_qty,
                  TT.total_request_qty,
                  TT.total_request_container_qty,
                  TT.total_used_qty,
                  TT.total_used_container_qty,
                  TT.amr_request_date,
                  TT.amr_response_date,
                  TT.is_active
				FROM MS
                INNER JOIN vfa_mtr_map_wos_assembly_total TT
					ON MS.mtr_mst_work_date = TT.mtr_mst_work_date
                    AND MS.mtr_mst_id = TT.mtr_mst_id
				INNER JOIN list_equipment EQ
					ON MS.mtr_mst_equip_cd = EQ.equipment_id
				INNER JOIN list_equipmentsupplyprofiles pf
					ON MS.mtr_mst_equip_cd = pf.equipment_id
                    AND TT.index_no = pf.position_index;
	-- ELSEIF ps_ActionType = 'STOP' THEN
		
    END IF; 
    
    -- Lay thong tin cap lieu tu dong cho phong/line
    /*if ps_ActionType = 'S01' then
		-- Lay so luong da cap lieu
		
        WITH wo AS (
			SELECT *
				FROM vfa_mtr_map_wos
                WHERE wo_id = pi_wo_id
        ),
        lst_total AS (
			SELECT wo.wo_id, ass.ass_equip_id, ass.ass_index_no,
					SUM(IFNULL(ass_supply_qty, 0)) AS ass_supply_qty_total
				FROM wo
                INNER JOIN vfa_mtr_map_wos_assembly_supply ass
					ON wo.wo_id = ass.wo_id
				WHERE ass_amr_response_date IS NOT NULL
                GROUP BY wo.wo_id, ass.ass_equip_id, ass.ass_index_no
        )
		SELECT woas.ass_equip_id, 
			CASE 'vn' WHEN 'vn' then eq.equipment_name_vn
					 WHEN 'en' then  eq.equipment_name_en
					 WHEN 'jp' then eq.equipment_name_jp
					 WHEN 'cn' then eq.equipment_name_cn
					 ELSE eq.equipment_name_zz END as equipment_name, 
			woas.ass_index_no, 
			pf.position_name,
			woas.ass_part_code,
			woas.ass_request_qualify,
			woas.ass_lastest_amr_request_date,
			woas.ass_lastest_amr_response_date,
			woas.ass_request_qty,
			woas.ass_request_container,
			woas.ass_request_part_unit,
            woas.ass_request_qty - ifnull(lst_total.ass_supply_qty_total, 0) as ass_request_qty_rest,
            CEIL((woas.ass_request_qty - ifnull(lst_total.ass_supply_qty_total, 0))/woas.ass_request_container_spec) as ass_request_container_rest
		FROM wo
				INNER JOIN vfa_mtr_map_wos_assembly woas
					ON wo.wo_id = woas.wo_id
				INNER JOIN list_equipmentsupplyprofiles pf
					ON woas.ass_equip_id = pf.equipment_id
				INNER JOIN list_equipment eq
					ON woas.ass_equip_id = eq.equipment_id
				LEFT JOIN lst_total
					ON woas.wo_id = lst_total.wo_id
                    AND woas.ass_equip_id = lst_total.ass_equip_id
                    AND woas.ass_index_no = lst_total.ass_index_no
				WHERE wo.wo_id = pi_wo_id;
    end if;*/
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_assembly_gen` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_assembly_gen`(
	ps_ActionType varchar(10),
    ps_LanguageCd varchar(10),
    ps_UserName varchar(50),
    
    pi_wo_id bigint,
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/06/19
        Description: tao thong tin cap lieu tu dong
        Change logs:
    */
    
    DECLARE sPartCode varchar(30);
    DECLARE iWOPlanQty int;
    DECLARE sLineCd varchar(30);
    
    -- B1: ma hang duoc khai bao trong WO co su dung cac may duoc cap lieu tu dong hay khong
    -- Chua co thong tin bo tieu chuan nen chua lam duoc
    
    -- B2: lam thang may cap tam sat : may so 1
	SELECT wo_part_cd, wo_plan_qty, wo_line_cd into sPartCode, iWOPlanQty, sLineCd
		FROM vfa_mtr_map_wos
		WHERE wo_id = pi_wo_id
		AND wo_register_status_id = 2;
	
     -- Kiem tra neu line khong co cap lieu tu dong bang AMR thi thoat thu tuc, khong lam thao tac tiep theo
    IF NOT EXISTS(SELECT 1 FROM list_line WHERE line_id= sLineCd AND is_request_amr = 1) THEN
		LEAVE lblSP;
    END IF;
    
	INSERT INTO vfa_mtr_map_wos_assembly
		( wo_id,
		  ass_equip_id,
		  ass_index_no,
		  ass_part_code,
		  ass_request_qty,
		  ass_request_container,
          ass_request_qualify,
          ass_part_code_init,
          ass_request_qty_init,
          ass_request_part_unit,
          ass_request_container_spec,
		  ass_create_user)
		SELECT pi_wo_id, 
				equipment_id, 
				position_index, 
				part_code, 
				request_qty,
				CEIL(request_qty/container_spec),
				quantify,
				part_code,
				request_qty,
                part_unit,
                container_spec,
				ps_UserName
		FROM (
			WITH bom AS (
				WITH RECURSIVE bom_tree AS (
					SELECT 
						bom_id,
						part_code,
						parent_part_code,
						quantify,
						scrap,
						final_quantify,
						0 AS level
					FROM vfa_mtr_map_bom
					WHERE parent_part_code IS NULL OR parent_part_code = sPartCode
					UNION ALL

					SELECT 
						b.bom_id,
						b.part_code,
						b.parent_part_code,
						b.quantify,
						b.scrap,
						b.final_quantify,
						bt.level + 1
					FROM vfa_mtr_map_bom b
					INNER JOIN bom_tree bt ON b.parent_part_code = bt.part_code
				)
				SELECT * 
				FROM bom_tree
				WHERE level = 2
			),
			eqm_pro AS (
				SELECT pf.*, bom.part_code, bom.quantify, p.container_spec, p.part_unit
				FROM list_autoequipsupplyprofile pf
				INNER JOIN list_autosupplypart p ON pf.auto_supply_type_id = p.auto_supply_type_id
				INNER JOIN bom ON p.part_cd = bom.part_code
				WHERE pf.equipment_id = '1'
				AND p.is_active = 1
			)
			SELECT 
				pi_wo_id, 
				equipment_id, 
				position_index, 
				part_code, 
				quantify * iWOPlanQty as request_qty,
				container_spec,
                quantify,
                part_unit
			FROM eqm_pro
		) AS new_data
		WHERE NOT EXISTS (
			SELECT 1
			FROM vfa_mtr_map_wos_assembly existing
			WHERE existing.wo_id = new_data.pi_wo_id
			  AND existing.ass_equip_id = new_data.equipment_id
			  AND existing.ass_index_no = new_data.position_index
			  AND existing.ass_part_code = new_data.part_code
		);
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_assembly_gen01` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_assembly_gen01`(
	pd_WorkDate date,
    ps_ShiftCd varchar(20),
	ps_LineCd varchar(30),
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/06/19
        Description: tao thong tin cap lieu tu dong
        Change logs:
    */
    
    DECLARE ps_PartCode varchar(30);
    DECLARE pi_WOPlanQty int;
    DECLARE pi_WOId bigint;
  
    DECLARE done INT DEFAULT FALSE;
    DECLARE cur CURSOR FOR 
		WITH WO AS 
				(SELECT * 
				FROM  vfa_mtr_map_wos WO
				WHERE wo_prod_date = pd_WorkDate
				AND wo_shift_cd = ps_ShiftCd
                AND wo_line_cd = ps_LineCd)
			SELECT WO.wo_id, 
				   WO.wo_part_cd, 
				   WO.wo_plan_qty
				FROM WO 
                 INNER JOIN list_line LIN
					 ON WO.wo_line_cd = LIN.line_id
				 WHERE LIN.is_request_amr = 1;
		DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    OPEN cur;
    read_loop: LOOP
        FETCH cur INTO pi_WOId, ps_PartCode, pi_WOPlanQty;
        IF done THEN
            LEAVE read_loop;
        END IF;
        -- Tao du lieu
		INSERT INTO vfa_mtr_map_wos_assembly
			(wo_id,
			  ass_equip_id,
			  ass_index_no,
			  ass_part_code,
			  ass_request_qty,
			  -- ass_request_container,
			  ass_request_qualify,
			  ass_request_part_unit,
			  ass_request_container_spec,
			  ass_create_user)
			SELECT pi_WOId, 
					equipment_id, 
					position_index, 
					part_code, 
					request_qty,
					-- request_qty/container_spec,
					quantify,
					part_unit,
					container_spec,
					'system'
			FROM (
				WITH bom AS (
					WITH RECURSIVE bom_tree AS (
						SELECT 
							bom_id,
							part_code,
							parent_part_code,
							quantify,
							scrap,
							final_quantify,
							0 AS level
						FROM vfa_mtr_map_bom
						WHERE parent_part_code IS NULL OR parent_part_code = ps_PartCode
						UNION ALL

						SELECT 
							b.bom_id,
							b.part_code,
							b.parent_part_code,
							b.quantify,
							b.scrap,
							b.final_quantify,
							bt.level + 1
						FROM vfa_mtr_map_bom b
						INNER JOIN bom_tree bt ON b.parent_part_code = bt.part_code
					)
					SELECT * 
					FROM bom_tree
					WHERE level in (1, 2)
				),
				eqm_pro AS (
					SELECT pf.*, bom.part_code, bom.quantify, p.container_spec, p.part_unit
					FROM list_autoequipsupplyprofile pf
					INNER JOIN list_autosupplypart p ON pf.auto_supply_type_id = p.auto_supply_type_id
					INNER JOIN bom ON p.part_cd = bom.part_code
					WHERE pf.equipment_id in ('1', '25')
					AND p.is_active = 1
				)
				SELECT 
					pi_WOId as wo_id, 
					equipment_id, 
					position_index, 
					part_code, 
					quantify * pi_WOPlanQty as request_qty,
					container_spec,
					quantify,
					part_unit
				FROM eqm_pro
			) AS new_data
			WHERE NOT EXISTS (
						SELECT 1
						FROM vfa_mtr_map_wos_assembly existing
						WHERE existing.wo_id = new_data.wo_id
						  AND existing.ass_equip_id = new_data.equipment_id
						  AND existing.ass_index_no = new_data.position_index
						  AND existing.ass_part_code = new_data.part_code);
    END LOOP;

    CLOSE cur;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_assembly_gen02` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_assembly_gen02`(
	pd_WorkDate date,
    ps_ShiftCd varchar(20),
    ps_LineCd varchar(30),
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/06/25
        Description: tao thong tin cap lieu tong
        Change logs:
    */
    
    DECLARE ps_ass_equip_id VARCHAR(30);
    DECLARE ps_ass_index_no int;
    DECLARE ass_part_code varchar(30);
    DECLARE pi_ass_request_qty int;
    DECLARE pi_mtr_mst_id bigint unsigned;
    DECLARE ps_wo_line_cd VARCHAR(30);
    DECLARE pi_ass_request_container_spec float;
    DECLARE pi_amr_con_count int;
    DECLARE ps_part_unit varchar(10);
    
    DECLARE done INT DEFAULT FALSE;
    DECLARE cur CURSOR FOR 
		WITH WO AS 
				(SELECT * 
				FROM  vfa_mtr_map_wos WO
				WHERE wo_prod_date = pd_WorkDate
				AND wo_shift_cd = ps_ShiftCd
                AND wo_line_cd = ps_LineCd)
        SELECT WO.wo_line_cd, WOAS.ass_equip_id, WOAS.ass_index_no, WOAS.ass_part_code, SUM(ifnull(ass_request_qty, 0)), max(ass_request_container_spec),
					max(WOAS.ass_request_part_unit)
			FROM WO 
				INNER JOIN vfa_mtr_map_wos_assembly WOAS
					ON WO.wo_id = WOAS.wo_id
				WHERE WO.wo_prod_date = pd_WorkDate
                AND WO.wo_shift_cd = ps_ShiftCd
				GROUP BY WO.wo_line_cd, WOAS.ass_equip_id, WOAS.ass_index_no, WOAS.ass_part_code;
		DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
	
    SELECT system_config_value INTO pi_amr_con_count
		FROM list_systemconfig
        WHERE system_config_id = 'AMR_CONT_COUNT';
    
    OPEN cur;
    read_loop: LOOP
        FETCH cur INTO ps_wo_line_cd, ps_ass_equip_id, ps_ass_index_no, ass_part_code, pi_ass_request_qty, pi_ass_request_container_spec, ps_part_unit;
        IF done THEN
            LEAVE read_loop;
        END IF;
        SET pi_mtr_mst_id = NULL;
        SELECT mtr_mst_id INTO pi_mtr_mst_id
			FROM vfa_mtr_sum_master
            WHERE mtr_mst_work_date = pd_WorkDate
            AND mtr_mst_work_month = MONTH(pd_WorkDate)
            AND mtr_mst_shift_cd = ps_ShiftCd
            AND mtr_mst_line_cd = ps_wo_line_cd
			AND mtr_mst_equip_cd = ps_ass_equip_id;
            
        -- Tao du lieu
        IF pi_mtr_mst_id IS NOT NULL 
					AND NOT EXISTS(SELECT 1 FROM vfa_mtr_map_wos_assembly_total 
													WHERE mtr_mst_work_date = pd_WorkDate 
                                                    AND mtr_mst_id = pi_mtr_mst_id
                                                    AND index_no = ps_ass_index_no
                                                    AND part_code = ass_part_code) THEN
			
			INSERT INTO vfa_mtr_map_wos_assembly_total
						(mtr_mst_work_date,
						mtr_mst_id,
						index_no,
						part_code,
						container_spec,
						total_init_qty,
						total_init_container_qty,
						total_request_qty,
						total_request_container_qty,
						total_used_qty,
						total_used_container_qty,
                        part_unit,
						is_active,
						createuser)
					VALUES (pd_WorkDate,
							pi_mtr_mst_id,
							ps_ass_index_no,
							ass_part_code,
							pi_ass_request_container_spec,
							pi_ass_request_qty,
							pi_ass_request_qty/pi_ass_request_container_spec,
							ceil((pi_ass_request_qty/pi_ass_request_container_spec)/pi_amr_con_count) * pi_amr_con_count * pi_ass_request_container_spec,
							ceil((pi_ass_request_qty/pi_ass_request_container_spec)/pi_amr_con_count) * pi_amr_con_count,
							0,
							0,
                            ps_part_unit,
							0,
							'system');
        END IF;
    END LOOP;

    CLOSE cur;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_exc` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_exc`(
    ps_ActionType varchar(10),
    ps_LanguageCd varchar(10),
    
    ps_UserCd varchar(50),
    ps_UserName varchar(50),
    
    pi_WOId bigint,
   
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/06/19
        Description: tao thong tin cap lieu tu dong
        Change logs:
    */
    
    DECLARE pd_WordDate date;
    DECLARE pd_ShiftCd varchar(30);
    DECLARE ps_LineCd varchar(30);
    DECLARE pi_WOStatus tinyint;
    DECLARE pi_WorkMonth int;
    DECLARE pi_PendingWOId bigint;
    DECLARE ps_mtr_cd varchar(30);
    DECLARE ps_rtr_cd varchar(30);
    
    SELECT wo_prod_date, wo_shift_cd, wo_line_cd, wo_register_status_id
			INTO pd_WordDate, pd_ShiftCd, ps_LineCd, pi_WOStatus
		FROM vfa_mtr_map_wos WO
        WHERE wo_id = pi_WOId;
        
	SET pi_WorkMonth = MONTH(pd_WordDate);
    
    -- Kiem tra phai WO hien tai la WO co ngay start lon nhat khong
	SELECT wo_id INTO pi_PendingWOId
		FROM vfa_mtr_map_wos
		WHERE wo_prod_date = pd_WordDate
		AND wo_shift_cd = pd_ShiftCd
		AND wo_line_cd = ps_LineCd
		ORDER BY wo_start_datetime DESC
		LIMIT 1;
    
    -- Cap nhat thong tin cac ma hang cap lieu tu dong du theo WO 
    -- Bat dau WO, cap nhat cac ma hang
    IF ps_ActionType = 'UP01' THEN
		-- Neu WO dang start
        IF pi_WOStatus = 2 THEN
			SELECT wo_part_cd INTO ps_mtr_cd
				FROM vfa_mtr_map_wos
                WHERE wo_id = pi_WOId;
                
			-- Cap nhat ma rotor cho line VFA
            WITH RECURSIVE bom_tree AS (
						SELECT 
							bom_id,
							part_code,
							parent_part_code,
							quantify,
							scrap,
							final_quantify,
							0 AS level
						FROM vfa_mtr_map_bom
						WHERE parent_part_code IS NULL OR parent_part_code = ps_mtr_cd
						UNION ALL

						SELECT 
							b.bom_id,
							b.part_code,
							b.parent_part_code,
							b.quantify,
							b.scrap,
							b.final_quantify,
							bt.level + 1
						FROM vfa_mtr_map_bom b
						INNER JOIN bom_tree bt ON b.parent_part_code = bt.part_code
					)
					SELECT part_code INTO ps_rtr_cd
					FROM bom_tree
					WHERE level = 0
                    and part_code LIKE '10%';
			
            -- Cap nhat rtr
            UPDATE vfa_mtr_map_wos
				SET wo_rtr_part_cd = ps_rtr_cd
			WHERE wo_id = pi_WOId;
                    
			 -- Tu dong gen ra hang muc can cap lieu tu dong
			call usp_dj_vfa_mtr_map_wos_assembly_gen01(pd_WordDate,
													pd_ShiftCd,
													ps_LineCd,
													@pi_Out,
													@ps_Message);
													
			call usp_dj_vfa_mtr_map_wos_assembly_gen02(pd_WordDate,
													pd_ShiftCd,
													ps_LineCd,
													@pi_Out,
													@ps_Message);
                                                    
			 -- Cap nhat ke hoach san xuat
			call usp_dj_vfa_mtr_map_wos_up_plan(
				pd_WordDate,
				pd_WordDate,
				pd_ShiftCd,
                ps_LineCd,
				@pi_Out,
				@ips_Message
			);
            
          IF pi_PendingWOId = pi_WOId THEN
				SET sql_safe_updates = 0;
				
				-- Danh dau khong su dung cac ma linh kien cua WO khong dung
				WITH MT AS (SELECT * FROM vfa_mtr_sum_master 
											WHERE mtr_mst_work_date = pd_WordDate 
											AND mtr_mst_work_month = pi_WorkMonth
											AND mtr_mst_shift_cd = pd_ShiftCd
											AND mtr_mst_line_cd = ps_LineCd)
				UPDATE vfa_mtr_map_wos_assembly_total T
						INNER JOIN MT
							ON T.mtr_mst_work_date = MT.mtr_mst_work_date
							AND T.mtr_mst_id = MT.mtr_mst_id
					SET T.is_active = 0,
						T.disactive_date = NOW(),
						T.disactive_user = ps_UserName,
						T.disactive_action = CONCAT(ps_LineCd, ' start woid ', pi_WOId)
				WHERE part_code NOT IN (SELECT ass_part_code FROM vfa_mtr_map_wos_assembly WHERE wo_id = pi_WOId)
					AND IFNULL(is_active, 0) = 1;
				
				-- Danh dau khong su dung cac ma linh kien cua WO dang su dung
				 WITH MT AS (SELECT * FROM vfa_mtr_sum_master 
											WHERE mtr_mst_work_date = pd_WordDate 
											AND mtr_mst_work_month = pi_WorkMonth
											AND mtr_mst_shift_cd = pd_ShiftCd
											AND mtr_mst_line_cd = ps_LineCd)
				UPDATE vfa_mtr_map_wos_assembly_total T
						INNER JOIN MT
							ON T.mtr_mst_work_date = MT.mtr_mst_work_date
							AND T.mtr_mst_id = MT.mtr_mst_id
					SET T.is_active = 1,
						T.active_date = NOW(),
						T.active_user = ps_UserName,
						T.active_action = CONCAT(ps_LineCd,' start woid ', pi_WOId)
				WHERE part_code IN (SELECT ass_part_code FROM vfa_mtr_map_wos_assembly WHERE wo_id = pi_WOId)
					AND IFNULL(is_active, 0) = 0;
				
				SET sql_safe_updates = 1;
			END IF;
		-- Neu dong WO
		ELSEIF pi_WOStatus = 9 THEN
            IF pi_PendingWOId = pi_WOId THEN
            
				SET sql_safe_updates = 0;
				
				 WITH MT AS (SELECT * FROM vfa_mtr_sum_master 
											WHERE mtr_mst_work_date = pd_WordDate 
											AND mtr_mst_work_month = pi_WorkMonth
											AND mtr_mst_shift_cd = pd_ShiftCd
											AND mtr_mst_line_cd = ps_LineCd)
				UPDATE vfa_mtr_map_wos_assembly_total T
						INNER JOIN MT
							ON T.mtr_mst_work_date = MT.mtr_mst_work_date
							AND T.mtr_mst_id = MT.mtr_mst_id
					SET T.is_active = 0,
						T.disactive_date = NOW(),
						T.disactive_user = ps_UserName,
						T.disactive_action = CONCAT(ps_LineCd, ' stop woid ', pi_WOId)
				WHERE part_code IN (SELECT ass_part_code FROM vfa_mtr_map_wos_assembly WHERE wo_id = pi_WOId)
					AND IFNULL(is_active, 0) = 1;
				
				SET sql_safe_updates = 1;
                
			END IF;
		END IF;
    END IF; 
    
   
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dj_vfa_mtr_map_wos_up_plan` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dj_vfa_mtr_map_wos_up_plan`(
    pd_from_date date,
    pd_to_date date,
    ps_shift_cd varchar(10),
    ps_line_cd varchar(30),
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
    /*
        Developer: Tuyen 44058
        Create Date: 2025/31/10
        Description: cap nhat thong tin san xuat du tuong theo wo
        Change logs:
    */

    SET pi_Out = 0;
    SET ps_Message = 'No rows updated';

    UPDATE vfa_mtr_map_wos WO
    JOIN (
        WITH my_wo AS (
            SELECT * FROM vfa_mtr_map_wos WO
            WHERE WO.wo_prod_date BETWEEN pd_from_date AND pd_to_date
              AND (ps_shift_cd = '' OR WO.wo_shift_cd = ps_shift_cd)
              AND (ps_line_cd = '' OR WO.wo_line_cd = ps_line_cd)
              AND WO.wo_is_no_plan IS NULL
              AND WO.wo_register_status_id NOT IN (0, 8, 9)
        ),
        wo_pending AS (
            SELECT wo_no, wo_start_datetime, wo_line_cd, wo_prod_date, wo_shift_cd
            FROM (
                SELECT wo_no,
                       wo_prod_date,
                       wo_shift_cd,
                       wo_line_cd,
                       wo_start_datetime,
                       ROW_NUMBER() OVER (
                           PARTITION BY wo_prod_date, wo_shift_cd, wo_line_cd
                           ORDER BY wo_start_datetime DESC
                       ) AS rn
                FROM my_wo
                WHERE wo_register_status_id = 2
            ) AS ranked
            WHERE rn = 1
        ),
        base AS (
            SELECT
                WO.wo_no,
                WO.wo_prod_date,
                WO.wo_shift_cd,
                WO.wo_line_cd,
                WO.wo_plan_qty,
                SUM(IFNULL(WO.wo_plan_qty, 0)) OVER (
                    PARTITION BY WO.wo_prod_date, WO.wo_shift_cd, WO.wo_line_cd
                ) AS total_qty,
                CASE
                    WHEN L.prod_cap_qty > 0 THEN ROUND(
                        SUM(IFNULL(WO.wo_plan_qty, 0)) OVER (
                            PARTITION BY WO.wo_prod_date, WO.wo_shift_cd, WO.wo_line_cd
                        ) / L.prod_cap_qty * 60, 2
                    )
                    ELSE NULL
                END AS total_minutes,
                UNIX_TIMESTAMP(IFNULL(PWO.wo_start_datetime, P.from_work_datetime)) AS shift_start_seconds,
                WO.wo_lot_no_expand,
                IFNULL(PWO.wo_start_datetime, P.from_work_datetime) AS from_work_datetime,
                P.to_work_datetime
            FROM my_wo WO
            LEFT JOIN wo_pending PWO
              ON WO.wo_prod_date = PWO.wo_prod_date
             AND WO.wo_shift_cd = PWO.wo_shift_cd
             AND WO.wo_line_cd = PWO.wo_line_cd
            INNER JOIN list_line L
              ON CASE
                     WHEN LEFT(WO.wo_line_cd, 1) = 'R' THEN CONCAT('A', SUBSTRING(WO.wo_line_cd, 2))
                     ELSE WO.wo_line_cd
                 END = L.line_id
            INNER JOIN vfa_work_plan P
              ON WO.wo_prod_date = P.work_date
             AND WO.wo_shift_cd = P.shift_cd
             AND CASE
                     WHEN LEFT(WO.wo_line_cd, 1) = 'R' THEN CONCAT('A', SUBSTRING(WO.wo_line_cd, 2))
                     ELSE WO.wo_line_cd
                 END = P.line_cd
        ),
        allocated AS (
            SELECT
                *,
                CASE
                    WHEN total_qty > 0 AND total_minutes IS NOT NULL THEN ROUND(wo_plan_qty / total_qty * total_minutes, 2)
                    ELSE 0
                END AS allocated_minutes
            FROM base
        ),
        timed AS (
            SELECT
                *,
                SUM(allocated_minutes) OVER (
                    PARTITION BY wo_prod_date, wo_shift_cd, wo_line_cd
                    ORDER BY wo_lot_no_expand IS NULL, wo_lot_no_expand ASC, wo_no ASC
                    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
                ) AS cumulative_minutes
            FROM allocated
        )
        SELECT
            wo_no,
            wo_line_cd,
            LEAST(
                GREATEST(
                    FROM_UNIXTIME(shift_start_seconds + (cumulative_minutes - allocated_minutes) * 60),
                    from_work_datetime
                ),
                to_work_datetime
            ) AS plan_start_datetime,
            LEAST(
                FROM_UNIXTIME(shift_start_seconds + cumulative_minutes * 60),
                to_work_datetime
            ) AS plan_end_datetime
        FROM timed
    ) AS T
    ON WO.wo_no = T.wo_no
    SET
        WO.wo_start_plan_datetime = T.plan_start_datetime,
        WO.wo_end_plan_datetime = T.plan_end_datetime
    WHERE WO.wo_start_plan_datetime != T.plan_start_datetime
       OR WO.wo_end_plan_datetime != T.plan_end_datetime
       OR WO.wo_start_plan_datetime IS NULL
       OR WO.wo_end_plan_datetime IS NULL;

    SET pi_Out = ROW_COUNT();
    SET ps_Message = 'OK'; 
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboardall_01_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboardall_01_oee`(
	IN ps_request_type varchar(20),
    IN ps_is_cal_m_time int, # 1: CO TINH THOI GIAN  M04, M05; 0L khong tinh M04, M05
    IN ps_cur_work_date date,
    IN ps_cur_shift_cd varchar(20),
    IN pd_from_date date,
    IN pd_to_date date,
    IN ps_shift_cd varchar(20),
    IN ps_line_cd varchar(20),
    IN ps_dept_cd varchar(20),
    IN ps_part_cd varchar(30),
	IN ps_wo_no varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
lblSP:
BEGIN
  /*
		Developer: Tuyen 44058
        Create Date: 2025/09/11
        Description: Lay oee tu ngay den ngay
        Change logs:
 */
 
	DECLARE done INT DEFAULT FALSE;
  
    DECLARE pd_cs_work_date date;
	DECLARE ps_cs_shift_cd varchar(20);
	DECLARE ps_cs_line_cd varchar(20);
	DECLARE ps_cs_dept_cd varchar(20);
    DECLARE ps_cs_equip_cd varchar(20);
	DECLARE pi_cs_work_time float;
	DECLARE pi_cs_error_time float;
	DECLARE pi_cs_stand_design_qty int;
	DECLARE pi_cs_start_qty int;
    DECLARE pi_cs_equipment_quantity int;
	DECLARE pi_cs_qty_prod int;
	DECLARE pi_cs_qty_ng int;
    DECLARE pi_cs_start_error_time float;
    DECLARE pi_cs_recal_error_time float;
    DECLARE pi_cs_eq_sort_no int;
    DECLARE pi_cs_real_time float;
    DECLARE pi_cs_qty_good int;
    DECLARE pi_cs_eq_spm float;
    DECLARE pi_cs_is_calculate_a int;
    DECLARE pi_cs_is_calculate_p int;
    DECLARE pi_cs_is_calculate_q int;
    DECLARE pi_cs_equip_status int;
    DECLARE pi_cs_line_status int;
    DECLARE pi_cs_is_calculate_qty int;
    DECLARE pi_cs_mtr_mst_id bigint;
    DECLARE pi_A float;
    DECLARE pi_P float;
    DECLARE pi_PB float;
    DECLARE pi_Q float;
    DECLARE pi_a_value_t float;
	DECLARE pi_a_value_b float;
	DECLARE pi_p_value_t float;
	DECLARE pi_p_value_b float;
	DECLARE pi_q_value_t float;
	DECLARE pi_q_value_b float;
    DECLARE pi_motor_defect_qty int;
	DECLARE pi_rotor_defect_qty int;
	DECLARE pi_housing_defect_qty int;
	DECLARE pi_endbell_defect_qty int;
    DECLARE pi_is_calculate_motor int;
	DECLARE pi_is_calculate_rotor int;
	DECLARE pi_is_calculate_housing int;
	DECLARE pi_is_calculate_endbell int;
    DECLARE pi_motor_qty int;
    DECLARE pi_downtime_M05 float;
    DECLARE pi_changeover_M04 float;
    DECLARE pd_now timestamp(6);
    DECLARE ps_cs_part_cd varchar(30);
    DECLARE pi_is_cur_shift int;
    DECLARE pi_qty_perh_target int;
    DECLARE pi_qty_perh_real int;
    DECLARE pi_plan_id bigint;
	
    DECLARE cur CURSOR FOR
        WITH MT AS (SELECT * FROM vfa_mtr_sum_master 
								WHERE pd_from_date IS NOT NULL AND pd_to_date IS NOT NULL -- Ngay khong duoc empty
                                AND DATEDIFF(pd_to_date, pd_from_date) <=366
                                AND mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
                                AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
                                AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)),
			MBE AS (SELECT mas.mtr_mst_id,
						-- SUM(IFNULL(sbe.mtr_event_sum_error_count, 0)) AS mtr_event_sum_error_counts,
						SUM(IFNULL(sbe.mtr_event_sum_errprocess_time, 0)) AS mtr_event_sum_errprocess_times
					FROM MT mas
					INNER JOIN vfa_mtr_sum_main_byevent sbe
						ON mas.mtr_mst_work_date = sbe.mtr_mst_work_date
						AND mas.mtr_mst_work_month = sbe.mtr_mst_work_month
						AND mas.mtr_mst_id = sbe.mtr_mst_id
					GROUP BY mas.mtr_mst_id),
			PLAN AS (SELECT *, 
							TIMESTAMPDIFF(MINUTE, from_work_datetime, IF(to_work_datetime > NOW(), NOW(), to_work_datetime)) AS work_time -- Neu ca lam viec chua ket thuc thi lay gio hien tai
                            FROM vfa_work_plan 
								WHERE work_date BETWEEN pd_from_date AND pd_to_date),
			PE AS (SELECT pl.work_date, pl.shift_cd, pl.line_cd, 
						SUM(TIMESTAMPDIFF(MINUTE, wpe.from_datetime, IFNULL(wpe.to_datetime, NOW()))) AS sum_pe_time
					FROM PLAN pl
                    INNER JOIN vfa_work_plan_event wpe ON pl.plan_id = wpe.plan_id
                    GROUP BY pl.work_date, pl.shift_cd, pl.line_cd),
            LN AS (SELECT * FROM list_line)
			SELECT MT.mtr_mst_work_date,
				   MT.mtr_mst_shift_cd,
                   MT.mtr_mst_line_cd,
                   MT.mtr_mst_dept_cd,
                   MT.mtr_mst_equip_cd,
                   PLAN.work_time - ifnull(PE.sum_pe_time, 0) as work_time, -- Tru thoi gian xay ra event
				   (MX.mtr_summx_errprocess_time - ifnull(MBE.mtr_event_sum_errprocess_times, 0))/60 AS mtr_summx_errprocess_time,
                   MT.mtr_mst_design_qty,
                   -- MT.mtr_mst_start_qty,
                   -- SUBSTRING_INDEX(MX.mtr_summx_prod_qty_lst, ',', 1) AS mtr_mst_start_qty,
                   CAST(COALESCE(NULLIF(SUBSTRING_INDEX(MX.mtr_summx_prod_qty_lst, ',', 1), ''), '0') AS UNSIGNED) AS mtr_mst_start_qty,
                   if(EQ.is_winding_equip = 0, EQ.standard_rate, LN.winding_equip_qty) as equipment_quantity,
                   MX.mtr_summx_pro_qty,
                   MX.mtr_summx_reject_qty,
                   MT.mtr_mst_start_error_time/60 as mtr_mst_start_error_time,
                   eq.sort_no as eq_sort_no,
                   eq.is_calculate_a,
                   eq.is_calculate_p,
                   eq.is_calculate_q,
                   eq.is_calculate_qty,
                   eq.is_calculate_motor,
                   eq.is_calculate_rotor,
                   eq.is_calculate_housing,
                   eq.is_calculate_endbell,
                   MX.mtr_summx_equip_status,
                   MT.mtr_mst_id,
                   MX.mtr_summx_pro_downtime_M05_sec/60,
                   MX.mtr_summx_pro_changeover_M04_sec/60,
                   MT.mtr_mst_standard_qty,
                   PLAN.plan_id
				FROM MT
                INNER JOIN LN
					 ON MT.mtr_mst_line_cd = LN.line_id
                INNER JOIN PLAN
					 ON MT.mtr_mst_work_date = PLAN.work_date
                     AND MT.mtr_mst_shift_cd = PLAN.shift_cd
                     AND MT.mtr_mst_line_cd = PLAN.line_cd
				LEFT JOIN PE
					 ON MT.mtr_mst_work_date = PE.work_date
                     AND MT.mtr_mst_shift_cd = PE.shift_cd
                     AND MT.mtr_mst_line_cd = PE.line_cd
                INNER JOIN vfa_mtr_sum_mainmax MX
					ON MT.mtr_mst_work_date = MX.mtr_mst_work_date
					AND MT.mtr_mst_work_month = MX.mtr_mst_work_month
                    AND MT.mtr_mst_id = MX.mtr_mst_id
				LEFT JOIN MBE
					ON MT.mtr_mst_id = MBE.mtr_mst_id
				INNER JOIN (select *
								from list_equipment where is_active = 1) eq
					ON MT.mtr_mst_equip_cd = eq.equipment_id;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    -- Create temporary table
    DROP TEMPORARY TABLE IF EXISTS temp_oee;
    
    CREATE TEMPORARY TABLE temp_oee (
		work_date date,
        shift_cd varchar(20),
        line_cd varchar(20),
        dept_cd varchar(20),
        equip_cd varchar(20),
        work_time float,
        error_time float,
        start_error_time float,
        real_time float,
        stand_design_qty int,
		start_qty int,
        qty_prod int,
        qty_ng int,
        qty_good int,
        a_value float,
        p_value float,
        q_value float,
        a_value_t float,
        a_value_b float,
        p_value_t float,
        p_value_b float,
        q_value_t float,
        q_value_b float,
        eq_sort_no int,
        eq_spm float,
        is_calculate_a int,
        is_calculate_p int,
        is_calculate_q int,
        is_calculate_qty int,
        equip_status int,
        line_status int,
        motor_defect_qty int,
        rotor_defect_qty int,
        housing_defect_qty int,
        endbell_defect_qty int,
        motor_qty int,
        part_cd varchar(30),
        downtime_M05 float,
        changeover_M04 float,
        qty_perh_target int,
        qty_perh_real int
    );
    
    OPEN cur;
    read_loop: LOOP
        FETCH cur INTO pd_cs_work_date, ps_cs_shift_cd, ps_cs_line_cd, ps_cs_dept_cd, ps_cs_equip_cd, pi_cs_work_time, pi_cs_error_time, 
						pi_cs_stand_design_qty, pi_cs_start_qty, pi_cs_equipment_quantity, pi_cs_qty_prod, pi_cs_qty_ng, pi_cs_start_error_time, pi_cs_eq_sort_no,
                        pi_cs_is_calculate_a, pi_cs_is_calculate_p, pi_cs_is_calculate_q, pi_cs_is_calculate_qty, 
                        pi_is_calculate_motor, pi_is_calculate_rotor, pi_is_calculate_housing, pi_is_calculate_endbell, 
                        pi_cs_equip_status, pi_cs_mtr_mst_id, pi_downtime_M05, pi_changeover_M04,
                        pi_qty_perh_target, pi_plan_id;
        IF done THEN
            LEAVE read_loop;
        END IF;
		
        IF IFNULL(pi_cs_equipment_quantity, 0) = 0 THEN
			SET pi_cs_equipment_quantity = 1;
        END IF;
        
        SET pi_cs_recal_error_time = pi_cs_error_time /*- ifnull(pi_cs_start_error_time, 0)*/ ;
        IF pi_cs_recal_error_time < 0 THEN
			SET pi_cs_recal_error_time = 0;
        END IF;
        
        SET pi_cs_work_time = pi_cs_work_time + (pi_cs_start_qty * 60 / (pi_cs_stand_design_qty / pi_cs_equipment_quantity));
        SET pi_cs_real_time = pi_cs_work_time - pi_cs_recal_error_time;
        SET pi_cs_qty_good = pi_cs_qty_prod - pi_cs_qty_ng;
        
        # Tinh kha dung
        IF pi_cs_real_time > 0 THEN
			SET pi_A = CAST(pi_cs_real_time AS FLOAT) / pi_cs_work_time;
            
			 IF pi_cs_is_calculate_a = 1 THEN
				SET pi_a_value_t = pi_cs_real_time;
                SET pi_a_value_b = pi_cs_work_time;
			ELSE
				SET pi_a_value_t = 0;
                SET pi_a_value_b = 0;
            END IF;
		ELSE 
			SET pi_A = 0;
		END IF;
        
        # Tinh hieu suat
        SET pi_cs_eq_spm = (pi_cs_stand_design_qty / 60) / pi_cs_equipment_quantity;
		SET pi_PB = pi_cs_eq_spm * CAST(pi_cs_work_time AS FLOAT);
		IF pi_PB > 0 THEN
			SET pi_P = pi_cs_qty_prod / pi_PB;
            
             IF pi_cs_is_calculate_p = 1 THEN
				SET pi_p_value_t = pi_cs_qty_prod;
                SET pi_p_value_b = pi_PB;
			ELSE
				SET pi_p_value_t = 0;
                SET pi_p_value_b = 0;
			END IF;
        ELSE 
			SET pi_P = 0;
        END IF;
        
        # Tinh chat luong
        IF pi_cs_qty_prod > 0 THEN
			SET pi_Q = (pi_cs_qty_prod - pi_cs_qty_ng) / pi_cs_qty_prod;
            
            IF pi_cs_is_calculate_q = 1 THEN
				SET pi_q_value_t = (pi_cs_qty_prod - pi_cs_qty_ng);
                SET pi_q_value_b = pi_cs_qty_prod;
			ELSE
				SET pi_q_value_t = 0;
                SET pi_q_value_b = 0;
            END IF;
		ELSE 
			SET pi_Q = 0;
        END IF;
        
        # Tinh trang san xuat
        IF pi_cs_is_calculate_qty != 1 THEN
			SET pi_cs_line_status = NULL;
            SET pi_motor_qty = 0;
            SET pi_qty_perh_target = 0;
            SET pi_qty_perh_real = 0;
		ELSE 
			SET pi_cs_line_status = pi_cs_equip_status;
            SET pi_motor_qty = pi_cs_qty_prod; -- pi_cs_qty_good
            IF pi_cs_work_time > 0 THEN
				SET pi_qty_perh_real = pi_cs_qty_prod / (pi_cs_work_time/60);
			END IF;
        END IF;
        
        # Tinh so luong phe pham tung cong doan
        IF pi_is_calculate_motor = 1 THEN
			SET pi_motor_defect_qty = pi_cs_qty_ng;
		ELSE 
			SET pi_motor_defect_qty = 0;
        END IF;
        
        IF pi_is_calculate_rotor = 1 THEN
			SET pi_rotor_defect_qty = pi_cs_qty_ng;
        ELSE
			SET pi_rotor_defect_qty = 0;
        END IF;
        
        IF pi_is_calculate_housing = 1 THEN
			SET pi_housing_defect_qty = pi_cs_qty_ng;
        ELSE 
			SET pi_housing_defect_qty = 0;
        END IF;
        
        IF pi_is_calculate_endbell = 1 THEN
			SET pi_endbell_defect_qty = pi_cs_qty_ng;
        ELSE
			SET pi_endbell_defect_qty = 0;
        END IF;
        
        SET ps_cs_part_cd = '';
        # Neu la ca hien tai
        IF EXISTS(SELECT 1 FROM vfa_mtr_sum_master 
									WHERE mtr_mst_work_date = ps_cur_work_date
                                    AND mtr_mst_work_month = MONTH(ps_cur_work_date)
                                    AND mtr_mst_id = pi_cs_mtr_mst_id
                                    AND mtr_mst_shift_cd = ps_cur_shift_cd) THEN
                                    
			 SET pi_is_cur_shift = 1;
		  
			  # Neu la may xep motor thi lay ma hang san xuat
			  IF pi_cs_is_calculate_qty = 1 THEN
					SELECT wo_part_cd INTO ps_cs_part_cd
						FROM vfa_mtr_map_wos
						WHERE wo_prod_date = ps_cur_work_date
						AND wo_shift_cd = ps_cur_shift_cd
                        AND wo_line_cd = ps_cs_line_cd
						AND wo_register_status_id = 2
                        LIMIT 1;
				END IF;
		END IF;
        
        IF ps_is_cal_m_time = 1 and pi_is_cur_shift = 1 THEN
				SELECT 
					   -- TH loi khi khong co su kien gi dien ra tai line
					   SUM(IF(mtr_sts_equip_status=2 and mtr_sts_line_event_type_id IS NULL, total_in_min, 0)),
                       -- TH doi hang chi dien ra khi co su kien doi hang
					   SUM(IF(mtr_sts_equip_status in (2, 3) and mtr_sts_line_event_type_id = 1, total_in_min, 0)) INTO pi_downtime_M05, pi_changeover_M04
					FROM (SELECT IFNULL(IF(mtr_sts_is_wait_update = 1, TIMESTAMPDIFF(MINUTE, mtr_sts_begin_time, NOW()), mtr_sts_total_in_second/60), 0) AS total_in_min,
								 mtr_sts_equip_status, mtr_sts_line_event_type_id
							FROM vfa_mtr_sum_main_equipstatus
							 WHERE mtr_mst_work_date = pd_cs_work_date
								 AND mtr_mst_work_month = MONTH(pd_cs_work_date)
								 AND mtr_mst_id = pi_cs_mtr_mst_id) A;
		END IF;
        
        INSERT INTO temp_oee (work_date, shift_cd, line_cd, dept_cd, equip_cd,
								work_time, real_time, error_time, stand_design_qty, start_qty,
								qty_prod, qty_ng, qty_good, a_value, p_value, q_value, start_error_time, eq_sort_no, eq_spm,
                                is_calculate_a, is_calculate_p, is_calculate_q, is_calculate_qty,
                                a_value_t, a_value_b, p_value_t, p_value_b, q_value_t, q_value_b, 
                                equip_status, line_status,
                                motor_defect_qty, rotor_defect_qty, housing_defect_qty, endbell_defect_qty, motor_qty,
                                part_cd,
                                downtime_M05, changeover_M04,
                                qty_perh_target, qty_perh_real)
			VALUES (pd_cs_work_date, ps_cs_shift_cd, ps_cs_line_cd, ps_cs_dept_cd, ps_cs_equip_cd,
					  IFNULL(pi_cs_work_time, 0), IFNULL(pi_cs_real_time, 0), IFNULL(pi_cs_error_time, 0), 
                      IFNULL(pi_cs_stand_design_qty, 0), IFNULL(pi_cs_start_qty, 0),
					  IFNULL(pi_cs_qty_prod, 0) , IFNULL(pi_cs_qty_ng, 0), IFNULL(pi_cs_qty_good, 0), 
                      IFNULL(pi_A, 0), IFNULL(pi_P, 0), IFNULL(pi_Q, 0), IFNULL(pi_cs_start_error_time, 0), IFNULL(pi_cs_eq_sort_no, 0), pi_cs_eq_spm,
                      pi_cs_is_calculate_a, pi_cs_is_calculate_p, pi_cs_is_calculate_q, pi_cs_is_calculate_qty,
                      IFNULL(pi_a_value_t, 0), IFNULL(pi_a_value_b, 0), IFNULL(pi_p_value_t, 0), IFNULL(pi_p_value_b, 0), IFNULL(pi_q_value_t, 0), IFNULL(pi_q_value_b, 0), 
                      pi_cs_equip_status, pi_cs_line_status, 
                      pi_motor_defect_qty, pi_rotor_defect_qty, pi_housing_defect_qty, pi_endbell_defect_qty, pi_motor_qty,
                      IFNULL(ps_cs_part_cd, ''),
                      IFNULL(pi_downtime_M05, 0), IFNULL(pi_changeover_M04, 0),
                      IFNULL(pi_qty_perh_target, 0), IFNULL(pi_qty_perh_real, 0));
    END LOOP;

    CLOSE cur;

    /*SELECT * FROM temp_oee
    ORDER BY work_date, shift_cd, line_cd, eq_sort_no;*/
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboardall_02_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboardall_02_oee`(
	IN ps_action_type varchar(20),
    IN ps_is_cal_m_time int,
    IN pd_from_date date,
    IN pd_to_date date,
    IN ps_shift_cd varchar(20),
    IN ps_line_cd varchar(20),
    IN ps_dept_cd varchar(20),
    IN ps_part_cd varchar(30),
	IN ps_wo_no varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  /*
		Developer: Tuyen 44058
        Create Date: 2025/09/11
        Description: Tong hop OEE theo ngay, ca
        Change logs:
 */
	DECLARE ps_request_type varchar(20);
    
    CALL usp_auto_vfa_work_plan_get(
									now(),
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
    
    IF pd_from_date is null THEN
		SET pd_from_date = @pd_work_date;
        SET pd_to_date = @pd_work_date;
        SET ps_shift_cd = @ps_shift_cd;
        SET ps_request_type = 'NOW';
    ELSE
		SET ps_request_type = 'LAST';
    END IF;
    
	CALL usp_dsblive_vfa_mtr_maindashboardall_01_oee(ps_request_type,
													ps_is_cal_m_time,
                                                    @pd_work_date,
                                                    @ps_shift_cd,
													pd_from_date,
													pd_to_date,
                                                    ps_shift_cd,
													ps_line_cd,
													ps_dept_cd,
													ps_part_cd,
													ps_wo_no,
													ps_language_id,
													
												    @pi_Out,
												    @ps_Message);
                                                    
	IF ps_action_type = 'BY_DETAIL' THEN
		SELECT work_date,
				shift_cd,
				line_cd,
				dept_cd,
				equip_cd,
				work_time,
				error_time,
				start_error_time,
				real_time,
				stand_design_qty,
				start_qty,
				qty_prod,
				qty_ng,
				qty_good,
				a_value,
				p_value,
				q_value,
				a_value_t,
				a_value_b,
				p_value_t,
				p_value_b,
				q_value_t,
				q_value_b,
				eq_sort_no,
				eq_spm,
				is_calculate_a,
				is_calculate_p,
				is_calculate_q
			FROM temp_oee;
    ELSEIF ps_action_type = 'BY_SHIFT' THEN
		DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_shift;
		
		CREATE TEMPORARY TABLE temp_oee_sum_shift (
			WorkDate date,
			ShiftCd varchar(20),
			Item varchar(50),
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float,
            LineStatus int
		);
		
		INSERT temp_oee_sum_shift (WorkDate, ShiftCd, Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b, LineStatus)
			SELECT work_date, shift_cd, line_cd, max(dept_cd), sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b), max(line_status)
				FROM temp_oee
				GROUP BY work_date, shift_cd, line_cd;
		
		SET sql_safe_updates = 0;
		
		UPDATE temp_oee_sum_shift
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000;
			
		SET sql_safe_updates = 1;
		
		SELECT * FROM temp_oee_sum_shift;
        
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_shift;
	ELSEIF ps_action_type = 'BY_LINE' THEN
		DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_line;
        
		CREATE TEMPORARY TABLE temp_oee_sum_line (
			Item varchar(50),
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float,
            LineStatus int
		);
        
        INSERT temp_oee_sum_line (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b, LineStatus)
			SELECT line_cd, max(dept_cd), sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b), max(line_status)
				FROM temp_oee
				GROUP BY line_cd;
		
		SET sql_safe_updates = 0;
		
		UPDATE temp_oee_sum_line
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000;
			
		SET sql_safe_updates = 1;
		
		SELECT * FROM temp_oee_sum_line;
        
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_line;
	ELSEIF ps_action_type = 'BY_SEC' THEN
		DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_sec;
        
		CREATE TEMPORARY TABLE temp_oee_sum_sec (
			Item varchar(50),
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float
		);
        
        INSERT temp_oee_sum_sec (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b)
			SELECT dept_cd, MAX(DEPT.parent_id), sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b)
				FROM temp_oee T
                INNER JOIN list_department DEPT
					ON T.dept_cd = DEPT.department_id
				GROUP BY dept_cd;
		
		SET sql_safe_updates = 0;
		
		UPDATE temp_oee_sum_sec
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000;
			
		SET sql_safe_updates = 1;
		
		SELECT * FROM temp_oee_sum_sec;
        
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_sec;
    ELSEIF ps_action_type = 'BY_DEPT' THEN
		DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_dept;
        
		CREATE TEMPORARY TABLE temp_oee_sum_dept (
			Item varchar(50),
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float
		);
        
        INSERT temp_oee_sum_dept (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b)
			SELECT DEPT.parent_id, 'VDM', sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b)
				FROM temp_oee T
                INNER JOIN list_department DEPT
					ON T.dept_cd = DEPT.department_id
				GROUP BY DEPT.parent_id;
		
		SET sql_safe_updates = 0;
		
		UPDATE temp_oee_sum_dept
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000;
			
		SET sql_safe_updates = 1;
		
		SELECT * FROM temp_oee_sum_dept; 
        
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_dept;
	ELSEIF ps_action_type = 'BY_VDM' THEN
		DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_vnm;
        
		CREATE TEMPORARY TABLE temp_oee_sum_vnm (
			Item varchar(50) primary key,
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float
		);
        
        INSERT temp_oee_sum_vnm (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b)
			SELECT 'VDM', '', sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b)
				FROM temp_oee T;
		
		UPDATE temp_oee_sum_vnm
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000
			WHERE Item = 'VDM';
	
		SELECT * FROM temp_oee_sum_vnm; 
        
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_vnm;
	ELSEIF ps_action_type = 'BY_ALL'  THEN
        DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_all;
        
		CREATE TEMPORARY TABLE temp_oee_sum_all (
			Item varchar(50) primary key,
			ParentItem varchar(50),
			AValue_t float,
			AValue_b float,
			PValue_t float,
			PValue_b float,
			QValue_t float,
			QValue_b float,
			OEE_Value float,
            MotorDefectQty int,
            RotorDefectQty int,
            HousingDefectQty int,
            EndbellDefectQty int,
            MotorQty int,
            PartCd varchar(30),
            LineStatus int,
            DownTimeM05 int,
            ChangeOverM04 int,
            QtyPerhTarget int,
            QtyPerhReal int
		);

		INSERT temp_oee_sum_all (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b, LineStatus,
									MotorDefectQty, RotorDefectQty, HousingDefectQty, EndbellDefectQty, MotorQty, PartCd,
                                    DownTimeM05, ChangeOverM04/*, QtyPerhTarget*/ , QtyPerhReal)
			SELECT line_cd, max(dept_cd), sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b), max(line_status),
									sum(motor_defect_qty), sum(rotor_defect_qty), sum(housing_defect_qty), sum(endbell_defect_qty), sum(motor_qty), max(part_cd),
                                    sum(downtime_M05), sum(changeover_M04)/*, sum(qty_perh_target)*/ , /*sum(qty_perh_real)*/ if(sum(work_time)>0, sum(qty_prod) / (sum(work_time)/60), 0)
				FROM temp_oee
				GROUP BY line_cd;
		
        INSERT temp_oee_sum_all (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b,
								MotorDefectQty, RotorDefectQty, HousingDefectQty, EndbellDefectQty, MotorQty,
                                DownTimeM05, ChangeOverM04, QtyPerhReal)
			SELECT dept_cd, MAX(DEPT.parent_id), sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b),
								sum(motor_defect_qty), sum(rotor_defect_qty), sum(housing_defect_qty), sum(endbell_defect_qty), sum(motor_qty),
                                sum(downtime_M05), sum(changeover_M04), if(sum(work_time)>0, sum(qty_prod) / (sum(work_time)/60), 0)
					FROM temp_oee T
					INNER JOIN list_department DEPT
						ON T.dept_cd = DEPT.department_id
					GROUP BY dept_cd;
        
		INSERT temp_oee_sum_all (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b,
									MotorDefectQty, RotorDefectQty, HousingDefectQty, EndbellDefectQty, MotorQty,
                                    DownTimeM05, ChangeOverM04, QtyPerhReal)
			SELECT DEPT.parent_id, 'VDM', sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b),
						sum(motor_defect_qty), sum(rotor_defect_qty), sum(housing_defect_qty), sum(endbell_defect_qty), sum(motor_qty),
                        sum(downtime_M05), sum(changeover_M04), if(sum(work_time)>0, sum(qty_prod) / (sum(work_time)/60), 0)
				FROM temp_oee T
                INNER JOIN list_department DEPT
					ON T.dept_cd = DEPT.department_id
				GROUP BY DEPT.parent_id;
		
        INSERT temp_oee_sum_all (Item, ParentItem, AValue_t, AValue_b, PValue_t, PValue_b, QValue_t, QValue_b,
								MotorDefectQty, RotorDefectQty, HousingDefectQty, EndbellDefectQty, MotorQty,
                                DownTimeM05, ChangeOverM04, QtyPerhReal)
			SELECT 'VDM', '', sum(a_value_t), sum(a_value_b), sum(p_value_t), sum(p_value_b), sum(q_value_t), sum(q_value_b),
						sum(motor_defect_qty), sum(rotor_defect_qty), sum(housing_defect_qty), sum(endbell_defect_qty), sum(motor_qty),
                        sum(downtime_M05), sum(changeover_M04), if(sum(work_time)>0, sum(qty_prod) / (sum(work_time)/60), 0)
				FROM temp_oee T;
		
        SET sql_safe_updates = 0;
		
		UPDATE temp_oee_sum_all
			SET OEE_Value = IF(AValue_b > 0, AValue_t / AValue_b * 100, 0) 
							* IF(PValue_b > 0, PValue_t / PValue_b * 100, 0) 
							* IF(QValue_b, QValue_t / QValue_b * 100, 0) / 10000;
			
		SET sql_safe_updates = 1;
        
        SELECT Item,
			   IFNULL(CASE ps_language_id WHEN 'vn' then D.department_name_vn
								 WHEN 'en' then  D.department_name_en
								 WHEN 'jp' then D.department_name_jp
								 WHEN 'cn' then D.department_name_cn
								 ELSE D.department_name_zz END, Item) as ItemName,
				ParentItem,
				OEE_Value,
				MotorDefectQty,
				RotorDefectQty,
				HousingDefectQty,
				EndbellDefectQty,
                MotorQty,
                DownTimeM05,
                ChangeOverM04,
                LineStatus,
                PartCd,
                -- QtyPerhTarget,
                LN.prod_target_qty AS QtyPerhTarget, -- Chi lay target hien tai
                QtyPerhReal
            FROM temp_oee_sum_all A
            LEFT JOIN list_department D
				ON A.Item = D.department_id
			LEFT JOIN list_line LN
				ON A.Item = LN.line_id;   
            
            DROP TEMPORARY TABLE IF EXISTS temp_oee_sum_all; 
    END IF;
    
	DROP TEMPORARY TABLE IF EXISTS temp_oee;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboardall_m04_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboardall_m04_oee`(
	IN ps_action_type varchar(20),
    IN pd_from_date date,
    IN pd_to_date date,
    IN ps_shift_cd varchar(20),
    
    IN pd_pre_from_date date,
    IN pd_pre_to_date date,
    IN ps_pre_shift_cd varchar(20),
    
    IN ps_line_cd varchar(20),
    IN ps_dept_cd varchar(20),
    IN ps_equip_cd varchar(20),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  /*
		Developer: Tuyen 44058
        Create Date: 2025/10/20
        Description: Thong ke lien quan M05 su co may moc
        Change logs:
 */
    CALL usp_auto_vfa_work_plan_get(
									now(),
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
    -- Thong ke theo line
    IF ps_action_type = 'RPT01' THEN
		SELECT 
			   CUR.mtr_mst_line_cd, 
               CUR.mtr_mst_equip_cd,
               PRE.mtr_summx_pro_changeover_M04 AS mtr_pre_summx_pro_changeover_M04,
               CUR.mtr_summx_pro_changeover_M04, 
               PL.work_time,
               IF(PL.work_time> 0, (CUR.mtr_summx_pro_changeover_M04/PL.work_time), 0) AS loss_per,
               IF(PRE.mtr_summx_pro_changeover_M04 > 0, (CUR.mtr_summx_pro_changeover_M04 - PRE.mtr_summx_pro_changeover_M04)/PRE.mtr_summx_pro_changeover_M04, 0) AS trend
			FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master 
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd)) 
				SELECT MAS.mtr_mst_line_cd,
					   MAS.mtr_mst_equip_cd,	
					   SUM(IFNULL(MX.mtr_summx_pro_changeover_M04_sec, 0)) AS mtr_summx_pro_changeover_M04
					FROM MAS 
					INNER JOIN vfa_mtr_sum_mainmax MX
						ON MAS.mtr_mst_work_date = MX.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = MX.mtr_mst_work_month
						AND MAS.mtr_mst_id = MX.mtr_mst_id
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd) CUR
                
                -- INNER JOIN VOI KE HOACH SAN XUAT
                INNER JOIN 
                
					(SELECT line_cd,
							SUM(TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime)) AS work_time
							FROM vfa_work_plan  
								WHERE work_date BETWEEN pd_from_date AND pd_to_date
								GROUP BY line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd
                
                -- LEFT JOIN VOI KHOANG THOI GIAN CAN SO SANH
                LEFT JOIN 
                
                (WITH MAS AS (SELECT * FROM vfa_mtr_sum_master 
										WHERE mtr_mst_work_date BETWEEN pd_pre_from_date AND pd_pre_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_pre_from_date) AND MONTH(pd_pre_to_date)
                                        AND (ps_pre_shift_cd = '' OR mtr_mst_shift_cd = ps_pre_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd)) 
				SELECT MAS.mtr_mst_line_cd,
					   MAS.mtr_mst_equip_cd,	
					   SUM(IFNULL(MX.mtr_summx_pro_changeover_M04_sec, 0)) AS mtr_summx_pro_changeover_M04
					FROM MAS 
					INNER JOIN vfa_mtr_sum_mainmax MX
						ON MAS.mtr_mst_work_date = MX.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = MX.mtr_mst_work_month
						AND MAS.mtr_mst_id = MX.mtr_mst_id
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd) PRE
				
                    ON CUR.mtr_mst_line_cd = PRE.mtr_mst_line_cd
                    AND CUR.mtr_mst_equip_cd = PRE.mtr_mst_equip_cd
			
				ORDER BY CUR.mtr_summx_pro_changeover_M04 DESC;
                    
	-- Thong ke theo may
    ELSEIF ps_action_type = 'RPT02' THEN
		SELECT 
			   CUR.mtr_mst_line_cd, 
               PRE.mtr_summx_pro_changeover_M04 AS mtr_pre_summx_pro_changeover_M04,
               CUR.mtr_summx_pro_changeover_M04, 
               PL.work_time,
               IF(PL.work_time> 0, (CUR.mtr_summx_pro_changeover_M04/PL.work_time), 0) AS loss_per,
               IF(PRE.mtr_summx_pro_changeover_M04 > 0, (CUR.mtr_summx_pro_changeover_M04 - PRE.mtr_summx_pro_changeover_M04)/PRE.mtr_summx_pro_changeover_M04, 0) AS trend
			FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master 
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd)) 
				SELECT MAS.mtr_mst_line_cd,
					   SUM(IFNULL(MX.mtr_summx_pro_changeover_M04_sec, 0)) AS mtr_summx_pro_changeover_M04
					FROM MAS 
					INNER JOIN vfa_mtr_sum_mainmax MX
						ON MAS.mtr_mst_work_date = MX.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = MX.mtr_mst_work_month
						AND MAS.mtr_mst_id = MX.mtr_mst_id
					GROUP BY MAS.mtr_mst_line_cd) CUR
                
                -- INNER JOIN VOI KE HOACH SAN XUAT
                INNER JOIN 
                
					(SELECT line_cd,
							SUM(TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime)) AS work_time
							FROM vfa_work_plan  
								WHERE work_date BETWEEN pd_from_date AND pd_to_date
								GROUP BY line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd
                
                -- LEFT JOIN VOI KHOANG THOI GIAN CAN SO SANH
                LEFT JOIN 
                
                (WITH MAS AS (SELECT * FROM vfa_mtr_sum_master 
										WHERE mtr_mst_work_date BETWEEN pd_pre_from_date AND pd_pre_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_pre_from_date) AND MONTH(pd_pre_to_date)
                                        AND (ps_pre_shift_cd = '' OR mtr_mst_shift_cd = ps_pre_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd)) 
				SELECT MAS.mtr_mst_line_cd,
					   SUM(IFNULL(MX.mtr_summx_pro_changeover_M04_sec, 0)) AS mtr_summx_pro_changeover_M04
					FROM MAS 
					INNER JOIN vfa_mtr_sum_mainmax MX
						ON MAS.mtr_mst_work_date = MX.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = MX.mtr_mst_work_month
						AND MAS.mtr_mst_id = MX.mtr_mst_id
					GROUP BY MAS.mtr_mst_line_cd) PRE
				
                    ON CUR.mtr_mst_line_cd = PRE.mtr_mst_line_cd
			
				ORDER BY CUR.mtr_summx_pro_changeover_M04 DESC;
		
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboardall_m05_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboardall_m05_oee`(
	IN ps_action_type varchar(20),
    IN pd_from_date date,
    IN pd_to_date date,
    IN ps_shift_cd varchar(20),

    IN pd_pre_from_date date,
    IN pd_pre_to_date date,
    IN ps_pre_shift_cd varchar(20),

    IN ps_line_cd varchar(20),
    IN ps_dept_cd varchar(20),
    IN ps_equip_cd varchar(20),
    IN ps_language_id varchar(10),

    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN


    CALL usp_auto_vfa_work_plan_get(
									now(),
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);


    IF ps_action_type = 'RPT01' THEN
		SELECT CUR.mtr_mst_equip_cd,
			   CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name,
			   CUR.mtr_mst_line_cd,
               PRE.mtr_sumer_repair_time AS mtr_pre_sumer_repair_time,
               CUR.mtr_sumer_repair_time,
               CUR.error_count,
               PL.work_time,
               IF(PL.work_time> 0, (CUR.mtr_sumer_repair_time/PL.work_time), 0) AS loss_per,
               IF(PRE.mtr_sumer_repair_time > 0, (CUR.mtr_sumer_repair_time - PRE.mtr_sumer_repair_time)/PRE.mtr_sumer_repair_time, 0) AS trend
			FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_equip_cd,
					   MAS.mtr_mst_line_cd,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd) CUR


                INNER JOIN

					(SELECT line_cd,
							SUM(TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime)) AS work_time
							FROM vfa_work_plan
								WHERE work_date BETWEEN pd_from_date AND pd_to_date
								GROUP BY line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd


                LEFT JOIN

                (WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_pre_from_date AND pd_pre_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_pre_from_date) AND MONTH(pd_pre_to_date)
                                        AND (ps_pre_shift_cd = '' OR mtr_mst_shift_cd = ps_pre_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_equip_cd,
					   MAS.mtr_mst_line_cd,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd) PRE

                    ON CUR.mtr_mst_line_cd = PRE.mtr_mst_line_cd
                    AND CUR.mtr_mst_equip_cd = PRE.mtr_mst_equip_cd

				INNER JOIN list_equipment EQ
					ON CUR.mtr_mst_equip_cd = EQ.equipment_id

				ORDER BY CUR.mtr_sumer_repair_time DESC;


    ELSEIF ps_action_type = 'RPT02' THEN
		SELECT
			   CUR.mtr_mst_line_cd,
               PRE.mtr_sumer_repair_time AS mtr_pre_sumer_repair_time,
               CUR.mtr_sumer_repair_time,
               CUR.error_count,
               PL.work_time,
               IF(PL.work_time> 0, (CUR.mtr_sumer_repair_time/PL.work_time), 0) AS loss_per,
               IF(PRE.mtr_sumer_repair_time > 0, (CUR.mtr_sumer_repair_time - PRE.mtr_sumer_repair_time)/PRE.mtr_sumer_repair_time, 0) AS trend
			FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_line_cd,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd) CUR


                INNER JOIN

					(SELECT line_cd,
							SUM(TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime)) AS work_time
							FROM vfa_work_plan
								WHERE work_date BETWEEN pd_from_date AND pd_to_date
								GROUP BY line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd


                LEFT JOIN

                (WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_pre_from_date AND pd_pre_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_pre_from_date) AND MONTH(pd_pre_to_date)
                                        AND (ps_pre_shift_cd = '' OR mtr_mst_shift_cd = ps_pre_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_line_cd,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd) PRE

                    ON CUR.mtr_mst_line_cd = PRE.mtr_mst_line_cd

				ORDER BY CUR.mtr_sumer_repair_time DESC;


    ELSEIF ps_action_type = 'RPT03' THEN
		SELECT CUR.mtr_mst_line_cd,
			   CUR.mtr_mst_equip_cd,
			   CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name,
               CUR.mtr_sumer_errcode,
               CASE ps_language_id WHEN 'vn' then LSTERR.error_name_vn
								 WHEN 'en' then  LSTERR.error_name_en
								 WHEN 'jp' then LSTERR.error_name_jp
								 WHEN 'cn' then LSTERR.error_name_cn
								 ELSE LSTERR.error_name_zz END AS error_name,
               PRE.mtr_sumer_repair_time AS mtr_pre_sumer_repair_time,
               CUR.mtr_sumer_repair_time,
               CUR.error_count,
               PL.work_time,
               IF(PL.work_time> 0, (CUR.mtr_sumer_repair_time/PL.work_time), 0) AS loss_per,
               IF(PRE.mtr_sumer_repair_time > 0, (CUR.mtr_sumer_repair_time - PRE.mtr_sumer_repair_time)/PRE.mtr_sumer_repair_time, 0) AS trend
			FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_line_cd,
					   MAS.mtr_mst_equip_cd,
					   ERR.mtr_sumer_errcode,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd, ERR.mtr_sumer_errcode) CUR


                INNER JOIN

					(SELECT line_cd,
							SUM(TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime)) AS work_time
							FROM vfa_work_plan
								WHERE work_date BETWEEN pd_from_date AND pd_to_date
								GROUP BY line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd


                LEFT JOIN list_equipmenterror LSTERR
					ON CUR.mtr_mst_equip_cd = LSTERR.equipment_id
                    AND CUR.mtr_sumer_errcode = LSTERR.error_cd


                LEFT JOIN

                (WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_pre_from_date AND pd_pre_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_pre_from_date) AND MONTH(pd_pre_to_date)
                                        AND (ps_pre_shift_cd = '' OR mtr_mst_shift_cd = ps_pre_shift_cd)
										AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_line_cd,
					   MAS.mtr_mst_equip_cd,
					    ERR.mtr_sumer_errcode,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE mtr_sumer_line_event_type_id IS NULL
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd, ERR.mtr_sumer_errcode) PRE

                    ON CUR.mtr_mst_line_cd = PRE.mtr_mst_line_cd
                    AND CUR.mtr_mst_equip_cd = PRE.mtr_mst_equip_cd
                    AND CUR.mtr_sumer_errcode = PRE.mtr_sumer_errcode
				INNER JOIN list_equipment EQ
						ON CUR.mtr_mst_equip_cd = EQ.equipment_id

				ORDER BY CUR.mtr_sumer_repair_time DESC;


    ELSEIF ps_action_type = 'EXP01' THEN
		WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date BETWEEN pd_from_date AND pd_to_date
										AND mtr_mst_work_month BETWEEN MONTH(pd_from_date) AND MONTH(pd_to_date)
                                        AND (ps_shift_cd = '' OR mtr_mst_shift_cd = ps_shift_cd)
                                        AND (ps_line_cd = '' OR mtr_mst_line_cd = ps_line_cd)
										AND (ps_equip_cd = '' OR mtr_mst_equip_cd = ps_equip_cd)
										AND (ps_dept_cd = '' OR mtr_mst_dept_cd = ps_dept_cd))
				SELECT MAS.mtr_mst_work_date AS WorkDate,
					   MAS.mtr_mst_shift_cd AS ShiftCD,
					   MAS.mtr_mst_line_cd AS LineCD,
					   MAS.mtr_mst_equip_cd AS EquipmentCD,
                       CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END AS EquipmentName,
					   ERR.mtr_sumer_errcode AS ErrorCD,
					   CASE ps_language_id WHEN 'vn' then LSTERR.error_name_vn
								 WHEN 'en' then  LSTERR.error_name_en
								 WHEN 'jp' then LSTERR.error_name_jp
								 WHEN 'cn' then LSTERR.error_name_cn
								 ELSE LSTERR.error_name_zz END AS ErrorName,
                       ERR.mtr_sumer_err_date AS FromDateTime,
                       ERR.mtr_sumer_err_date_end AS ToDateTime,
					   ERR.mtr_sumer_repair_time AS RepairTime
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					INNER JOIN list_equipment EQ
						ON MAS.mtr_mst_equip_cd = EQ.equipment_id
					LEFT JOIN list_equipmenterror LSTERR
						ON MAS.mtr_mst_equip_cd = LSTERR.equipment_id
						AND ERR.mtr_sumer_errcode = LSTERR.error_cd
					WHERE mtr_sumer_line_event_type_id IS NULL;
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboarddept_01_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboarddept_01_oee`(
    IN ps_dept_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay tinh trang may tinh so luong
  DECLARE pd_now timestamp(6);
  DECLARE pi_work_month tinyint unsigned;

  SET pd_now = NOW();
  SET pi_work_month = MONTH(pd_now);
 
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
  /*SET @pd_work_date = '2025-04-29';
  
  SELECT @pd_work_date;
  SET @ps_shift_cd = 'D';
  SET pi_work_month = 4;*/
  
  WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_dept_cd = ps_dept_cd
    ),
    eqm as (select * from list_equipment where is_calculate_qty = 1)
   SELECT MS.mtr_mst_line_cd, 
		   EQS.mtr_sts_begin_time,
		   COALESCE(LEAD(EQS.mtr_sts_begin_time) OVER (PARTITION BY EQS.mtr_mst_id ORDER BY EQS.mtr_sts_begin_time), NOW()) AS end_time,
           EQS.mtr_sts_equip_status
	FROM oee_master MS
		INNER JOIN eqm ON
			MS.mtr_mst_equip_cd = eqm.equipment_id
        INNER JOIN vfa_mtr_sum_main_equipstatus EQS
			ON MS.mtr_mst_work_date = EQS.mtr_mst_work_date
            AND MS.mtr_mst_work_month = EQS.mtr_mst_work_month
            AND MS.mtr_mst_id = EQS.mtr_mst_id
            ORDER BY MS.mtr_mst_line_cd, EQS.mtr_sts_begin_time ASC;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboarddept_02_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboarddept_02_oee`(
    IN ps_dept_cd varchar(30),
    IN ps_language_id varchar(10),

    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN

  DECLARE pd_now timestamp(6);
  DECLARE pd_from_spm_time datetime;
  DECLARE pd_to_spm_time datetime;
  DECLARE pi_work_month tinyint unsigned;
  DECLARE pd_work_date date;
  DECLARE ps_shift_cd varchar(10);

  SET pd_now = NOW();
  SET pi_work_month = MONTH(pd_now);
  SET pd_to_spm_time = DATE_FORMAT(pd_now, '%Y-%m-%d %H:%i:%s') - INTERVAL 1 MINUTE;
  SET pd_from_spm_time = pd_to_spm_time - INTERVAL 5 MINUTE;

  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									pd_work_date,
									ps_shift_cd,
									@pi_Out,
									@ps_Message);



  WITH oee_master_m as (
		SELECT MS.*
			FROM vfa_mtr_sum_master MS
						WHERE mtr_mst_work_date = pd_work_date
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = ps_shift_cd
							AND mtr_mst_dept_cd = ps_dept_cd
 ),

 urgent as (
 select mas.mtr_mst_line_cd, max(sm.mtr_summx_ng_spm_count) as mtr_summx_ng_spm_count, max(sm.mtr_summx_ng_err_count) as mtr_summx_ng_err_count
	from oee_master_m mas
    INNER JOIN vfa_mtr_sum_mainmax sm
				on mas.mtr_mst_work_date = sm.mtr_mst_work_date
                and mas.mtr_mst_work_month = sm.mtr_mst_work_month
				and mas.mtr_mst_id = sm.mtr_mst_id
		group by mas.mtr_mst_line_cd
 ),
  oee_master AS (
		SELECT MS.*
			FROM oee_master_m MS
				INNER JOIN (SELECT * FROM list_equipment WHERE is_calculate_qty = 1) EQ
					ON MS.mtr_mst_equip_cd = EQ.equipment_id
    ),
     oee_data AS (
		SELECT mas.mtr_mst_id, sm.mtr_summx_pro_qty, sm.mtr_summx_equip_status
		FROM oee_master mas
 			INNER JOIN vfa_mtr_sum_mainmax sm
				on mas.mtr_mst_work_date = sm.mtr_mst_work_date
                and mas.mtr_mst_work_month = sm.mtr_mst_work_month
				and mas.mtr_mst_id = sm.mtr_mst_id
	),
    smp_data AS (
		SELECT mas.mtr_mst_id, AVG(ifnull(spm.mtr_sumspm_smp, 0)) AS spm_value
			FROM oee_master mas
			INNER JOIN vfa_mtr_sum_main_spm spm
				ON mas.mtr_mst_work_date = spm.mtr_mst_work_date
                and mas.mtr_mst_work_month = spm.mtr_mst_work_month
                and mas.mtr_mst_id = spm.mtr_mst_id
            WHERE spm.mtr_mst_work_date = pd_work_date
            AND spm.mtr_mst_work_month = pi_work_month
            AND spm.mtr_sumspm_round_trans_date BETWEEN pd_from_spm_time AND pd_to_spm_time
            GROUP BY mas.mtr_mst_id
    ),

    WO_ALL AS (SELECT *
				FROM  oee_master MT
                INNER JOIN (SELECT * FROM vfa_mtr_map_wos
								WHERE wo_prod_date = pd_work_date
									AND wo_shift_cd = ps_shift_cd) WO
				ON MT.mtr_mst_line_cd = WO.wo_line_cd),

    WO_PEN AS (SELECT *
				FROM (
					SELECT A.*,
					ROW_NUMBER() OVER (PARTITION BY A.wo_line_cd ORDER BY A.wo_start_datetime DESC) AS row_num
					FROM WO_ALL A
					WHERE A.wo_register_status_id = 2) AS subquery
				WHERE row_num = 1),

   WO_FIN AS (SELECT wo_line_cd, SUM(wo_prod_qty) fin_qty
				FROM WO_ALL
                WHERE wo_register_status_id = 9
                GROUP BY wo_line_cd),

   ERR_EQM AS (SELECT MT.mtr_mst_line_cd, 2 AS erro_equip_status
					FROM oee_master_m MT
						INNER JOIN vfa_mtr_sum_mainmax MX
							ON MT.mtr_mst_work_date = MX.mtr_mst_work_date
                            AND MT.mtr_mst_work_month = MX.mtr_mst_work_month
                            AND MT.mtr_mst_id = MX.mtr_mst_id
						WHERE MX.mtr_summx_equip_status = 2
                        GROUP BY MT.mtr_mst_line_cd)
   SELECT MS.mtr_mst_line_cd,
		  MS.mtr_mst_dept_cd,
          IFNULL(WO_PEN.wo_part_cd, '') AS wo_part_cd,
          IFNULL(WO_PEN.wo_no, 'Empty') AS wo_no,
          CONCAT(IFNULL(WO_PEN.wo_lot_no, ''), IFNULL(WO_PEN.wo_lot_no_expand, '')) AS LotNo,
          IFNULL(oee_data.mtr_summx_pro_qty, 0) - IFNULL(WO_FIN.fin_qty, 0) AS PendingQty,
          IFNULL(smp_data.spm_value, 0) AS spm_value,

          IFNULL(ERR_EQM.erro_equip_status, IFNULL(oee_data.mtr_summx_equip_status, 0)) as equip_status,
          PL.from_work_datetime AS start_shift_time,
          PL.to_work_datetime AS end_shift_time,
          urgent.mtr_summx_ng_spm_count,
          urgent.mtr_summx_ng_err_count,
          case when PL.is_active = 0 or PL.line_event_type_id = 3 then 0 else 1 end as is_display_info
		FROM oee_master MS
			INNER JOIN oee_data
				ON MS.mtr_mst_id = oee_data.mtr_mst_id
		    LEFT JOIN smp_data
				ON MS.mtr_mst_id = smp_data.mtr_mst_id
			LEFT JOIN WO_PEN
				ON MS.mtr_mst_line_cd = WO_PEN.wo_line_cd
			LEFT JOIN WO_FIN
				ON MS.mtr_mst_line_cd = WO_FIN.wo_line_cd
			LEFT JOIN vfa_work_plan PL
				ON MS.mtr_mst_work_date = PL.work_date
                AND MS.mtr_mst_shift_cd = PL.shift_cd
                AND MS.mtr_mst_line_cd = PL.line_cd
			LEFT JOIN ERR_EQM
				ON MS.mtr_mst_line_cd = ERR_EQM.mtr_mst_line_cd
			LEFT JOIN urgent
				ON MS.mtr_mst_line_cd = urgent.mtr_mst_line_cd


		ORDER BY MS.mtr_mst_line_cd ASC;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboarddept_03_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboarddept_03_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay tinh trang may theo ke hoach san xuat cua tung may
  DECLARE pd_now datetime;
  DECLARE pd_from_work_datetime datetime;
  DECLARE pd_to_work_datetime datetime;
  DECLARE pi_work_month tinyint unsigned;
	
  SET pd_now = NOW();
  SET pi_work_month = MONTH(pd_now);
  
  /*if(ps_line_cd = 'A38') then
		set ps_line_cd = 'A37';
  end if;*/
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
  /*SET @pd_work_date = '2025-04-29';
  SET @ps_shift_cd = 'D';
  SET pi_work_month = 4;*/
                                    
 -- Thoi gian san xuat tieu chuan
  SELECT from_work_datetime, to_work_datetime
		INTO pd_from_work_datetime, pd_to_work_datetime
	FROM vfa_work_plan 
    WHERE work_date = @pd_work_date
    AND shift_cd = @ps_shift_cd
    AND line_cd = ps_line_cd;
    
  # Neu chua het gio san xuat, lay gio hien tai de xet
  IF pd_to_work_datetime > pd_now THEN
	SET pd_to_work_datetime = pd_now;
  END IF;

  WITH oee_master AS (
		SELECT m.* FROM vfa_mtr_sum_master m 
					INNER JOIN (select * 
                                    from list_equipment
                                    where is_calculate_qty = 1) eqm
					on m.mtr_mst_equip_cd = eqm.equipment_id
					WHERE mtr_mst_work_date = @pd_work_date 
						AND mtr_mst_work_month = pi_work_month
						AND mtr_mst_shift_cd = @ps_shift_cd
						AND mtr_mst_line_cd = ps_line_cd
    ),
   main_sts AS (
		SELECT  MS.mtr_mst_line_cd, 
			   EQS.mtr_sts_begin_time,
			   EQS.mtr_sts_equip_status,
               MS.mtr_mst_id
		FROM oee_master MS
			INNER JOIN vfa_mtr_sum_main_equipstatus EQS
				ON MS.mtr_mst_work_date = EQS.mtr_mst_work_date
				AND MS.mtr_mst_work_month = EQS.mtr_mst_work_month
				AND MS.mtr_mst_id = EQS.mtr_mst_id
		ORDER BY EQS.mtr_sts_begin_time ASC
   ),
   
   main_sts_plan AS (
		SELECT  mtr_mst_line_cd, 
			   mtr_sts_begin_time,
			   COALESCE(LEAD(mtr_sts_begin_time) OVER (PARTITION BY mtr_mst_id ORDER BY mtr_sts_begin_time), pd_to_work_datetime) AS end_time,
			   mtr_sts_equip_status
		FROM main_sts 
        WHERE mtr_sts_begin_time BETWEEN pd_from_work_datetime AND pd_to_work_datetime
   ),
   -- Lay trang thai truoc khi vao ca
   start_record_out_plan AS (
		SELECT  mtr_sts_equip_status as mtr_sts_equip_status
		FROM main_sts 
        WHERE mtr_sts_begin_time < pd_from_work_datetime
        ORDER BY mtr_sts_begin_time desc
        LIMIT 1
   ),
   -- Lay trang thai dau tien cua ca
   first_record_plan AS (
		SELECT mtr_sts_begin_time as mtr_sts_begin_time
        FROM main_sts_plan
    	LIMIT 1
   )
SELECT  LSTS.status_id,
		ifnull(SUM(ifnull(TIMESTAMPDIFF(SECOND, begin_time, end_time), 0)), 0) AS sum_seconds_time
	FROM
		list_equipmentstatustype LSTS
        LEFT JOIN
	  (SELECT   mtr_sts_begin_time as begin_time,
			   end_time,
			   mtr_sts_equip_status
		FROM main_sts_plan
		
		UNION ALL
		
	   SELECT pd_from_work_datetime AS begin_time, 
			(SELECT mtr_sts_begin_time FROM first_record_plan) AS end_time,
			(SELECT mtr_sts_equip_status FROM start_record_out_plan) AS mtr_sts_equip_status) A
		ON LSTS.status_id = A.mtr_sts_equip_status
		GROUP BY status_id
        ORDER BY status_id;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboarddept_03_oee_test` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboarddept_03_oee_test`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay tinh trang may theo ke hoach san xuat cua tung may
  DECLARE pd_now datetime;
  DECLARE pd_from_work_datetime datetime;
  DECLARE pd_to_work_datetime datetime;
  DECLARE pi_work_month tinyint unsigned;
	
  SET pd_now = NOW();
  SET pi_work_month = MONTH(pd_now);
  
  /*if(ps_line_cd = 'A38') then
		set ps_line_cd = 'A37';
  end if;*/
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
  /*SET @pd_work_date = '2025-04-29';
  SET @ps_shift_cd = 'D';
  SET pi_work_month = 4;*/
                                    
 -- Thoi gian san xuat tieu chuan
  SELECT from_work_datetime, to_work_datetime
		INTO pd_from_work_datetime, pd_to_work_datetime
	FROM vfa_work_plan 
    WHERE work_date = @pd_work_date
    AND shift_cd = @ps_shift_cd
    AND line_cd = ps_line_cd;
    
  # Neu chua het gio san xuat, lay gio hien tai de xet
  IF pd_to_work_datetime > pd_now THEN
	SET pd_to_work_datetime = pd_now;
  END IF;

  WITH oee_master AS (
		SELECT m.* FROM vfa_mtr_sum_master m 
					INNER JOIN (select * 
                                    from list_equipment
                                    where is_calculate_qty = 1) eqm
					on m.mtr_mst_equip_cd = eqm.equipment_id
					WHERE mtr_mst_work_date = @pd_work_date 
						AND mtr_mst_work_month = pi_work_month
						AND mtr_mst_shift_cd = @ps_shift_cd
						AND mtr_mst_line_cd = ps_line_cd
    ),
   main_sts AS (
		SELECT  MS.mtr_mst_line_cd, 
			   EQS.mtr_sts_begin_time,
			   EQS.mtr_sts_equip_status,
               MS.mtr_mst_id
		FROM oee_master MS
			INNER JOIN vfa_mtr_sum_main_equipstatus EQS
				ON MS.mtr_mst_work_date = EQS.mtr_mst_work_date
				AND MS.mtr_mst_work_month = EQS.mtr_mst_work_month
				AND MS.mtr_mst_id = EQS.mtr_mst_id
		ORDER BY EQS.mtr_sts_begin_time ASC
   ),
   
   main_sts_plan AS (
		SELECT  mtr_mst_line_cd, 
			   mtr_sts_begin_time,
			   COALESCE(LEAD(mtr_sts_begin_time) OVER (PARTITION BY mtr_mst_id ORDER BY mtr_sts_begin_time), pd_to_work_datetime) AS end_time,
			   mtr_sts_equip_status
		FROM main_sts 
        WHERE mtr_sts_begin_time BETWEEN pd_from_work_datetime AND pd_to_work_datetime
   ),
   -- Lay trang thai truoc khi vao ca
   start_record_out_plan AS (
		SELECT  mtr_sts_equip_status as mtr_sts_equip_status
		FROM main_sts 
        WHERE mtr_sts_begin_time < pd_from_work_datetime
        ORDER BY mtr_sts_begin_time desc
        LIMIT 1
   ),
   -- Lay trang thai dau tien cua ca
   first_record_plan AS (
		SELECT mtr_sts_begin_time as mtr_sts_begin_time
        FROM main_sts_plan
    	LIMIT 1
   )
   select * from main_sts_plan;
/*SELECT  LSTS.status_id,
		ifnull(SUM(ifnull(TIMESTAMPDIFF(SECOND, begin_time, end_time), 0)), 0) AS sum_seconds_time
	FROM
		list_equipmentstatustype LSTS
        LEFT JOIN
	  (SELECT   mtr_sts_begin_time as begin_time,
			   end_time,
			   mtr_sts_equip_status
		FROM main_sts_plan
		
		UNION ALL
		
	   SELECT pd_from_work_datetime AS begin_time, 
			(SELECT mtr_sts_begin_time FROM first_record_plan) AS end_time,
			(SELECT mtr_sts_equip_status FROM start_record_out_plan) AS mtr_sts_equip_status) A
		ON LSTS.status_id = A.mtr_sts_equip_status
		GROUP BY status_id
        ORDER BY status_id;*/
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_01_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_01_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
    -- Thu tuc lay du lieu san xuat tat ca cac may trong 1 line
    DECLARE pd_now timestamp(6);
    DECLARE pi_work_month int;
    DECLARE pd_from_spm_time datetime;
    DECLARE pd_to_spm_time datetime;
    DECLARE pi_m04_time_in_seconds int;
    
    SET pd_now = NOW();
    SET pd_to_spm_time = DATE_FORMAT(pd_now, '%Y-%m-%d %H:%i:%s') - INTERVAL 1 MINUTE;
    SET pd_from_spm_time = pd_to_spm_time - INTERVAL 5 MINUTE;
    
	CALL usp_auto_vfa_work_plan_get(
									pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
	
    SET pi_work_month = MONTH(@pd_work_date);
    
    /*select pd_from_spm_time, pd_to_spm_time;
    SELECT mtr_mst_id, SUM(mtr_sumspm_smp)/5 AS spm_value
			FROM vfa_mtr_sum_main_spm
            WHERE mtr_mst_work_date = @pd_work_date
            AND mtr_mst_work_month = 2
            AND mtr_sumspm_round_trans_date BETWEEN pd_from_spm_time AND pd_to_spm_time
            GROUP BY mtr_mst_id;*/
	
      -- Thoi gian doi hang
   select IFNULL(sum(IFNULL(TIMESTAMPDIFF(SECOND, wo_start_datetime, wo_prepare_datetime), 0)), 0)  INTO  pi_m04_time_in_seconds
					from vfa_mtr_map_wos
					where wo_prod_date = @pd_work_date
					and wo_shift_cd = @ps_shift_cd
                    and wo_line_cd = ps_line_cd
                    and wo_register_status_id != 0
                    and wo_prepare_datetime is not null;
    
	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
    ),
    oee_data AS (
		SELECT mas.mtr_mst_work_date, mas.mtr_mst_shift_cd, mas.mtr_mst_line_cd, mas.mtr_mst_equip_cd, mas.mtr_mst_standard_qty,
               mas.mtr_mst_id, mas.mtr_mst_start_qty,
			   sm.mtr_summx_online_time, sm.mtr_summx_errprocess_time - ifnull(mas.mtr_mst_start_error_time, 0) as mtr_summx_errprocess_time, sm.mtr_summx_pro_qty, sm.mtr_summx_error_count - ifnull(mas.mtr_mst_start_error_count, 0) as mtr_summx_error_count , sm.mtr_summx_trans_date,
               sm.mtr_summx_equip_status, sm.mtr_summx_reject_qty, sm.mtr_summx_prod_qty_lst, SM.mtr_summx_errcode,
			   ROW_NUMBER() OVER (PARTITION BY mas.mtr_mst_equip_cd ORDER BY sm.mtr_summx_trans_date DESC) AS SortNo
		FROM oee_master mas
 			INNER JOIN vfa_mtr_sum_mainmax sm
				on mas.mtr_mst_work_date = sm.mtr_mst_work_date
                and mas.mtr_mst_work_month = sm.mtr_mst_work_month
				and mas.mtr_mst_id = sm.mtr_mst_id
			/*WHERE  mas.mtr_mst_work_date = @pd_work_date
				AND mas.mtr_mst_work_month = pi_work_month
				AND mas.mtr_mst_shift_cd = @ps_shift_cd
				AND mas.mtr_mst_line_cd = ps_line_cd*/
	),
    smp_data AS (
		SELECT mas.mtr_mst_id, AVG(ifnull(spm.mtr_sumspm_smp, 0)) AS spm_value
			FROM oee_master mas
			INNER JOIN vfa_mtr_sum_main_spm spm
				ON mas.mtr_mst_work_date = spm.mtr_mst_work_date
                and mas.mtr_mst_work_month = spm.mtr_mst_work_month
                and mas.mtr_mst_id = spm.mtr_mst_id
            WHERE spm.mtr_mst_work_date = @pd_work_date
            AND spm.mtr_mst_work_month = pi_work_month
            AND spm.mtr_sumspm_round_trans_date BETWEEN pd_from_spm_time AND pd_to_spm_time
            GROUP BY mas.mtr_mst_id
    )
    ,
    plan AS (
		SELECT from_work_datetime, to_work_datetime, work_date, shift_cd, line_cd
			FROM vfa_work_plan
            WHERE work_date = @pd_work_date
            AND shift_cd = @ps_shift_cd
            AND line_cd = @ps_shift_cd
    )
	SELECT  oee_data.mtr_mst_work_date, -- 0
            oee_data.mtr_mst_shift_cd, -- 1
            oee_data.mtr_mst_line_cd, -- 2
            oee_data.mtr_mst_equip_cd, -- 3
            if(oee_data.mtr_mst_standard_qty is null, 0, oee_data.mtr_mst_standard_qty) as mtr_mst_standard_qty, -- 4
			oee_data.mtr_summx_online_time/60 as mtr_sum_online_time, -- 5
            oee_data.mtr_summx_errprocess_time/60 as mtr_sum_errprocess_time, -- 6
            oee_data.mtr_summx_pro_qty as mtr_sum_pro_qty, -- 7
            oee_data.mtr_summx_error_count as mtr_sum_error_count, -- 8 
			eq.is_calculate_a, -- 9
            
            eq.is_calculate_p, -- 10
            eq.is_calculate_q, -- 11
            -- if(pi_work_time is null, 0, pi_work_time) as work_time,
            TIMESTAMPDIFF(MINUTE, p.from_work_datetime, ifnull(pd_now, to_work_datetime)) AS work_time,
            oee_data.mtr_summx_trans_date as mtr_sum_trans_date, -- 13
            CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name, -- 14
                                 
			oee_data.mtr_summx_equip_status as mtr_sum_equip_status,
            eq.is_have_scrap,
            case when mtr_mst_equip_cd in ('4', '5', '6', '7') then 4 else 1 end equipment_quantity,
			oee_data.mtr_summx_reject_qty as mtr_sum_reject_qty,
			oee_data.mtr_summx_prod_qty_lst as mtr_sum_prod_qty_lst,
            eq.is_calculate_qty,
            if(smp_data.spm_value is null, 0, smp_data.spm_value) as spm_value,
            if(oee_data.mtr_mst_start_qty is null, 0, oee_data.mtr_mst_start_qty) as mtr_mst_start_qty,
            pi_m04_time_in_seconds as m04_time_in_seconds,
            -- ifnull(ERR.error_cd, '') as error_cd,
            ifnull(oee_data.mtr_summx_errcode, '') as error_cd,
            ifnull(CASE ps_language_id WHEN 'vn' then ERR.error_name_vn
								 WHEN 'en' then  ERR.error_name_en
								 WHEN 'jp' then ERR.error_name_jp
								 WHEN 'cn' then ERR.error_name_cn
								 ELSE ERR.error_name_zz END, '') as error_name
            -- 0 as mtr_mst_start_qty
    FROM
		oee_data
        INNER JOIN (select * from list_equipment where is_active = 1) eq
				ON oee_data.mtr_mst_equip_cd = eq.equipment_id
		LEFT JOIN smp_data
				ON oee_data.mtr_mst_id = smp_data.mtr_mst_id
		LEFT JOIN list_equipmenterror ERR
				ON oee_data.mtr_mst_equip_cd = ERR.equipment_id
                AND oee_data.mtr_summx_errcode = ERR.error_cd
		INNER JOIN plan p
				ON oee_data.mtr_mst_work_date = p.work_date
				AND oee_data.mtr_mst_shift_cd = p.shift_cd
				AND oee_data.mtr_mst_line_cd = p.line_cd
	WHERE
		SortNo = 1
	ORDER BY eq.sort_no;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_01_oee_ext1` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_01_oee_ext1`(
    IN pd_work_date date,
    IN ps_shift_cd varchar(30),
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),

    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN

    DECLARE pd_now timestamp(6);
    DECLARE pi_work_month int;
    DECLARE pd_from_spm_time datetime;
    DECLARE pd_to_spm_time datetime;
    DECLARE pi_m04_time_in_seconds int;
    DECLARE pi_isRealTime int;
    DECLARE pi_LastOEEValue float;
    DECLARE pi_LastAValue float;
    DECLARE pi_LastPValue float;
    DECLARE pi_LastQValue float;


    if pd_work_date is null then
		SET pd_now = NOW();

        CALL usp_auto_vfa_work_plan_get(
									pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);

        SET pd_work_date = @pd_work_date;
        SET ps_shift_cd = @ps_shift_cd;

		SET pd_to_spm_time = DATE_FORMAT(pd_now, '%Y-%m-%d %H:%i:%s') - INTERVAL 1 MINUTE;
		SET pd_from_spm_time = pd_to_spm_time - INTERVAL 5 MINUTE;

        SET pi_isRealTime = 1;
	else
		SET pi_isRealTime = 0;
	end if;

    SET pi_work_month = MONTH(pd_work_date);


    SELECT mtr_moee_oee_value, mtr_moee_a_value, mtr_moee_p_value, mtr_moee_q_value
				into pi_LastOEEValue, pi_LastAValue, pi_LastPValue, pi_LastQValue
				FROM (
					SELECT *,
						   ROW_NUMBER() OVER (
							 PARTITION BY mtr_moee_line_cd
							 ORDER BY mtr_moee_work_date DESC,
									  SH.sort_no DESC
						   ) rn
					FROM vfa_mtr_sum_main_oee_byshift OEE
                    INNER JOIN list_shift SH
						ON OEE.mtr_moee_shift_cd = SH.shift_id
					WHERE mtr_moee_work_date <= pd_work_date
					  AND mtr_moee_shift_cd <> ps_shift_cd
                      AND mtr_moee_line_cd = ps_line_cd) x
				WHERE rn = 1;


   select IFNULL(sum(IFNULL(TIMESTAMPDIFF(SECOND, wo_start_datetime, wo_prepare_datetime), 0)), 0)  INTO  pi_m04_time_in_seconds
					from vfa_mtr_map_wos
					where wo_prod_date = pd_work_date
					and wo_shift_cd = ps_shift_cd
                    and wo_line_cd = ps_line_cd
                    and wo_register_status_id != 0
                    and wo_prepare_datetime is not null;

	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master
						WHERE mtr_mst_work_date = pd_work_date
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
    ),
    oee_data AS (
		SELECT mas.mtr_mst_work_date, mas.mtr_mst_shift_cd, mas.mtr_mst_line_cd, mas.mtr_mst_equip_cd, mas.mtr_mst_standard_qty, mas.mtr_mst_design_qty,
               mas.mtr_mst_id, mas.mtr_mst_start_qty,
			   sm.mtr_summx_online_time, GREATEST(sm.mtr_summx_errprocess_time - ifnull(mas.mtr_mst_start_error_time, 0), 0) as mtr_summx_errprocess_time, sm.mtr_summx_pro_qty , GREATEST(sm.mtr_summx_error_count - ifnull(mas.mtr_mst_start_error_count, 0), 0) as mtr_summx_error_count, mtr_mst_start_error_count, sm.mtr_summx_trans_date,
               sm.mtr_summx_equip_status, sm.mtr_summx_reject_qty, sm.mtr_summx_prod_qty_lst, SM.mtr_summx_errcode, mtr_summx_serial_no, mtr_summx_pro_qty_uncombine,
               ln.winding_equip_qty, sm.mtr_summx_pro_5avgspm as spm_value,
               ln.a_standard_parameter, ln.p_standard_parameter, ln.q_standard_parameter, ln.prod_cap_qty, ln.limit_pause_per_hour
		FROM oee_master mas
 			INNER JOIN vfa_mtr_sum_mainmax sm
				on mas.mtr_mst_work_date = sm.mtr_mst_work_date
                and mas.mtr_mst_work_month = sm.mtr_mst_work_month
				and mas.mtr_mst_id = sm.mtr_mst_id
			inner join list_line ln
						on mas.mtr_mst_line_cd = ln.line_id
	),
    event_data AS (
		SELECT mas.mtr_mst_id,
				SUM(IFNULL(sbe.mtr_event_sum_error_count, 0)) AS mtr_event_sum_error_counts,
				SUM(IFNULL(sbe.mtr_event_sum_errprocess_time, 0)) AS mtr_event_sum_errprocess_times,
				GROUP_CONCAT(CONCAT(IFNULL(sbe.mtr_event_pro_qty_start, ''),',', IFNULL(sbe.mtr_event_pro_qty_end, ''))
					SEPARATOR ',') AS mtr_event_prod_qty_lst
		FROM oee_master mas
        INNER JOIN vfa_mtr_sum_main_byevent sbe
			ON mas.mtr_mst_work_date = sbe.mtr_mst_work_date
			AND mas.mtr_mst_work_month = sbe.mtr_mst_work_month
            AND mas.mtr_mst_id = sbe.mtr_mst_id
		WHERE sbe.mtr_mst_work_date = pd_work_date
			AND sbe.mtr_mst_work_month = pi_work_month
		GROUP BY mas.mtr_mst_id
    ),


    plan AS (
		SELECT from_work_datetime, to_work_datetime, work_date, shift_cd, line_cd
			FROM vfa_work_plan
            WHERE work_date = pd_work_date
            AND shift_cd = ps_shift_cd
            AND line_cd = ps_line_cd
    ),

    spec_err AS (
			SELECT my_err.mtr_mst_work_date,
					my_err.mtr_mst_shift_cd,
                    my_err.mtr_mst_line_cd,
					my_err.mtr_mst_equip_cd,
                    sum(if(my_err.mtr_sumer_errcode = 9999, my_err.err_time_sec, 0))/60 as  err_time_min,
                    count(1) as err_count
				FROM
					(SELECT oee.mtr_mst_work_date,
							oee.mtr_mst_shift_cd,
							oee.mtr_mst_line_cd,
							oee.mtr_mst_equip_cd,
                            TIMESTAMPDIFF(second, IF(err.mtr_sumer_err_date < plan.from_work_datetime, plan.from_work_datetime, err.mtr_sumer_err_date) , IF(err.mtr_sumer_err_date_end > plan.to_work_datetime, plan.to_work_datetime, err.mtr_sumer_err_date_end)) err_time_sec,
							err.mtr_sumer_errcode
                        FROM oee_master oee
							INNER JOIN vfa_mtr_sum_dataerror err
								ON oee.mtr_mst_work_date = err.mtr_mst_work_date
								AND oee.mtr_mst_work_month = err.mtr_mst_work_month
								AND oee.mtr_mst_id = err.mtr_mst_id
							INNER JOIN plan
								ON oee.mtr_mst_work_date = plan.work_date
								AND oee.mtr_mst_shift_cd = plan.shift_cd
								AND oee.mtr_mst_line_cd = plan.line_cd
							WHERE err.mtr_sumer_err_date < plan.to_work_datetime
								AND err.mtr_sumer_err_date_end > plan.from_work_datetime
                            AND err.mtr_sumer_line_event_type_id is null) my_err
					GROUP BY my_err.mtr_mst_work_date,
							 my_err.mtr_mst_shift_cd,
                             my_err.mtr_mst_line_cd,
							 my_err.mtr_mst_equip_cd
    )
	SELECT  oee_data.mtr_mst_id,
			oee_data.mtr_mst_work_date,
            oee_data.mtr_mst_shift_cd,
            oee_data.mtr_mst_line_cd,
            oee_data.mtr_mst_equip_cd,
            ifnull(oee_data.mtr_mst_standard_qty, 0) as mtr_mst_standard_qty,
            ifnull(oee_data.mtr_mst_design_qty, 0) as mtr_mst_design_qty,
			oee_data.mtr_summx_online_time/60 as mtr_sum_online_time,
            (oee_data.mtr_summx_errprocess_time - ifnull(event_data.mtr_event_sum_errprocess_times, 0))/60 as mtr_sum_errprocess_time,
            ifnull(spec_err.err_time_min, 0) as err_time_min_9999,
            oee_data.mtr_summx_pro_qty as mtr_sum_pro_qty,
            oee_data.mtr_summx_pro_qty_uncombine as mtr_sum_pro_qty_uncombine,

            CAST(oee_data.mtr_summx_error_count - ifnull(event_data.mtr_event_sum_error_counts, 0) as signed) as mtr_sum_error_count,
            oee_data.mtr_mst_start_error_count,
			eq.is_calculate_a,
            eq.is_calculate_p,
            eq.is_calculate_q,
            TIMESTAMPDIFF(MINUTE, p.from_work_datetime, ifnull(pd_now, to_work_datetime)) AS work_time,
            oee_data.mtr_summx_trans_date as mtr_sum_trans_date,
            CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name,
			oee_data.mtr_summx_equip_status as mtr_sum_equip_status,
            eq.is_have_scrap,

            cast(round(1/eq.standard_rate) as signed) as equipment_quantity,
			oee_data.mtr_summx_reject_qty as mtr_sum_reject_qty,
			oee_data.mtr_summx_prod_qty_lst as mtr_sum_prod_qty_lst,
            eq.is_calculate_qty,
            if(oee_data.spm_value is null, 0, oee_data.spm_value) as spm_value,
            if(oee_data.mtr_mst_start_qty is null, 0, oee_data.mtr_mst_start_qty) as mtr_mst_start_qty,
            pi_m04_time_in_seconds as m04_time_in_seconds,
            ifnull(oee_data.mtr_summx_errcode, '') as error_cd,
            ifnull(CASE ps_language_id WHEN 'vn' then ERR.error_name_vn
								 WHEN 'en' then  ERR.error_name_en
								 WHEN 'jp' then ERR.error_name_jp
								 WHEN 'cn' then ERR.error_name_cn
								 ELSE ERR.error_name_zz END, '') as error_name,

			oee_data.mtr_summx_serial_no,
            eq.is_winding_equip,

            ifnull(event_data.mtr_event_prod_qty_lst,'') as mtr_event_prod_qty_lst,
            pi_LastOEEValue AS Last_OEE_Value,
            pi_LastAValue AS LastAValue,
            pi_LastPValue AS LastPValue,
            pi_LastQValue AS LastQValue,
            (oee_data.a_standard_parameter * oee_data.p_standard_parameter * oee_data.q_standard_parameter)/10000 as standard_oee,
            oee_data.prod_cap_qty,
            oee_data.limit_pause_per_hour
    FROM
		oee_data
        INNER JOIN (select * from list_equipment where is_active = 1) eq
					ON oee_data.mtr_mst_equip_cd = eq.equipment_id
		LEFT JOIN event_data
				ON oee_data.mtr_mst_id = event_data.mtr_mst_id

		LEFT JOIN spec_err
				ON oee_data.mtr_mst_work_date = spec_err.mtr_mst_work_date
                AND oee_data.mtr_mst_shift_cd = spec_err.mtr_mst_shift_cd
                AND oee_data.mtr_mst_line_cd = spec_err.mtr_mst_line_cd
                AND oee_data.mtr_mst_equip_cd = spec_err.mtr_mst_equip_cd
		LEFT JOIN list_equipmenterror ERR
				ON oee_data.mtr_mst_equip_cd = ERR.equipment_id
                AND oee_data.mtr_summx_errcode = ERR.error_cd
		INNER JOIN plan p
				ON oee_data.mtr_mst_work_date = p.work_date
				AND oee_data.mtr_mst_shift_cd = p.shift_cd
				AND oee_data.mtr_mst_line_cd = p.line_cd
	ORDER BY eq.sort_no asc;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_01_oee_new` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_01_oee_new`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
   
    DECLARE pd_now timestamp(6);
    DECLARE pi_to_blocktime int unsigned;
    DECLARE pd_from_datetime timestamp(6);
    DECLARE pi_from_blocktime int unsigned;
    DECLARE pi_mtr_mst_id BIGINT unsigned;
    DECLARE pi_work_month int;
    
    SET pd_now = NOW();
    SET pd_from_datetime = date_sub(pd_now, interval 3 minute);
    
    CALL usp_auto_vfa_work_timeblock_get(
                                  pd_from_datetime,
                                  5,
								  @pd_strans_time_block,
								  @pi_Out,
								  @ps_Message);
                                  
	SET pi_from_blocktime = @pd_strans_time_block;
    
	CALL usp_auto_vfa_work_timeblock_get(
                                  pd_now,
                                  5,
								  @pd_strans_time_block,
								  @pi_Out,
								  @ps_Message);
    SET pi_to_blocktime = @pd_strans_time_block;       
    
     # SELECT pi_from_blocktime, pi_to_blocktime;
    
	-- Neu khong cung cap line thi se dua vao IP cua may dau line de lay ra line
	IF(ps_line_cd = '') THEN
		SELECT line_id into ps_line_cd
			FROM list_line
            WHERE ip_address = ps_ip_address;
    END IF;
                                    
	 CALL usp_auto_vfa_work_plan_get(
									pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
	
    SET pi_work_month = MONTH(@pd_work_date);
    
	-- Tinh thoi gian san xuat cho dien hien tai
    /* select @pd_start_shift_time;
	SET pi_work_time = TIMESTAMPDIFF(MINUTE, @pd_start_shift_time, pd_now);
    SET pi_work_time = IF(pi_work_time IS NULL, 0, pi_work_time); */

	WITH oee_data AS (
		SELECT mas.mtr_mst_work_date, mas.mtr_mst_shift_cd, mas.mtr_mst_line_cd, mas.mtr_mst_equip_cd, mas.mtr_mst_standard_qty,
			   mas.mtr_mst_init_start_time, mas.mtr_mst_init_end_time, mas.mtr_mst_real_start_time, mas.mtr_mst_real_end_time,
			   sm.mtr_summx_online_time, sm.mtr_summx_errprocess_time, sm.mtr_summx_pro_qty, sm.mtr_summx_error_count , sm.mtr_summx_trans_date,
               sm.mtr_summx_equip_status, sm.mtr_summx_reject_qty,
			   ROW_NUMBER() OVER (PARTITION BY mas.mtr_mst_equip_cd ORDER BY sm.mtr_summx_trans_date DESC) AS SortNo
		FROM vfa_mtr_sum_master mas
 			INNER JOIN vfa_mtr_sum_mainmax sm
				on mas.mtr_mst_work_date = sm.mtr_mst_work_date
                and mas.mtr_mst_work_month = sm.mtr_mst_work_month
				and mas.mtr_mst_id = sm.mtr_mst_id
			WHERE  mas.mtr_mst_work_date = @pd_work_date
				AND mas.mtr_mst_work_month = pi_work_month
				AND mas.mtr_mst_shift_cd = @ps_shift_cd
				AND mas.mtr_mst_line_cd = ps_line_cd
	)
	SELECT  oee_data.mtr_mst_work_date, -- 0
            oee_data.mtr_mst_shift_cd, -- 1
            oee_data.mtr_mst_line_cd, -- 2
            oee_data.mtr_mst_equip_cd, -- 3
            if(oee_data.mtr_mst_standard_qty is null, 0, oee_data.mtr_mst_standard_qty) as mtr_mst_standard_qty, -- 4
			oee_data.mtr_summx_online_time/60 as mtr_sum_online_time, -- 5
            oee_data.mtr_summx_errprocess_time/60 as mtr_sum_errprocess_time, -- 6
            oee_data.mtr_summx_pro_qty as mtr_sum_pro_qty, -- 7
            oee_data.mtr_summx_error_count as mtr_sum_error_count, -- 8 
			eq.is_calculate_a, -- 9
            
            eq.is_calculate_p, -- 10
            eq.is_calculate_q, -- 11
            -- if(pi_work_time is null, 0, pi_work_time) as work_time,
            TIMESTAMPDIFF(MINUTE, IF(mtr_mst_real_start_time IS NULL, mtr_mst_init_start_time, mtr_mst_real_start_time), pd_now) AS work_time, -- 12
            oee_data.mtr_summx_trans_date as mtr_sum_trans_date, -- 13
            CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE equipment_name_zz end as equipment_name, -- 14
                                 
			oee_data.mtr_summx_equip_status as mtr_sum_equip_status,
            eq.is_have_scrap,
            case when mtr_mst_equip_cd in ('4', '5', '6', '7') then 4 else 1 end equipment_quantity,
            mtr_summx_reject_qty as mtr_sum_reject_qty
    FROM
		oee_data
        INNER JOIN list_equipment eq
				ON oee_data.mtr_mst_equip_cd = eq.equipment_id
	WHERE
		SortNo = 1
	ORDER BY eq.sort_no;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_02_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_02_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu tri do
  DECLARE pd_now timestamp(6);
  DECLARE pi_work_month int;
  
  SET pd_now = NOW();
  SET pi_work_month = MONTH(@pd_work_date);
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
    )
	SELECT MEA.mtr_msdt_type_id, 
		MIN(MEA.mtr_msdt_min_val) as mtr_msdt_min_val, 
		MAX(MEA.mtr_msdt_max_val) as mtr_msdt_max_val, 
        AVG(MEA.mtr_msdt_real_val) AS mtr_msdt_real_val,
        MIN(MEA.mtr_msdt_real_val) AS mtr_msdt_real_min_val,
        MAX(MEA.mtr_msdt_real_val) AS mtr_msdt_real_max_val,
		CASE ps_language_id WHEN 'vn' then MST.meansure_name_vn
								 WHEN 'en' then  MST.meansure_name_en
								 WHEN 'jp' then MST.meansure_name_jp
								 WHEN 'cn' then MST.meansure_name_cn
								 ELSE MST.meansure_name_zz  END as meansure_name,
		meansure_unit,
        meansure_warning_limit,
        meansure_overhead_limit	
            
		FROM oee_master MAS
		INNER JOIN vfa_mtr_sum_measure MEA
			ON MAS.mtr_mst_work_date = MEA.mtr_mst_work_date
			AND MAS.mtr_mst_work_month = MEA.mtr_mst_work_month
			AND MAS.mtr_mst_id = MEA.mtr_mst_id
		LEFT JOIN list_meansuretype MST
			ON MEA.mtr_msdt_type_id = MST.meansure_id
		WHERE mtr_msdt_type_id IN (1,3,4)
		 GROUP BY MAS.mtr_mst_equip_cd, MEA.mtr_msdt_type_id;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_02_oee_ext1` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_02_oee_ext1`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu tri do
  DECLARE pd_now timestamp(6);
  DECLARE pi_work_month int;
  DECLARE ps_part_cd varchar(30);
  DECLARE ps_rtr_cd varchar(30);
  DECLARE v_line_type VARCHAR(10);
  DECLARE v_candidate_line_cd VARCHAR(20);
  
  SET pd_now = NOW();
  SET pi_work_month = MONTH(@pd_work_date);
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SET ps_part_cd = null;
    SET ps_rtr_cd = null;
    
	-- Lay thong tin line
	SELECT line_type INTO v_line_type FROM list_line
		WHERE line_id = ps_line_cd;
   
   -- Lay ma hang hien hanh
	SELECT wo_part_cd INTO ps_part_cd
		FROM vfa_mtr_map_wos
		WHERE wo_prod_date = @pd_work_date
		  AND wo_shift_cd = @ps_shift_cd
		  AND wo_line_cd = ps_line_cd
		  AND wo_register_status_id = 2
		ORDER BY wo_start_datetime DESC
		LIMIT 1;
	
    -- Lay ma hang RTR neu la line Motor
	IF v_line_type = 'M' THEN
		SET v_candidate_line_cd = CONCAT('R', SUBSTR(ps_line_cd, 2));
		
		SELECT wo_part_cd INTO ps_rtr_cd
			FROM vfa_mtr_map_wos
			WHERE wo_prod_date = @pd_work_date
			  AND wo_shift_cd = @ps_shift_cd
			  AND wo_line_cd = v_candidate_line_cd
			  AND wo_register_status_id = 2
			ORDER BY wo_start_datetime DESC
			LIMIT 1;
	END IF;

	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
    )
    SELECT LG.mtr_msdt_type_id,
		   LG.mtr_msdt_min_val,
           LG.mtr_msdt_max_val,
           LG.mtr_msdt_avg_val AS mtr_msdt_real_val,
           LG.mtr_msdt_r_min_val AS mtr_msdt_real_min_val,
           LG.mtr_msdt_r_max_val AS mtr_msdt_real_max_val,
           CASE ps_language_id WHEN 'vn' then MST.meansure_name_vn
								 WHEN 'en' then  MST.meansure_name_en
								 WHEN 'jp' then MST.meansure_name_jp
								 WHEN 'cn' then MST.meansure_name_cn
							 ELSE MST.meansure_name_zz  END as meansure_name,
			MST.meansure_unit,
			MST.meansure_warning_limit,
			MST.meansure_overhead_limit	
		FROM oee_master MAS 
        INNER JOIN vfa_mtr_sum_measure_spec_log LG
			ON MAS.mtr_mst_work_date = LG.mtr_mst_work_date
				AND MAS.mtr_mst_work_month = LG.mtr_mst_work_month
				AND MAS.mtr_mst_id = LG.mtr_mst_id
        LEFT JOIN list_meansuretype MST
			ON LG.mtr_msdt_type_id = MST.meansure_id
		WHERE LG.mtr_msdt_type_id IN (1, 2, 3, 4, 7 , 12, 13, 14, 15, 16) -- 5,8
        AND (LG.mtr_msdt_part_cd = ps_part_cd OR LG.mtr_msdt_rtr_cd = ps_rtr_cd)
        AND LG.mtr_msdt_prod_qty > 0
        ORDER BY MST.sort_no
		/*GROUP BY LG.mtr_msdt_type_id*/ ;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_03_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_03_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu thuc tich san xua theo wo
  
  DECLARE pd_now timestamp(6);
  DECLARE pi_work_month int;
  
  SET pd_now = NOW();
  SET pi_work_month = MONTH(@pd_work_date);
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	-- Du lieu WO dang san xuat
	WITH LineInfo AS (
		SELECT line_type
		FROM list_line
		WHERE line_id = ps_line_cd
	),
	PrimaryWO AS (
		SELECT *
		FROM vfa_mtr_map_wos
		WHERE wo_prod_date = @pd_work_date
		  AND wo_shift_cd = @ps_shift_cd
		  AND wo_line_cd = ps_line_cd
	),
	FallbackWO AS (
		SELECT *
		FROM vfa_mtr_map_wos
		WHERE wo_prod_date = @pd_work_date
		  AND wo_shift_cd = @ps_shift_cd
		  AND wo_line_cd = CONCAT('R', SUBSTR(ps_line_cd, 2))
		  AND EXISTS (SELECT 1 FROM LineInfo WHERE line_type = 'M')
		  AND NOT EXISTS (SELECT 1 FROM PrimaryWO)
	),
	WO AS (
		SELECT * FROM PrimaryWO
		UNION ALL
		SELECT * FROM FallbackWO
	)
	SELECT * FROM
		(SELECT wo_part_cd, wo_no, wo_plan_qty, wo_prod_qty, CONCAT(wo_lot_no, wo_lot_no_expand) as wo_lot_no, 1 AS row_type
			FROM WO
			WHERE (wo_register_status_id = 2 /*OR pd_now BETWEEN wo_start_datetime AND wo_end_datetime*/ )
			ORDER BY wo_start_datetime DESC LIMIT 1) FWO
        UNION
		SELECT '' as wo_part_cd, '' AS wo_no, 0 AS wo_plan_qty, IF(SUM(wo_prod_qty) IS NULL, 0, SUM(wo_prod_qty)) AS wo_prod_qty, '' AS wo_lot_no, 2 AS row_type
			FROM WO WHERE wo_register_status_id = 9;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_04_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_04_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu thong bao cho dashboard
  DECLARE pd_now timestamp(6);
  DECLARE pd_from_distime timestamp(6);
  DECLARE pi_work_month int;
  DECLARE ps_discon_msg varchar(3);
  DECLARE pi_is_error_service bit;
  SET pd_now = NOW();

  SET pd_from_distime = pd_now - INTERVAL 3 second;
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
   -- Du lieu mat ket noi
   SELECT distinct con.mtr_lost_equip_cd, CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE equipment_name_zz END as equipment_name
		FROM mfadb_data.vfa_mtr_dataconnection con
        INNER JOIN list_equipment eq
			ON con.mtr_lost_equip_cd = eq.equipment_id
        WHERE con.mtr_lost_work_date  = @pd_work_date
        AND con.mtr_lost_shift_cd = @ps_shift_cd
        AND con.mtr_lost_line_cd = ps_line_cd
        AND con.mtr_lost_trans_date BETWEEN pd_from_distime AND pd_now;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_05_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_05_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu thong bao cho dashboard
  DECLARE pd_now timestamp(6);
  DECLARE pi_collect_data tinyint;
  DECLARE pd_from_pro_time timestamp(6);
  DECLARE pd_from_work_datetime datetime;
  DECLARE pd_to_work_datetime datetime;
  DECLARE ps_shift_name varchar(50);
  DECLARE pi_line_status tinyint;
  DECLARE pi_current_line_event_type_id int;
  DECLARE pi_is_maintenance tinyint;
  DECLARE ps_event_message nvarchar(100);
  
  SET pd_now = NOW();
  SET pd_from_pro_time = pd_now - INTERVAL 3 MINUTE;	
    
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);

   /*CALL usp_auto_vfa_work_datatime_check(pd_now,
										'',
										@pi_Out,
										@ps_Message);*/
                                        
 -- Thoi gian hoat dong cua ca
  SELECT from_work_datetime, to_work_datetime INTO pd_from_work_datetime, pd_to_work_datetime
		FROM vfa_work_plan
		WHERE work_date = @pd_work_date
		AND line_cd = ps_line_cd
		AND shift_cd = @ps_shift_cd
		AND is_active = 1
        LIMIT 1;
 
 -- Kiem tra trong ca san xuat, co thu thap du lieu duoc hay khong
  SET pi_collect_data = 1;
  IF pd_from_work_datetime IS NOT NULL AND NOT EXISTS(SELECT 1 FROM vfa_mtr_sum_master 
					WHERE mtr_mst_work_date = @pd_work_date 
                    AND mtr_mst_work_month = MONTH(@pd_work_date) 
                    AND mtr_mst_shift_cd = @ps_shift_cd
                    AND mtr_mst_line_cd = ps_line_cd
                    AND mtr_mst_last_activity_date BETWEEN pd_from_pro_time AND pd_now) THEN
		SET pi_collect_data = 0;
  END IF;
  
  SELECT CASE ps_language_id WHEN 'vn' then shift_name_vn
								 WHEN 'en' then shift_name_en
								 WHEN 'jp' then shift_name_jp
								 WHEN 'cn' then shift_name_cn
								 ELSE shift_name_zz END INTO ps_shift_name
	FROM list_shift
    WHERE shift_id = @ps_shift_cd
    LIMIT 1;
    
    -- Neu chua co WO nao duoc khai bao: thong bao khoi dau cong viec chua hoan tat
	/*IF NOT EXISTS(SELECT 1 
						FROM vfa_mtr_map_wos 
						WHERE wo_prod_date = @pd_work_date
						AND wo_shift_cd = @ps_shift_cd
                        AND wo_line_cd = ps_line_cd
                        AND wo_start_datetime IS NOT NULL) THEN
		SET pi_line_status = 1;*/
        
	-- Kiem tra co su kien nao dang dien ra tai line khong
	SELECT vpe.line_event_type_id INTO pi_current_line_event_type_id
	FROM vfa_work_plan_event AS vpe
	WHERE vpe.plan_id = (
		SELECT vp.plan_id FROM vfa_work_plan AS vp
		WHERE vp.work_date = @pd_work_date
			AND vp.shift_cd  = @ps_shift_cd
			AND vp.line_cd   = ps_line_cd)
		AND vpe.from_datetime <= NOW()
		AND (vpe.to_datetime IS NULL OR vpe.to_datetime > NOW());
        
	-- TH thoi gian ngoai ca san xuat
	IF NOT EXISTS(SELECT 1
						FROM vfa_work_plan
                        WHERE work_date = @pd_work_date
                        AND shift_cd = @ps_shift_cd
                        AND  line_cd = ps_line_cd
                        AND CAST(pd_now AS DATETIME) BETWEEN from_work_datetime AND to_work_datetime
                        AND is_active = 1) THEN
		SET pi_line_status = 1;
        
	-- TH doi hang
    /*ELSEIF EXISTS(SELECT 1
						FROM vfa_mtr_map_wos 
						WHERE wo_prod_date = @pd_work_date
						AND wo_shift_cd = @ps_shift_cd
                        AND wo_line_cd = ps_line_cd
                        AND wo_start_datetime IS NOT NULL
                        AND wo_is_change_line_condition = 1
                        AND (wo_prepare_datetime IS NULL OR wo_prepare_datetime > CAST(pd_now AS DATETIME))) THEN*/
	ELSEIF pi_current_line_event_type_id IS NOT NULL THEN
		SET pi_line_status = 2;	
        
        SELECT CASE ps_language_id WHEN 'vn' then line_event_type_name_vn
								 WHEN 'en' then  line_event_type_name_en
								 WHEN 'jp' then line_event_type_name_jp
								 WHEN 'cn' then line_event_type_name_cn
								 ELSE line_event_type_name_zz END INTO ps_event_message
			FROM list_lineeventtype 
			WHERE line_event_type_id = pi_current_line_event_type_id; 
	ELSE
		SET pi_line_status = 9;
    END IF;
  
  /*SELECT GROUP_CONCAT(column_name SEPARATOR ', ') AS concatenated_string
		FROM ;*/
  
  SELECT is_maintenance INTO pi_is_maintenance
	FROM list_line
    WHERE line_id = ps_line_cd
    LIMIT 1;
  
  SELECT pi_collect_data AS is_collect_data, 
		 pd_from_work_datetime AS from_work_datetime, 
         pd_to_work_datetime AS to_work_datetime, 
         ps_shift_name AS shift_name,
         pi_line_status AS line_status,
         ps_event_message AS event_message,
         pi_is_maintenance AS is_maintenance,
         @pd_work_date as work_date,
         @ps_shift_cd as shift_cd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_06_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_06_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu tri do dien (10), ap suat (9)
  DECLARE pd_now timestamp(6);
  DECLARE pd_from_time timestamp(6);
  DECLARE pi_work_month int;
  
  SET pd_now = NOW();
  SET pi_work_month = MONTH(@pd_work_date);
  
  SET pd_now = pd_now;
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
    # Du lieu master                                
	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
    ),
    # Du lieu do
    meansure_data AS (
		SELECT * FROM 
			(SELECT MEA.*,
				ROW_NUMBER() OVER (PARTITION BY MAS.mtr_mst_equip_cd, MEA.mtr_msdt_type_id ORDER BY mtr_msdt_trans_date DESC) AS RN
				FROM oee_master MAS
				INNER JOIN vfa_mtr_sum_measure2 MEA
					ON MAS.mtr_mst_work_date = MEA.mtr_mst_work_date
					AND MAS.mtr_mst_work_month = MEA.mtr_mst_work_month
					AND MAS.mtr_mst_id = MEA.mtr_mst_id
				WHERE MEA.mtr_msdt_type_id IN (9, 10)) MS
            WHERE RN = 1
    )/*,
    # So luong motor
    max_qty AS (
		SELECT CAST(MAX.mtr_summx_pro_qty AS FLOAT) AS mtr_summx_pro_qty
		FROM oee_master MAS
        INNER JOIN vfa_mtr_sum_mainmax MAX
			ON MAS.mtr_mst_work_date = MAX.mtr_mst_work_date
			AND MAS.mtr_mst_work_month = MAX.mtr_mst_work_month
			AND MAS.mtr_mst_id = MAX.mtr_mst_id
        INNER JOIN (SELECT * FROM list_equipment WHERE is_calculate_qty = 1) EQ
			ON MAS.mtr_mst_equip_cd = EQ.equipment_id
		LIMIT 1
	)*/ 
	SELECT 
		MDT.mtr_msdt_type_id, 
        IF(MDT.mtr_msdt_prod_qty IS NULL, 0, MDT.mtr_msdt_real_val/MDT.mtr_msdt_prod_qty) AS mtr_msdt_real_val,
        MDT.mtr_msdt_real_val AS mtr_msdt_real_val_orin,
        MDT.mtr_msdt_prod_qty /*max_qty.mtr_summx_pro_qty*/ AS mtr_summx_pro_qty,
		CASE ps_language_id WHEN 'vn' then MST.meansure_name_vn
								 WHEN 'en' then  MST.meansure_name_en
								 WHEN 'jp' then MST.meansure_name_jp
								 WHEN 'cn' then MST.meansure_name_cn
								 ELSE MST.meansure_name_zz  END as meansure_name,
		MST.meansure_unit,
        MST.meansure_warning_limit,
        MST.meansure_overhead_limit,
        CASE 
			WHEN MDT.mtr_msdt_real_val/MDT.mtr_msdt_prod_qty < MST.meansure_warning_limit THEN 1
            WHEN MDT.mtr_msdt_real_val/MDT.mtr_msdt_prod_qty > MST.meansure_overhead_limit THEN 3
            ELSE 2 END AS meansure_status
		FROM meansure_data MDT
			INNER JOIN (SELECT * FROM list_meansuretype WHERE meansure_id IN (9, 10)) MST
				ON MDT.mtr_msdt_type_id = MST.meansure_id
		    /*INNER JOIN max_qty
				ON 1 = 1*/
        
        /*union all 
		SELECT 9, 70, CASE ps_language_id WHEN 'vn' then MST.meansure_name_vn
								 WHEN 'en' then  MST.meansure_name_en
								 WHEN 'jp' then MST.meansure_name_jp
								 WHEN 'cn' then MST.meansure_name_cn
								 ELSE MST.meansure_name_zz  END as meansure_name,
		MST.meansure_unit,
        MST.meansure_warning_limit,
        MST.meansure_overhead_limit,
        1 meansure_status
        FROM list_meansuretype MST WHERE meansure_id = 9
        
        union all 
        
        SELECT 10, 10, CASE ps_language_id WHEN 'vn' then MST.meansure_name_vn
								 WHEN 'en' then  MST.meansure_name_en
								 WHEN 'jp' then MST.meansure_name_jp
								 WHEN 'cn' then MST.meansure_name_cn
								 ELSE MST.meansure_name_zz  END as meansure_name,
		MST.meansure_unit,
        MST.meansure_warning_limit,
        MST.meansure_overhead_limit,
        1 meansure_status
        FROM list_meansuretype MST WHERE meansure_id = 10*/ ;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_07_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_07_oee`(
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay du lieu can cap lieu
  DECLARE pd_now timestamp(6);
  DECLARE pd_from_time timestamp(6);
  DECLARE pi_work_month int;
  -- DECLARE pi_containter_count int;
  
  SET pd_now = NOW();
  SET pi_work_month = MONTH(@pd_work_date);
  
  SET pd_now = pd_now;
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
    
    -- Lay thong tin 1 chuyen cap lieu bao nhieu thung
    /*SELECT system_config_value INTO pi_containter_count
		FROM list_systemconfig
        WHERE system_config_id = 'AMR_CONT_COUNT';*/
	
    # Du lieu master                                
	WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
						WHERE mtr_mst_work_date = @pd_work_date 
							AND mtr_mst_work_month = pi_work_month
							AND mtr_mst_shift_cd = @ps_shift_cd
							AND mtr_mst_line_cd = ps_line_cd
	),
    ATT AS (SELECT ATT.*
				FROM oee_master MT
                INNER JOIN vfa_mtr_map_wos_assembly_total ATT
					 ON MT.mtr_mst_work_date = ATT.mtr_mst_work_date
					 AND MT.mtr_mst_id = ATT.mtr_mst_id
                 WHERE ATT.is_active = 1)
	SELECT * FROM
		(SELECT  CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
									 WHEN 'en' then  eq.equipment_name_en
									 WHEN 'jp' then eq.equipment_name_jp
									 WHEN 'cn' then eq.equipment_name_cn
									 ELSE eq.equipment_name_zz END as equipment_name,
				 MT.mtr_mst_equip_cd,
				 MX.mtr_amr_request_type,
				 MX.mtr_mst_id,
				 MX.mtr_amr_position_cd,
				 MX.mtr_amr_priority_type,
				 ATT.part_code,
				 ATT.part_unit,
				 /*IF(ATT.total_request_container_qty - ATT.total_used_container_qty >= pi_containter_count, pi_containter_count, ATT.total_request_container_qty - ATT.total_used_container_qty) AS ContainerCount,*/
				 0 as ContainerCount,
                 eq.sort_no
            FROM oee_master MT
				INNER JOIN vfa_mtr_sum_amrmax MX
					ON MT.mtr_mst_work_date = MX.mtr_mst_work_date
					AND MT.mtr_mst_work_month = MX.mtr_mst_work_month
					AND MT.mtr_mst_id = MX.mtr_mst_id
				LEFT JOIN ATT
					 ON MX.mtr_mst_work_date = ATT.mtr_mst_work_date
					 AND MX.mtr_mst_id = ATT.mtr_mst_id
					 AND MX.mtr_amr_position_cd = ATT.index_no
				INNER JOIN list_equipment EQ
					ON MT.mtr_mst_equip_cd = EQ.equipment_id
				WHERE MX.mtr_amr_request_type  = 'I'
				AND MX.mtr_amr_value_type = 1
                AND mtr_amr_trans_date BETWEEN NOW() - INTERVAL 2 MINUTE AND NOW()
				
			UNION ALL
			
			SELECT  CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
									 WHEN 'en' then  eq.equipment_name_en
									 WHEN 'jp' then eq.equipment_name_jp
									 WHEN 'cn' then eq.equipment_name_cn
									 ELSE eq.equipment_name_zz END as equipment_name,
				 MT.mtr_mst_equip_cd,
				 MX.mtr_amr_request_type,
				 MX.mtr_mst_id,
				 MX.mtr_amr_position_cd,
				 MX.mtr_amr_priority_type,
				 '' AS part_code,
				 '' AS part_unit,
				 0 AS ContainerCount,
                 eq.sort_no
			FROM oee_master MT
				INNER JOIN vfa_mtr_sum_amrmax MX
					ON MT.mtr_mst_work_date = MX.mtr_mst_work_date
					AND MT.mtr_mst_work_month = MX.mtr_mst_work_month
					AND MT.mtr_mst_id = MX.mtr_mst_id
				INNER JOIN list_equipment EQ
					ON MT.mtr_mst_equip_cd = EQ.equipment_id
				WHERE MX.mtr_amr_request_type  = 'O'
				AND MX.mtr_amr_value_type = 1
                AND mtr_amr_trans_date BETWEEN NOW() - INTERVAL 2 MINUTE AND NOW()
				) LIST
            ORDER BY sort_no;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_08_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_08_oee`(
    IN ps_action_type varchar(10),
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
	IN pd_work_date date,
    IN ps_shift_cd varchar(20),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	DECLARE pd_now timestamp(6);
    DECLARE ps_tl_name varchar(100);
	DECLARE ps_ll_name varchar(100);
    DECLARE ps_eng_name varchar(100); 

	SET pd_now = NOW();
    
	CALL usp_auto_vfa_work_plan_get(pd_now,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
    
    IF ps_action_type = 'LST_EMP' THEN        
        SELECT CASE ps_language_id WHEN 'vn' then group_name_vn
								 WHEN 'en' then  group_name_en
								 WHEN 'jp' then group_name_jp
								 WHEN 'cn' then group_name_cn
								 ELSE group_name_zz END 
				into ps_tl_name
			FROM main_groupinfo
            WHERE group_info_id = '01';

		SELECT CASE ps_language_id WHEN 'vn' then group_name_vn
								 WHEN 'en' then  group_name_en
								 WHEN 'jp' then group_name_jp
								 WHEN 'cn' then group_name_cn
								 ELSE group_name_zz END 
				into ps_ll_name
			FROM main_groupinfo
            WHERE group_info_id = '02';

		SELECT CASE ps_language_id WHEN 'vn' then group_name_vn
								 WHEN 'en' then  group_name_en
								 WHEN 'jp' then group_name_jp
								 WHEN 'cn' then group_name_cn
								 ELSE group_name_zz END  
				into ps_eng_name
			FROM main_groupinfo
            WHERE group_info_id = '04';
        
        WITH usm AS (SELECT * FROM main_customuser WHERE is_have_picture = 1)
		SELECT pl.tl_emp, 
				pl.ll_emp, 
				pl.eng_emp, 
                
                ps_tl_name as tl_name,
                ps_ll_name as ll_name, 
                ps_eng_name as eng_name,
                
				usm1.employee_code as tl_emp_code,
				usm2.employee_code as ll_emp_code,
                usm4.employee_code as eng_emp_code
                
			FROM vfa_work_plan pl
            LEFT JOIN usm usm1
				on pl.tl_emp_userid = CAST(usm1.id as char)
			LEFT JOIN usm usm2
				on pl.ll_emp_userid = CAST(usm2.id as char)
			LEFT JOIN usm usm4
                on pl.eng_emp_userid = CAST(usm4.id as char)
            WHERE pl.work_date = pd_work_date
            AND pl.shift_cd = ps_shift_cd
            AND pl.line_cd = ps_line_cd;
            
	ELSEIF ps_action_type = 'LST_WO' THEN
		IF EXISTS (
			SELECT 1
			FROM vfa_mtr_map_wos WO
			WHERE ((WO.wo_prod_date = pd_work_date AND WO.wo_shift_cd = ps_shift_cd)
				   OR WO.wo_prod_date >= pd_work_date)
			  AND WO.wo_line_cd = ps_line_cd
			  AND WO.wo_start_plan_datetime IS NOT NULL
			  AND WO.wo_register_status_id IN (1,2)
		) THEN
			SELECT WO.wo_part_cd,
				   WO.wo_start_plan_datetime,
				   WO.wo_end_plan_datetime,
				   WO.wo_plan_qty,
				   WO.wo_register_status_id,
				   CASE ps_language_id
						WHEN 'vn' THEN LST.label_name_vn
						WHEN 'en' THEN LST.label_name_en
						WHEN 'jp' THEN LST.label_name_jp
						WHEN 'cn' THEN LST.label_name_cn
						ELSE LST.label_name_zz
				   END AS wo_register_status_name,
				   WO.wo_no,
                   'MTR' AS wo_process_code
			FROM vfa_mtr_map_wos WO
			INNER JOIN list_labelsetting LST
				ON WO.wo_register_status_id = LST.option_value
				AND LST.label_group_type_id = 'OPT007'
			WHERE ((WO.wo_prod_date = pd_work_date AND WO.wo_shift_cd = ps_shift_cd)
				   OR WO.wo_prod_date >= pd_work_date)
			  AND WO.wo_line_cd = ps_line_cd
			  AND WO.wo_start_plan_datetime IS NOT NULL
			  AND WO.wo_register_status_id IN (1,2)
			ORDER BY WO.wo_prod_date,
					 WO.wo_register_status_id DESC,
					 WO.wo_start_plan_datetime
			LIMIT 3;
		ELSEIF EXISTS (
			SELECT 1
			FROM list_line LL
			WHERE LL.line_id = ps_line_cd
			  AND LL.line_type = 'M'
		) THEN
			SELECT WO.wo_part_cd,
				   WO.wo_start_plan_datetime,
				   WO.wo_end_plan_datetime,
				   WO.wo_plan_qty,
				   WO.wo_register_status_id,
				   CASE ps_language_id
						WHEN 'vn' THEN LST.label_name_vn
						WHEN 'en' THEN LST.label_name_en
						WHEN 'jp' THEN LST.label_name_jp
						WHEN 'cn' THEN LST.label_name_cn
						ELSE LST.label_name_zz
				   END AS wo_register_status_name,
				   WO.wo_no,
                   'RTR' AS wo_process_code
			FROM vfa_mtr_map_wos WO
			INNER JOIN list_labelsetting LST
				ON WO.wo_register_status_id = LST.option_value
				AND LST.label_group_type_id = 'OPT007'
			WHERE ((WO.wo_prod_date = pd_work_date AND WO.wo_shift_cd = ps_shift_cd)
				   OR WO.wo_prod_date >= pd_work_date)
			  AND WO.wo_line_cd = CONCAT('R', SUBSTR(ps_line_cd, 2))
			  AND WO.wo_start_plan_datetime IS NOT NULL
			  AND WO.wo_register_status_id IN (1,2)
			ORDER BY WO.wo_prod_date,
					 WO.wo_register_status_id DESC,
					 WO.wo_start_plan_datetime
			LIMIT 3;
		END IF;
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_09_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_09_oee`(
	IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    IN pd_work_date date,
    IN ps_shift_cd varchar(20),

    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN


  DECLARE pi_month int;

  SET pi_month = MONTH(pd_work_date);

  SELECT CUR.mtr_mst_line_cd,
		  CUR.mtr_mst_equip_cd,
		  ifnull(CASE ps_language_id WHEN 'vn' then eq.equipment_name_vn
								 WHEN 'en' then  eq.equipment_name_en
								 WHEN 'jp' then eq.equipment_name_jp
								 WHEN 'cn' then eq.equipment_name_cn
								 ELSE eq.equipment_name_zz END, '') AS equipment_name,
		  CUR.mtr_sumer_errcode,
		  ifnull(CASE ps_language_id WHEN 'vn' then LSTERR.error_name_vn
								 WHEN 'en' then  LSTERR.error_name_en
								 WHEN 'jp' then LSTERR.error_name_jp
								 WHEN 'cn' then LSTERR.error_name_cn
								 ELSE LSTERR.error_name_zz END, '') AS error_name,
		  CUR.error_count
		FROM
				(WITH MAS AS (SELECT * FROM vfa_mtr_sum_master
										WHERE mtr_mst_work_date = pd_work_date
										AND mtr_mst_work_month = pi_month
                                        AND mtr_mst_shift_cd = ps_shift_cd
                                        AND mtr_mst_line_cd = ps_line_cd
									)
				SELECT MAS.mtr_mst_line_cd,
					   MAS.mtr_mst_equip_cd,
					   ERR.mtr_sumer_errcode,
					   SUM(IFNULL(ERR.mtr_sumer_repair_time, 0)) AS mtr_sumer_repair_time,
					   COUNT(1) AS error_count
					FROM MAS
					INNER JOIN vfa_mtr_sum_dataerror ERR
						ON MAS.mtr_mst_work_date = ERR.mtr_mst_work_date
						AND MAS.mtr_mst_work_month = ERR.mtr_mst_work_month
						AND MAS.mtr_mst_id = ERR.mtr_mst_id
					WHERE ERR.mtr_sumer_line_event_type_id IS NULL
                    AND ERR.mtr_sumer_errcode != 9999
					GROUP BY MAS.mtr_mst_line_cd, MAS.mtr_mst_equip_cd, ERR.mtr_sumer_errcode
                    ORDER BY error_count DESC
                    LIMIT 10) CUR


                INNER JOIN (SELECT line_cd,
							TIMESTAMPDIFF(MINUTE, from_work_datetime, to_work_datetime) AS work_time
							FROM vfa_work_plan
								WHERE work_date = pd_work_date
                                AND shift_cd = ps_shift_cd
                                AND line_cd = ps_line_cd) PL
					ON CUR.mtr_mst_line_cd = PL.line_cd


                LEFT JOIN list_equipmenterror LSTERR
					ON CUR.mtr_mst_equip_cd = LSTERR.equipment_id
                    AND CUR.mtr_sumer_errcode = LSTERR.error_cd

				INNER JOIN list_equipment EQ
						ON CUR.mtr_mst_equip_cd = EQ.equipment_id
                ORDER BY CUR.error_count DESC;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_maindashboard_10_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb3 */ ;
/*!50003 SET character_set_results = utf8mb3 */ ;
/*!50003 SET collation_connection  = utf8mb3_general_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_maindashboard_10_oee`(
	IN ps_action_type varchar(10),
    IN ps_line_cd varchar(30),
    IN ps_language_id varchar(10),
    IN pd_work_date date,
    IN ps_shift_cd varchar(20),

    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN

	IF ps_action_type = 'GET_ERRD' THEN
		SELECT limit_pause_per_hour INTO pi_Out
			FROM list_line
            WHERE line_id = ps_line_cd;

		 WITH MT AS (SELECT * FROM vfa_mtr_sum_master
								WHERE mtr_mst_work_date = pd_work_date
								AND mtr_mst_work_month = month(pd_work_date)
                                AND mtr_mst_shift_cd = ps_shift_cd
                                AND mtr_mst_line_cd = ps_line_cd),
		TL AS (SELECT *, if(is_next_date = 0, TIMESTAMP(pd_work_date, time_line), TIMESTAMP(DATE_ADD(pd_work_date, INTERVAL 1 DAY), time_line)) as datetime_line
					FROM list_dashboardtimelinesetting
					WHERE shift_id = ps_shift_cd
					ORDER BY sort_no),
		LST_ERR AS (SELECT
				e.mtr_mst_work_date,
				e.mtr_mst_id,
				e.mtr_sumer_err_date,

				MAKETIME(e.mtr_sumer_hh, e.mtr_sumer_mm, e.mtr_sumer_ss) AS t,
				CAST(e.mtr_sumer_err_date AS DATE) AS slot_date,

				CAST(CASE
					WHEN e.mtr_sumer_mm >= 30 THEN
						TIME_FORMAT(CONCAT(LPAD(e.mtr_sumer_hh, 2, '0'), ':30:00'), '%H:%i:%s')
					ELSE
						TIME_FORMAT(CONCAT(LPAD((e.mtr_sumer_hh + 23) % 24, 2, '0'), ':30:00'), '%H:%i:%s')
				END AS TIME(6)) AS slot_time,
				e.mtr_sumer_repair_time,
                MT.mtr_mst_line_cd
			FROM MT
				INNER JOIN vfa_mtr_sum_dataerror e
					ON MT.mtr_mst_work_date = e.mtr_mst_work_date
					AND MT.mtr_mst_work_month = e.mtr_mst_work_month
					AND MT.mtr_mst_id = e.mtr_mst_id
			WHERE mtr_sumer_line_event_type_id IS NULL)

			SELECT TL.datetime_line, if(datetime_line <= now(), 1, 0) as is_past_time, TL.time_line, IFNULL(ELST.err_count, 0) AS err_count, IF(err_count>0,ROUND(IFNULL(ELST.repair_time_by_min, 0)/err_count,0), 0) AS repair_time_by_min, pi_Out AS limit_pause_per_hour
				FROM TL
					LEFT JOIN (SELECT max(mtr_mst_line_cd) as mtr_mst_line_cd, slot_time, slot_date, COUNT(slot_time) as err_count, sum(mtr_sumer_repair_time)/60 as repair_time_by_min
								FROM LST_ERR
								GROUP BY slot_date, slot_time) ELST
				ON TL.time_line = ELST.slot_time
				ORDER BY TL.sort_no;


	ELSEIF ps_action_type = 'GET_RJ' THEN
         WITH MT AS (SELECT * FROM vfa_mtr_sum_master
								WHERE mtr_mst_work_date = pd_work_date
								AND mtr_mst_work_month = month(pd_work_date)
                                AND mtr_mst_shift_cd = ps_shift_cd
                                AND mtr_mst_line_cd = ps_line_cd),
		 MTS AS (SELECT MT.*, LIN.limit_pause_per_hour,
						CASE ps_language_id WHEN 'vn' then EQ.equipment_name_vn
								 WHEN 'en' then  EQ.equipment_name_en
								 WHEN 'jp' then EQ.equipment_name_jp
								 WHEN 'cn' then EQ.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name
						FROM MT
							INNER JOIN list_equipment EQ
									ON MT.mtr_mst_equip_cd = EQ.equipment_id
							INNER JOIN list_line LIN
									ON MT.mtr_mst_line_cd = LIN.line_id)
         SELECT MAX(MTS.equipment_name) AS equipment_name,
				MAX(ifnull(MX.mtr_summx_reject_qty, 0)) AS reject_qty,
                MAX(MTS.limit_pause_per_hour) AS limit_pause_per_hour,
                MAX(MX.mtr_summx_equip_status) AS mtr_summx_equip_status,
                MAX(IF(mtr_summx_pro_qty>0, round((MX.mtr_summx_reject_qty/mtr_summx_pro_qty)*100, 1), 0)) AS reject_rate
			FROM MTS
            INNER JOIN list_equipment EQ
				ON MTS.mtr_mst_equip_cd = EQ.equipment_id
            INNER JOIN vfa_mtr_sum_mainmax MX
				ON MTS.mtr_mst_work_date = MX.mtr_mst_work_date
                AND MTS.mtr_mst_work_month = MX.mtr_mst_work_month
                AND MTS.mtr_mst_id = MX.mtr_mst_id
			WHERE IFNULL(MX.mtr_summx_reject_qty, 0) != 0
				GROUP BY MTS.mtr_mst_id
                ORDER BY reject_qty desc
                LIMIT 10;

    ELSEIF ps_action_type = 'GET_SPM' THEN
		 WITH MT AS (SELECT * FROM vfa_mtr_sum_master
								WHERE mtr_mst_work_date = pd_work_date
								AND mtr_mst_work_month = month(pd_work_date)
                                AND mtr_mst_shift_cd = ps_shift_cd
                                AND mtr_mst_line_cd = ps_line_cd),
		 MTS AS (SELECT MT.*,
						CASE ps_language_id WHEN 'vn' then EQ.equipment_name_vn
								 WHEN 'en' then  EQ.equipment_name_en
								 WHEN 'jp' then EQ.equipment_name_jp
								 WHEN 'cn' then EQ.equipment_name_cn
								 ELSE eq.equipment_name_zz END as equipment_name
						FROM MT
							INNER JOIN list_equipment EQ
									ON MT.mtr_mst_equip_cd = EQ.equipment_id
						),
		equipq as (select lspec.line_id, eq.equipment_id, lspec.equipment_qty, if(lspec.equipment_qty>1, 1, 0) as is_sepcial_type
									from  list_equipmentgroup eg
										inner join list_linespecification lspec
                                        on eg.equipment_group_id = lspec.equipmentgroup_id
                                        inner join list_equipment eq
                                        on eg.equipment_group_id = eq.equipmentgroup_id
									where  lspec.line_id = ps_line_cd
                                    and eg.is_active = 1)
         SELECT MAX(MTS.equipment_name) AS equipment_name,
				MAX(MX.mtr_summx_pro_5avgspm)*MAX(equipq.equipment_qty) AS process_spm_value,
                round(MAX(MX.mtr_summx_pro_5avgspm), 1) AS spm_value, max(is_sepcial_type) as is_sepcial_type,
			    MAX(MX.mtr_summx_equip_status) AS mtr_summx_equip_status
			FROM MTS
            INNER JOIN list_equipment EQ
				ON MTS.mtr_mst_equip_cd = EQ.equipment_id
            INNER JOIN vfa_mtr_sum_mainmax MX
				ON MTS.mtr_mst_work_date = MX.mtr_mst_work_date
                AND MTS.mtr_mst_work_month = MX.mtr_mst_work_month
                AND MTS.mtr_mst_id = MX.mtr_mst_id
			INNER JOIN equipq
						on MTS.mtr_mst_line_cd = equipq.line_id
                        and MTS.mtr_mst_equip_cd = equipq.equipment_id
				GROUP BY MTS.mtr_mst_id
                ORDER BY process_spm_value ASC
                LIMIT 10;
    END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsblive_vfa_mtr_rpt_all_01_oee` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsblive_vfa_mtr_rpt_all_01_oee`(
    IN ps_language_id varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
  -- Thu tuc lay tinh trang may theo ke hoach san xuat cua tung may
  DECLARE pd_now datetime;
  DECLARE pi_work_month tinyint unsigned;
	
  SET pd_now = NOW();
  SET pi_work_month = MONTH(pd_now);
  
  CALL usp_auto_vfa_work_plan_get(pd_now,
									ps_line_cd,
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
  /*WITH oee_master AS (
		SELECT * FROM vfa_mtr_sum_master 
					WHERE mtr_mst_work_date = @pd_work_date 
						AND mtr_mst_work_month = pi_work_month
						AND mtr_mst_shift_cd = @ps_shift_cd
						AND mtr_mst_line_cd = ps_line_cd),
  WITH*/
         
   
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_activeline_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_activeline_get`(
	IN ps_line_cd varchar(20),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/27
        Description: Lay thong tin cac line active
        Change logs:
    */
    DECLARE pd_now datetime;
    
    SET pd_now = NOW();
    CALL usp_auto_vfa_work_plan_get(
								pd_now,
								'',
								@pd_work_date,
								@ps_shift_cd,
								@pi_Out,
								@ps_Message);
    
    IF ps_line_cd is null then
		SELECT act_line.line_cd, lstl.ip_address, lstl.is_request_amr
			FROM 
		(SELECT mtr_mst_line_cd AS line_cd
			FROM vfa_mtr_sum_master m
			WHERE mtr_mst_work_date = @pd_work_date
			AND  mtr_mst_work_month = MONTH(@pd_work_date)
			GROUP BY mtr_mst_line_cd) act_line
		LEFT JOIN list_line lstl
			ON act_line.line_cd = lstl.line_id;
	ELSE 
		SELECT line_id AS line_cd, ip_address
			FROM list_line
            WHERE line_id = ps_line_cd;
	END IF;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_activeline_getbydept` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_activeline_getbydept`(
	IN ps_dept_cd varchar(20),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/27
        Description: Lay thong tin cac line active cho he thong cap lieu tu dong amr
        Change logs:
    */
    DECLARE pd_now datetime;
    
    SET pd_now = NOW();
    CALL usp_auto_vfa_work_plan_get(
								pd_now,
								'',
								@pd_work_date,
								@ps_shift_cd,
								@pi_Out,
								@ps_Message);
    
	SELECT act_line.line_cd, lstl.ip_address, lstl.is_request_amr
		FROM 
	(SELECT mtr_mst_line_cd AS line_cd
		FROM vfa_mtr_sum_master m
		WHERE mtr_mst_work_date = @pd_work_date
		AND  mtr_mst_work_month = MONTH(@pd_work_date)
		GROUP BY mtr_mst_line_cd) act_line
	INNER JOIN (SELECT * FROM list_line WHERE department_id = ps_dept_cd and is_request_amr = 1) lstl
		ON act_line.line_cd = lstl.line_id
	INNER JOIN (SELECT * FROM vfa_work_plan 
						WHERE work_date = @pd_work_date AND shift_cd = @ps_shift_cd 
                        AND pd_now BETWEEN from_work_datetime AND to_work_datetime) PL #Chi lay line con trong gio lam viec
		ON act_line.line_cd = PL.line_cd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_activeplan_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_activeplan_get`(
    IN ps_line_cd VARCHAR(20),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/27
        Description: Lay thong tin cac line active
        Change logs:
    */
    DECLARE pd_now datetime;
    
    SET pd_now = NOW();
    CALL usp_auto_vfa_work_plan_get(
								pd_now,
								'',
								@pd_work_date,
								@ps_shift_cd,
								@pi_Out,
								@ps_Message);
    
    SELECT plan_id, work_date, shift_cd, line_cd, from_work_datetime, to_work_datetime
		FROM vfa_work_plan
        WHERE work_date = @pd_work_date
        AND  shift_cd = @ps_shift_cd
        AND line_cd = ps_line_cd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_map_bom_upload` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_map_bom_upload`(
)
BEGIN
    -- Step 1: Create temporary table
    CREATE TEMPORARY TABLE temp_mtr_map_bom (
        parent_part_code VARCHAR(30) NOT NULL,
        child_part_code VARCHAR(30),
        quantify FLOAT,
        scrap FLOAT
    );
	
    -- Step 2: Load CSV into temp table (no IGNORE 1 ROWS)
    SET @sql = CONCAT(
        "LOAD DATA LOCAL INFILE '\\\\kirishima\\MAPERP\\VNMBOM.csv' ",
        "INTO TABLE temp_mtr_map_bom ",
        "FIELDS TERMINATED BY ',' ",
        "ENCLOSED BY '\"' ",
        "LINES TERMINATED BY '\\n' "
    );

    PREPARE stmt FROM @sql;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;

    -- Step 3: Insert into final table with calculated final_quantify
    INSERT INTO vfa_mtr_map_bom (parent_part_code, child_part_code, quantify, scrap, final_quantify)
    SELECT 
        parent_part_code,
        child_part_code,
        quantify,
        scrap,
        (quantify(100-scrap))/100 AS final_quantify
    FROM temp_mtr_map_bom;

    -- Step 4: Drop temp table
    DROP TEMPORARY TABLE IF EXISTS temp_mtr_map_bom;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_oeebyshift_gen` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_oeebyshift_gen`(
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/27
        Description: Lay thong tin cac line active
        Change logs:
    */
    
	DECLARE pd_fromdate date;
    DECLARE pd_todate date;
    DECLARE pd_now datetime;
    
    SET pd_now = NOW();
    CALL usp_auto_vfa_work_plan_get(
								pd_now,
								'',
								@pd_work_date,
								@ps_shift_cd,
								@pi_Out,
								@ps_Message);
    
    SET pd_todate = CURDATE();
    SET pd_fromdate = pd_todate - INTERVAL 30 DAY;
    
    # Cap nhat cac ngay du kien se tinh OEE
	INSERT INTO vfa_mtr_sum_main_oee_byshift
				(mtr_moee_work_date,
				mtr_moee_shift_cd,
				mtr_moee_line_cd,
				mtr_moee_dept_cd)
			WITH plan AS (select * from vfa_work_plan 
							where work_date between pd_fromdate AND pd_todate
                            AND is_active = 1)
				SELECT p.work_date,
					   p.shift_cd,
                       p.line_cd,
                       p.dept_cd
					FROM plan P
                    LEFT JOIN vfa_mtr_sum_main_oee_byshift D
						ON P.work_date = D.mtr_moee_work_date
                        AND P.shift_cd = D.mtr_moee_shift_cd
                        AND P.line_cd = D.mtr_moee_line_cd
					WHERE D.mtr_moee_work_date is null
                    /*AND NOT (P.work_date = @pd_work_date AND P.shift_cd = @ps_shift_cd)*/
                    AND P.to_work_datetime < pd_now
                    AND P.is_active = 1;
                    
    # Lay ra nhung ngay chua duoc update oee
    SELECT mtr_moee_work_date,
			mtr_moee_shift_cd,
			mtr_moee_line_cd,
			mtr_moee_dept_cd
		FROM vfa_mtr_sum_main_oee_byshift
        WHERE mtr_moee_update_date IS NULL
        ORDER BY mtr_moee_work_date, mtr_moee_shift_cd, mtr_moee_line_cd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_oeebyshift_update` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_oeebyshift_update`(
    IN pd_work_date date,
    IN ps_shift_cd varchar(30),
    IN ps_line_cd varchar(30),
    
    IN pf_oee_a float,
    IN pf_oee_p float,
    IN pf_oee_q float,
    IN pf_oee_value float,
    
    IN pi_prework_time int,
    IN pi_work_time int,
    IN pi_error_time int,
    IN pi_qty_prod int,
    IN pi_qty_ng int,
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/27
        Description: Cap nhat oee theo ngay line ca
        Change logs:
    */
	UPDATE vfa_mtr_sum_main_oee_byshift
		SET mtr_moee_a_value = pf_oee_a,
			mtr_moee_p_value = pf_oee_p,
            mtr_moee_q_value = pf_oee_q,
            mtr_moee_oee_value = pf_oee_value,
            mtr_moee_update_date = now(),
            mtr_moee_prework_time = pi_prework_time,
            mtr_moee_work_time = pi_work_time,
            mtr_moee_error_time = pi_error_time,
            mtr_moee_qty_prod = pi_qty_prod,
            mtr_moee_qty_ng = pi_qty_ng
	WHERE mtr_moee_work_date = pd_work_date
		AND mtr_moee_shift_cd = ps_shift_cd
        AND mtr_moee_line_cd = ps_line_cd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_dsjob_vfa_mtr_plan_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_dsjob_vfa_mtr_plan_get`(
	IN pd_TransDateTime datetime,
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	/*
		Developer: Tuyen 44058
        Create Date: 2025/05/29
        Description: Lay ngay san xuat, ca
        Change logs:
    */
    
	if pd_TransDateTime is null then
		SET pd_TransDateTime = NOW();
    end if;
    
    CALL usp_auto_vfa_work_plan_get(
									pd_TransDateTime,
									'',
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SELECT @pd_work_date AS WorkDate, @ps_shift_cd AS ShiftCd;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_edp_dataerror_rechksum` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_edp_dataerror_rechksum`(pd_mtr_error_work_date DATE, ps_mtr_error_shift_cd varchar(20))
BEGIN
	DECLARE done INT DEFAULT FALSE;

    -- Biến tạm để lưu dữ liệu từ bảng
    DECLARE v_work_date DATE;
    DECLARE v_shift_cd VARCHAR(10);
    DECLARE v_trans_date TIMESTAMP(6);
    DECLARE v_line_cd VARCHAR(30);
    DECLARE v_dept_cd VARCHAR(30);
    DECLARE v_equip_cd VARCHAR(30);
    DECLARE v_final_part_cd VARCHAR(30);
    DECLARE v_part_cd VARCHAR(30);
    DECLARE v_seqno SMALLINT UNSIGNED;
    DECLARE v_hh TINYINT UNSIGNED;
    DECLARE v_mm TINYINT UNSIGNED;
    DECLARE v_ss TINYINT UNSIGNED;
    DECLARE v_errcode INT UNSIGNED;
    DECLARE v_repair_time INT UNSIGNED;
    DECLARE v_create_date TIMESTAMP(6);
    DECLARE v_serial_no VARCHAR(30);

    DECLARE cur CURSOR FOR
        SELECT 
            mtr_error_work_date,
            mtr_error_shift_cd,
            mtr_error_trans_date,
            mtr_error_line_cd,
            mtr_error_dept_cd,
            mtr_error_equip_cd,
            mtr_error_final_part_cd,
            mtr_error_part_cd,
            mtr_error_seqno,
            mtr_error_hh,
            mtr_error_mm,
            mtr_error_ss,
            mtr_error_errcode,
            mtr_error_repair_time,
            mtr_error_create_date,
            mtr_error_serial_no
        FROM mfadb_data.vfa_mtr_dataerror
        WHERE mtr_error_work_date = pd_mtr_error_work_date
        AND mtr_error_shift_cd = ps_mtr_error_shift_cd; -- thay bằng tên bảng thực tế

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    OPEN cur;

    read_loop: LOOP
        FETCH cur INTO 
            v_work_date, v_shift_cd, v_trans_date, v_line_cd, v_dept_cd, v_equip_cd,
            v_final_part_cd, v_part_cd, v_seqno, v_hh, v_mm, v_ss, v_errcode,
            v_repair_time, v_create_date, v_serial_no;

        IF done THEN
            LEAVE read_loop;
        END IF;

        CALL usp_auto_vfa_mtr_dataerror_chksum(
            v_work_date, v_shift_cd, v_trans_date, v_line_cd, v_dept_cd, v_equip_cd,
            v_final_part_cd, v_part_cd, v_seqno, v_hh, v_mm, v_ss, v_errcode,
            v_repair_time, v_create_date, v_serial_no,
            @pi_Out, @ps_Message
        );
    END LOOP;

    CLOSE cur;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_edp_searchsp_bykey` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_edp_searchsp_bykey`(IN ps_search_term VARCHAR(100))
BEGIN
	SELECT ROUTINE_SCHEMA, ROUTINE_NAME, ROUTINE_TYPE, ROUTINE_DEFINITION 
		FROM information_schema.ROUTINES
		WHERE ROUTINE_DEFINITION LIKE CONCAT('%', ps_search_term, '%');
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `usp_rpt_prod_data_daily_get` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`%` PROCEDURE `usp_rpt_prod_data_daily_get`(
	IN ps_ActionType varchar(10),
    
    OUT pi_Out int,
    OUT ps_Message nvarchar(100)
)
BEGIN
	  -- SELECT * FROM list_department;
      /*
		Developer: Tuyen 44058
        Create Date: 2025/05/23
        Description: Lay du lieu san xuat
        Change logs:
    */
      
	  DECLARE pd_Yesterday date;
      DECLARE pi_Month int;
      DECLARE pd_FirstDayOfYear date;
      DECLARE pd_LastDayOfYear date;
      DECLARE pd_FirstDateOfMonth date;
      DECLARE pd_LastDateOfMonth date;
      
      -- 7h sang xe xuat du lieu san xuat cua nay hom qua
      SET pd_Yesterday = NOW() - INTERVAL 1 DAY;
      SET pi_Month = MONTH(pd_Yesterday);
      
      -- Nam 2025 lay tu thang 1/5
      IF YEAR(pd_Yesterday) <= 2025 THEN
		SELECT DATE(CONCAT(YEAR(CURDATE()), '-05-01')) INTO pd_FirstDayOfYear;
	  -- Cac nam sau se lay tu thang 1
      ELSE 
		SELECT MAKEDATE(year(pd_Yesterday), 1) INTO pd_FirstDayOfYear;
      END IF;
      
      -- Lay ngay cuoi cung cua nam
	  SELECT LAST_DAY(DATE_ADD(NOW(), INTERVAL 12-MONTH(NOW()) MONTH)) INTO pd_LastDayOfYear;
      
      IF(ps_ActionType = 'Sheet01') THEN
		  with mt as (select * 
					from vfa_mtr_sum_master
					where mtr_mst_work_date = pd_Yesterday
					and mtr_mst_work_month = pi_Month),
		  plan as (select *, TIMESTAMPDIFF(SECOND, pl.from_work_datetime, pl.to_work_datetime) as TongThoiGianSanXuat from vfa_work_plan pl
							where work_date = pd_Yesterday)
			select mt.mtr_mst_work_date as NgaySanXuat, 
					mt.mtr_mst_shift_cd as CaSanXuat, 
					mt.mtr_mst_line_cd as LineSanXuat,
					usf_convert_unsignedVietnamese(eqm.equipment_name_vn) as TenThietBi,
					mx.mtr_summx_pro_qty as SoLuongSanXuat, 
					pl.TongThoiGianSanXuat TongThoiGianSanXuat,
					mx.mtr_summx_online_time as ThoiGianHoatDong,
					round(2000/60 * TongThoiGianSanXuat/60 * if(eqm.is_winding_equip = 0, eqm.standard_rate, 1/ln.winding_equip_qty)) as SoLuongSanXuatTieuChuan,
					mx.mtr_summx_reject_qty as SoLuongPhePham,
					(mx.mtr_summx_pro_qty - mx.mtr_summx_reject_qty) as SoLuongSanXuatOK,
					mx.mtr_summx_errprocess_time as ThoiGianMayLoi,
					mx.mtr_summx_error_count as TongSoLanLoi,
					mx.mtr_summx_error_count as TongSoLanSuaChua,
					mx.mtr_summx_errworkprocess_time as TongThoiGianSuaChua,
					mx.mtr_summx_pause_time as ThoiGianDung,
					mx.mtr_summx_errworkprocess_time as ThoiGianNhanVienXuLyLoi,
					mx.mtr_summx_online_time_spm as ThoiGianMayHoatDongSPM,
					mx.mtr_summx_pre_wait_time as ThoiGianChoCongDoanTruoc,
					mx.mtr_summx_wait_time_assembly as ThoiGianChoLinhKien,
					mx.mtr_summx_wait_time_rmv_scrap as ThoiGianChoLayPhePham,
					mx.mtr_summx_wait_time_clear as ThoiGianVeSinhMay,
					mx.mtr_summx_trans_date as NgayGioGuiDuLieu
				from mt
					inner join vfa_mtr_sum_mainmax mx
						on mt.mtr_mst_work_date = mx.mtr_mst_work_date
						and mt.mtr_mst_work_month = mx.mtr_mst_work_month
						and mt.mtr_mst_id = mx.mtr_mst_id
					inner join list_equipment eqm
						on mt.mtr_mst_equip_cd = eqm.equipment_id
					inner join plan pl
						on mt.mtr_mst_work_date = pl.work_date
						and mt.mtr_mst_shift_cd = pl.shift_cd
						and mt.mtr_mst_line_cd = pl.line_cd
					inner join list_line ln
						on mt.mtr_mst_line_cd = ln.line_id
					where eqm.is_active = 1
					order by mt.mtr_mst_work_date, mt.mtr_mst_shift_cd, eqm.sort_no;
	ELSEIF(ps_ActionType = 'Sheet02') THEN
		with mt as (select * 
				from vfa_mtr_sum_master
                where mtr_mst_work_date = pd_Yesterday
                and mtr_mst_work_month = pi_Month)
		select mt.mtr_mst_work_date as NgaySanXuat, 
				mt.mtr_mst_shift_cd as CaSanXuat, 
                mt.mtr_mst_line_cd as LineSanXuat,
				usf_convert_unsignedVietnamese(eqm.equipment_name_vn) as TenThietBi,
				eqm.equipment_id - 1 as Thu_tu_may,
				mtr_sumer_trans_date as NgayGioGuiDuLieu,
                mtr_sumer_err_date as NgayGioLoi,
                mtr_sumer_hh as GioLoi,
                mtr_sumer_mm as PhutLoi,
                mtr_sumer_ss as GiayLoi,
				mtr_sumer_repair_time as ThoiGianSuaMay,
				mtr_sumer_errcode as MaLoi,
				usf_convert_unsignedVietnamese(lower(eqerr.error_name_vn)) as TenLoi
				from mt
				inner join vfa_mtr_sum_dataerror err
					on mt.mtr_mst_work_date = err.mtr_mst_work_date
					and mt.mtr_mst_work_month = err.mtr_mst_work_month
					and mt.mtr_mst_id = err.mtr_mst_id
				inner join list_equipment eqm
					on mt.mtr_mst_equip_cd = eqm.equipment_id
				left join list_equipmenterror eqerr
					on mt.mtr_mst_equip_cd = eqerr.equipment_id
					and err.mtr_sumer_errcode = eqerr.error_cd;
	ELSEIF(ps_ActionType = 'pcs') THEN
		with mt as (select * 
				from vfa_mtr_sum_master
                where mtr_mst_work_date BETWEEN pd_FirstDayOfYear and pd_LastDayOfYear),
		  plan as (select *, TIMESTAMPDIFF(SECOND, pl.from_work_datetime, pl.to_work_datetime) as TongThoiGianSanXuat 
							from vfa_work_plan pl
							where work_date BETWEEN pd_FirstDayOfYear and pd_LastDayOfYear),
		  eqm as (select * from list_equipment where is_active = 1 and is_calculate_qty = 1)
			select  mt.mtr_mst_dept_cd as PhongSanXuat,
					mt.mtr_mst_line_cd as LineSanXuat,
					mt.mtr_mst_work_date as NgaySanXuat, 
					mt.mtr_mst_shift_cd as CaSanXuat, 
					mx.mtr_summx_pro_qty as SoLuongSanXuat,
                    cast(ifnull(TongThoiGianSanXuat/60, 0) AS SIGNED) as TongThoiGianSanXuat_Phut,
                    mx.mtr_summx_trans_date as NgayGioChotDuLieu
				from mt
					inner join eqm
						on mt.mtr_mst_equip_cd = eqm.equipment_id
					inner join vfa_mtr_sum_mainmax mx
						on mt.mtr_mst_work_date = mx.mtr_mst_work_date
						and mt.mtr_mst_work_month = mx.mtr_mst_work_month
						and mt.mtr_mst_id = mx.mtr_mst_id
					inner join plan pl
						on mt.mtr_mst_work_date = pl.work_date
						and mt.mtr_mst_shift_cd = pl.shift_cd
						and mt.mtr_mst_line_cd = pl.line_cd
					order by mt.mtr_mst_work_date, mt.mtr_mst_shift_cd, eqm.sort_no;
	ELSEIF(ps_ActionType = 'Sheet03') THEN
		SELECT DATE_FORMAT(pd_Yesterday, '%Y-%m-01'), LAST_DAY(pd_Yesterday) 
				INTO pd_FirstDateOfMonth, pd_LastDateOfMonth
		FROM DUAL;
		
		SELECT  mtr_moee_work_date AS NgaySanXuat, 
				mtr_moee_shift_cd AS CaSanXuat, 
                mtr_moee_line_cd AS LineSanXuat, 
                mtr_moee_dept_cd AS PhongSanXuat, 
				mtr_moee_a_value AS OEE_AvaliableValue, 
                mtr_moee_p_value AS OEE_PerformanceValue, 
                mtr_moee_q_value AS OEE_QualityValue, 
                mtr_moee_oee_value AS OEE_Value, 
                mtr_moee_create_date AS CreateDate, 
                mtr_moee_update_date AS UpdateDate
			FROM vfa_mtr_sum_main_oee_byshift
			WHERE mtr_moee_work_date BETWEEN pd_FirstDateOfMonth AND pd_LastDateOfMonth;
    END IF;
    
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Current Database: `mfadb_data`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `mfadb_data` /*!40100 DEFAULT CHARACTER SET utf8mb3 */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `mfadb_data`;

--
-- Table structure for table `vfa_mtr_dataamr`
--

DROP TABLE IF EXISTS `vfa_mtr_dataamr`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_dataamr` (
  `mtr_damr_work_date` date DEFAULT NULL,
  `mtr_damr_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_damr_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_damr_line_cd` varchar(30) DEFAULT NULL,
  `mtr_damr_dept_cd` varchar(30) DEFAULT NULL,
  `mtr_damr_equip_cd` varchar(30) DEFAULT NULL,
  `mtr_damr_position_cd` int DEFAULT NULL,
  `mtr_damr_request_type` varchar(5) DEFAULT NULL,
  `mtr_damr_value_type` int DEFAULT NULL,
  `mtr_damr_priority_type` int DEFAULT NULL,
  `mtr_damr_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  KEY `idx_vfa_mtr_dataamr_1` (`mtr_damr_work_date`,`mtr_damr_shift_cd`,`mtr_damr_line_cd`,`mtr_damr_equip_cd`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_damr_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `vfa_mtr_dataconnection`
--

DROP TABLE IF EXISTS `vfa_mtr_dataconnection`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_dataconnection` (
  `mtr_lost_work_date` date DEFAULT NULL,
  `mtr_lost_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_lost_trans_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay gio mat connection',
  `mtr_lost_line_cd` varchar(30) DEFAULT NULL COMMENT 'Line mat connection',
  `mtr_lost_equip_cd` varchar(30) DEFAULT NULL COMMENT 'Thiet bi mat connection',
  `mtr_lost_status` tinyint unsigned DEFAULT NULL,
  `mtr_lost_create_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6) COMMENT 'Ngay luu du lieu',
  KEY `idx_vfa_mtr_dataconnection_1` (`mtr_lost_work_date`,`mtr_lost_shift_cd`,`mtr_lost_line_cd`,`mtr_lost_equip_cd`,`mtr_lost_trans_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='Bang luu tru tin hieu mat connection cua thiet bi'
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_lost_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_dataconnection_BEFORE_INSERT` BEFORE INSERT ON `vfa_mtr_dataconnection` FOR EACH ROW BEGIN
	CALL mfadb_main.usp_auto_vfa_work_plan_get(NEW.mtr_lost_trans_date,
									NEW.mtr_lost_line_cd,
                                    
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SET NEW.mtr_lost_work_date = @pd_work_date;
    SET NEW.mtr_lost_shift_cd = @ps_shift_cd;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `vfa_mtr_dataerror`
--

DROP TABLE IF EXISTS `vfa_mtr_dataerror`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_dataerror` (
  `mtr_error_work_date` date DEFAULT NULL,
  `mtr_error_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_error_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_error_line_cd` varchar(30) DEFAULT NULL,
  `mtr_error_dept_cd` varchar(30) DEFAULT NULL,
  `mtr_error_equip_cd` varchar(30) DEFAULT NULL,
  `mtr_error_serial_no` varchar(30) DEFAULT NULL,
  `mtr_error_final_part_cd` varchar(30) DEFAULT NULL,
  `mtr_error_part_cd` varchar(30) DEFAULT NULL,
  `mtr_error_seqno` smallint unsigned DEFAULT NULL,
  `mtr_error_hh` tinyint unsigned DEFAULT NULL,
  `mtr_error_mm` tinyint unsigned DEFAULT NULL,
  `mtr_error_ss` tinyint unsigned DEFAULT NULL,
  `mtr_error_errcode` int unsigned DEFAULT NULL,
  `mtr_error_repair_time` int unsigned DEFAULT NULL,
  `mtr_error_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_error_process_date` timestamp(6) NULL DEFAULT NULL,
  KEY `idx_vfa_mtr_errordata_1` (`mtr_error_work_date`,`mtr_error_shift_cd`,`mtr_error_line_cd`,`mtr_error_equip_cd`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_error_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_dataerror_BEFORE_INSERT` BEFORE INSERT ON `vfa_mtr_dataerror` FOR EACH ROW BEGIN
	CALL mfadb_main.usp_auto_vfa_work_plan_get(NEW.mtr_error_trans_date,
									NEW.mtr_error_line_cd,
                                    
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SET NEW.mtr_error_work_date = @pd_work_date;
    SET NEW.mtr_error_shift_cd = @ps_shift_cd;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_dataerror_AFTER_INSERT` AFTER INSERT ON `vfa_mtr_dataerror` FOR EACH ROW BEGIN
	
    DECLARE ps_mtr_error_equip_id varchar(30);
    
    SELECT equipment_id INTO ps_mtr_error_equip_id
		FROM mfadb_main.list_equipment
        WHERE equipment_plc_cd = NEW.mtr_error_equip_cd;
    
    # Goi thu tuc chot du lieu
    CALL mfadb_main.usp_auto_vfa_mtr_dataerror_chksum( NEW.mtr_error_work_date,
										    NEW.mtr_error_shift_cd,
                                            NEW.mtr_error_trans_date,
											NEW.mtr_error_line_cd,
                                            NEW.mtr_error_dept_cd,
                                            ps_mtr_error_equip_id,-- NEW.mtr_error_equip_cd,
                                            NEW.mtr_error_final_part_cd,
                                            NEW.mtr_error_part_cd,
                                            NEW.mtr_error_seqno,
                                            NEW.mtr_error_hh,
                                            NEW.mtr_error_mm,
                                            NEW.mtr_error_ss,
                                            NEW.mtr_error_errcode,
                                            NEW.mtr_error_repair_time,
                                            NEW.mtr_error_create_date,
                                            NEW.mtr_error_serial_no,
											@pi_Out,
											@ps_Message);
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `vfa_mtr_datamain`
--

DROP TABLE IF EXISTS `vfa_mtr_datamain`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_datamain` (
  `mtr_main_work_date` date DEFAULT NULL,
  `mtr_main_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_main_trans_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay PC dau line ghi nhan du lieu',
  `mtr_main_line_cd` varchar(30) DEFAULT NULL,
  `mtr_main_dept_cd` varchar(30) DEFAULT NULL,
  `mtr_main_equip_cd` varchar(30) DEFAULT NULL,
  `mtr_main_serial_no` varchar(30) DEFAULT NULL,
  `mtr_main_final_part_cd` varchar(30) DEFAULT NULL,
  `mtr_main_part_cd` varchar(30) DEFAULT NULL COMMENT 'Ma hang',
  `mtr_main_pro_qty` int unsigned DEFAULT NULL COMMENT 'So luong san xuat',
  `mtr_main_equip_status` tinyint unsigned DEFAULT NULL COMMENT 'Tinh trang thiet bi',
  `mtr_main_reject_qty` int unsigned DEFAULT NULL COMMENT 'So luong hang loi',
  `mtr_main_error_count` int unsigned DEFAULT NULL COMMENT 'So lan loi',
  `mtr_main_online_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian bat may (giay)',
  `mtr_main_errprocess_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian xu ly loi: Từ khi máy báo lỗi -> Máy khởi đọng bình thường',
  `mtr_main_pause_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian dung khong loi',
  `mtr_main_pre_wait_time` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho hang cong doan truoc',
  `mtr_main_reject_lst` varchar(4000) DEFAULT NULL COMMENT 'DS chi tiet phe pham (cach nhau boi dau ,), so luong cua tung loai phe pham',
  `mtr_main_errworkprocess_time` int unsigned DEFAULT NULL COMMENT 'Thoi gian nhan vien xu ly loi: Thời gian bắt đầu mở cửa -> khởi động lại máy bình thường cộng dồn tất cả các lỗi',
  `mtr_main_online_time_spm` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian cho linh kien',
  `mtr_main_wait_time_pre_process` int unsigned DEFAULT NULL COMMENT 'Tong thoi gian day phe pham',
  `mtr_main_wait_time_next_process` int unsigned DEFAULT NULL,
  `mtr_main_wait_time_assembly` int unsigned DEFAULT NULL,
  `mtr_main_wait_time_rmv_scrap` int unsigned DEFAULT NULL,
  `mtr_main_wait_time_clear` int unsigned DEFAULT NULL,
  `mtr_main_prod_qty_lst` varchar(4000) DEFAULT NULL,
  `mtr_main_create_date` timestamp(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_main_process_date` timestamp(6) NULL DEFAULT NULL COMMENT 'Ngay gio xu ly du lieu',
  `mtr_main_errcode` int DEFAULT NULL,
  `mtr_main_is_last_row` int DEFAULT NULL,
  KEY `idx_vfa_mtr_maindata_1` (`mtr_main_work_date`,`mtr_main_shift_cd`,`mtr_main_line_cd`,`mtr_main_equip_cd`,`mtr_main_trans_date`) /*!80000 INVISIBLE */
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='Bảng lưu chi tiết các dòng dữ liệu từ các máy sản xuất'
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_main_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_datamain_BEFORE_INSERT` BEFORE INSERT ON `vfa_mtr_datamain` FOR EACH ROW BEGIN
	CALL mfadb_main.usp_auto_vfa_work_plan_get(NEW.mtr_main_trans_date,
									NEW.mtr_main_line_cd,
                                    
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SET NEW.mtr_main_work_date = @pd_work_date;
    SET NEW.mtr_main_shift_cd = @ps_shift_cd;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_datamain_AFTER_INSERT` AFTER INSERT ON `vfa_mtr_datamain` FOR EACH ROW BEGIN
	DECLARE ps_mtr_main_equip_id varchar(30);
    
    SELECT equipment_id INTO ps_mtr_main_equip_id
		FROM mfadb_main.list_equipment
        WHERE equipment_plc_cd = NEW.mtr_main_equip_cd;
    
    # Goi thu tuc chot du lieu  
    CALL mfadb_main.usp_auto_vfa_mtr_datamain_chksum ( NEW.mtr_main_work_date,
											  NEW.mtr_main_shift_cd,
											   NEW.mtr_main_trans_date, 
											   NEW.mtr_main_line_cd,
											   NEW.mtr_main_dept_cd,
											   NEW.mtr_main_final_part_cd,
											   ps_mtr_main_equip_id,-- NEW.mtr_main_equip_cd,
											   NEW.mtr_main_part_cd,
											   NEW.mtr_main_pro_qty,
											   NEW.mtr_main_equip_status,
											   NEW.mtr_main_reject_qty,
											   NEW.mtr_main_error_count,
											   NEW.mtr_main_online_time,
											   NEW.mtr_main_errprocess_time,
											   NEW.mtr_main_pause_time,
											   NEW.mtr_main_pre_wait_time,
											   NEW.mtr_main_reject_lst,
											   NEW.mtr_main_errworkprocess_time,
												
											   NEW.mtr_main_online_time_spm,
											   NEW.mtr_main_wait_time_pre_process,
											   NEW.mtr_main_wait_time_next_process,
											   NEW.mtr_main_wait_time_assembly,
											   NEW.mtr_main_wait_time_rmv_scrap,

											   NEW.mtr_main_create_date,
											   
                                               NEW.mtr_main_wait_time_clear,
                                               
                                               NEW.mtr_main_prod_qty_lst,
                                               NEW.mtr_main_errcode,
                                               NEW.mtr_main_serial_no,
                                              @pi_Out,
											  @ps_Message);
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `vfa_mtr_datameasure`
--

DROP TABLE IF EXISTS `vfa_mtr_datameasure`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_datameasure` (
  `mtr_measure_work_date` date DEFAULT NULL,
  `mtr_measure_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_measure_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_measure_line_cd` varchar(30) DEFAULT NULL,
  `mtr_measure_dept_cd` varchar(30) DEFAULT NULL,
  `mtr_measure_equip_cd` varchar(30) DEFAULT NULL,
  `mtr_measure_final_part_cd` varchar(30) DEFAULT NULL,
  `mtr_measure_part_cd` varchar(30) DEFAULT NULL,
  `mtr_measure_type_id` int unsigned DEFAULT NULL,
  `mtr_measure_prod_qty` int unsigned DEFAULT NULL,
  `mtr_measure_real_val` float DEFAULT NULL,
  `mtr_measure_min_val` float DEFAULT NULL,
  `mtr_measure_max_val` float DEFAULT NULL,
  `mtr_measure_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_measure_process_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_measure_serial_no` varchar(30) DEFAULT NULL,
  KEY `idx_vfa_mtr_datameasure_1` (`mtr_measure_work_date`,`mtr_measure_shift_cd`,`mtr_measure_line_cd`,`mtr_measure_equip_cd`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_measure_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_datameasure_BEFORE_INSERT` BEFORE INSERT ON `vfa_mtr_datameasure` FOR EACH ROW BEGIN
	CALL mfadb_main.usp_auto_vfa_work_plan_get(NEW.mtr_measure_trans_date,
									NEW.mtr_measure_line_cd,
                                    
									@pd_work_date,
									@ps_shift_cd,
									@pi_Out,
									@ps_Message);
                                    
	SET NEW.mtr_measure_work_date = @pd_work_date;
    SET NEW.mtr_measure_shift_cd = @ps_shift_cd;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_datameasure_AFTER_INSERT` AFTER INSERT ON `vfa_mtr_datameasure` FOR EACH ROW BEGIN
    
    DECLARE ps_mtr_measure_equip_id varchar(30);
    
    SELECT equipment_id INTO ps_mtr_measure_equip_id
		FROM mfadb_main.list_equipment
        WHERE equipment_plc_cd = NEW.mtr_measure_equip_cd;
    
    # Goi thu tuc chot du lieu
    CALL mfadb_main.usp_auto_vfa_mtr_datameasure_chksum( NEW.mtr_measure_work_date,
											  NEW.mtr_measure_shift_cd,
											  NEW.mtr_measure_trans_date,
											  NEW.mtr_measure_line_cd,
											  NEW.mtr_measure_dept_cd,
											  ps_mtr_measure_equip_id,-- NEW.mtr_measure_equip_cd,
											  NEW.mtr_measure_final_part_cd,
											  NEW.mtr_measure_part_cd,
											  NEW.mtr_measure_type_id,
											  NEW.mtr_measure_prod_qty,
											  NEW.mtr_measure_real_val,
											  NEW.mtr_measure_min_val,
											  NEW.mtr_measure_max_val,
											  NEW.mtr_measure_create_date,
											  NEW.mtr_measure_serial_no,
                                              @pi_Out,
											  @ps_Message);
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `vfa_mtr_dataparameter`
--

DROP TABLE IF EXISTS `vfa_mtr_dataparameter`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vfa_mtr_dataparameter` (
  `mtr_parameter_work_date` date DEFAULT NULL,
  `mtr_parameter_shift_cd` varchar(10) DEFAULT NULL,
  `mtr_parameter_trans_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_parameter_line_cd` varchar(30) DEFAULT NULL,
  `mtr_parameter_dept_cd` varchar(30) DEFAULT NULL,
  `mtr_parameter_equip_cd` varchar(30) DEFAULT NULL,
  `mtr_parameter_final_part_cd` varchar(30) DEFAULT NULL,
  `mtr_parameter_part_cd` varchar(30) DEFAULT NULL,
  `mtr_parameter_type_id` int unsigned DEFAULT NULL,
  `mtr_parameter_value` varchar(10) DEFAULT NULL,
  `mtr_parameter_create_date` timestamp(6) NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `mtr_parameter_process_date` timestamp(6) NULL DEFAULT NULL,
  `mtr_parameter_serial_no` varchar(30) DEFAULT NULL,
  KEY `idx_vfa_mtr_dataparameter_1` (`mtr_parameter_work_date`,`mtr_parameter_shift_cd`,`mtr_parameter_line_cd`,`mtr_parameter_equip_cd`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3
/*!50100 PARTITION BY LIST (dayofmonth(`mtr_parameter_work_date`))
(PARTITION p1 VALUES IN (1) ENGINE = InnoDB,
 PARTITION p2 VALUES IN (2) ENGINE = InnoDB,
 PARTITION p3 VALUES IN (3) ENGINE = InnoDB,
 PARTITION p4 VALUES IN (4) ENGINE = InnoDB,
 PARTITION p5 VALUES IN (5) ENGINE = InnoDB,
 PARTITION p6 VALUES IN (6) ENGINE = InnoDB,
 PARTITION p7 VALUES IN (7) ENGINE = InnoDB,
 PARTITION p8 VALUES IN (8) ENGINE = InnoDB,
 PARTITION p9 VALUES IN (9) ENGINE = InnoDB,
 PARTITION p10 VALUES IN (10) ENGINE = InnoDB,
 PARTITION p11 VALUES IN (11) ENGINE = InnoDB,
 PARTITION p12 VALUES IN (12) ENGINE = InnoDB,
 PARTITION p13 VALUES IN (13) ENGINE = InnoDB,
 PARTITION p14 VALUES IN (14) ENGINE = InnoDB,
 PARTITION p15 VALUES IN (15) ENGINE = InnoDB,
 PARTITION p16 VALUES IN (16) ENGINE = InnoDB,
 PARTITION p17 VALUES IN (17) ENGINE = InnoDB,
 PARTITION p18 VALUES IN (18) ENGINE = InnoDB,
 PARTITION p19 VALUES IN (19) ENGINE = InnoDB,
 PARTITION p20 VALUES IN (20) ENGINE = InnoDB,
 PARTITION p21 VALUES IN (21) ENGINE = InnoDB,
 PARTITION p22 VALUES IN (22) ENGINE = InnoDB,
 PARTITION p23 VALUES IN (23) ENGINE = InnoDB,
 PARTITION p24 VALUES IN (24) ENGINE = InnoDB,
 PARTITION p25 VALUES IN (25) ENGINE = InnoDB,
 PARTITION p26 VALUES IN (26) ENGINE = InnoDB,
 PARTITION p27 VALUES IN (27) ENGINE = InnoDB,
 PARTITION p28 VALUES IN (28) ENGINE = InnoDB,
 PARTITION p29 VALUES IN (29) ENGINE = InnoDB,
 PARTITION p30 VALUES IN (30) ENGINE = InnoDB,
 PARTITION p31 VALUES IN (31) ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_dataparameter_BEFORE_INSERT` BEFORE INSERT ON `vfa_mtr_dataparameter` FOR EACH ROW BEGIN
	CALL mfadb_main.usp_auto_vfa_work_plan_get(
		NEW.mtr_parameter_trans_date,
		NEW.mtr_parameter_line_cd,
		@pd_work_date,
		@ps_shift_cd,
		@pi_Out,
		@ps_Message
	);
                                    
	SET NEW.mtr_parameter_work_date = @pd_work_date;
    SET NEW.mtr_parameter_shift_cd = @ps_shift_cd;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `vfa_mtr_dataparameter_AFTER_INSERT` AFTER INSERT ON `vfa_mtr_dataparameter` FOR EACH ROW BEGIN
    DECLARE ps_mtr_parameter_equip_id varchar(30);
    
    SELECT equipment_id INTO ps_mtr_parameter_equip_id
		FROM mfadb_main.list_equipment
        WHERE equipment_plc_cd = NEW.mtr_parameter_equip_cd;
    
    # Goi thu tuc chot du lieu
    CALL mfadb_main.usp_auto_vfa_mtr_dataparameter_chksum(
		NEW.mtr_parameter_work_date,
		NEW.mtr_parameter_shift_cd,
		NEW.mtr_parameter_trans_date,
		NEW.mtr_parameter_line_cd,
		NEW.mtr_parameter_dept_cd,
		ps_mtr_parameter_equip_id,
		NEW.mtr_parameter_final_part_cd,
		NEW.mtr_parameter_part_cd,
		NEW.mtr_parameter_type_id,
		NEW.mtr_parameter_value,
		NEW.mtr_parameter_create_date,
		NEW.mtr_parameter_serial_no,
        @pi_Out,
		@ps_Message
	);
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Dumping events for database 'mfadb_data'
--

--
-- Dumping routines for database 'mfadb_data'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-25  8:37:09
