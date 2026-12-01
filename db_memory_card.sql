CREATE DATABASE IF NOT EXISTS db_memory_game;
USE db_memory_game;

CREATE TABLE IF NOT EXISTS leaderboard (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    total_points INT DEFAULT 0,
    total_wins INT DEFAULT 0,
    games_played INT DEFAULT 0,
    last_played TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS rooms (
    room_code VARCHAR(10) PRIMARY KEY,
    room_name VARCHAR(100) NOT NULL,
    host_name VARCHAR(50) NOT NULL,
    category VARCHAR(50) NOT NULL,
    total_rounds INT NOT NULL,
    is_private TINYINT(1) DEFAULT 0,
    max_players INT DEFAULT 4,
    status ENUM('waiting', 'playing', 'finished') DEFAULT 'waiting',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
