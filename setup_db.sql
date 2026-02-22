-- Create Database
CREATE DATABASE IF NOT EXISTS student_achievement_platform;
USE student_achievement_platform;

-- Create Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(150) NOT NULL UNIQUE,
    email VARCHAR(254) NOT NULL UNIQUE,
    password VARCHAR(128) NOT NULL,
    role VARCHAR(50) DEFAULT 'student'
);

-- Create Categories Table
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create Students Table
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    register_number VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(200) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    course VARCHAR(100) NOT NULL,
    batch VARCHAR(50) NOT NULL,
    department VARCHAR(100) NOT NULL,
    status VARCHAR(10) DEFAULT 'Active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create Achievements Table
CREATE TABLE IF NOT EXISTS achievements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    category_id INT,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    proof VARCHAR(255) DEFAULT NULL,
    date DATE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(10) DEFAULT 'Pending',
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);

-- Insert Sample Data
INSERT INTO categories (name, description) VALUES 
('Sports', 'Sports and athletic achievements'),
('Academic', 'Academic excellence and awards'),
('Cultural', 'Arts, music, and cultural activities');

INSERT INTO students (register_number, name, email, course, batch, department, status) VALUES 
('REG001', 'John Doe', 'john@example.com', 'B.Tech', '2022-2026', 'CSE', 'Active'),
('REG002', 'Jane Smith', 'jane@example.com', 'B.Sc', '2023-2027', 'Physics', 'Active'),
('REG003', 'Alice Johnson', 'alice@example.com', 'M.Tech', '2024-2026', 'ECE', 'Inactive');

INSERT INTO achievements (student_id, category_id, title, description, date, status) VALUES 
(1, 1, 'Won 1st Prize in Marathon', 'Completed 42km marathon in 3 hours', '2023-10-15', 'Approved'),
(2, 2, 'Best Project Award', 'Awarded for AI research project', '2023-11-20', 'Pending'),
(1, 3, 'Solo Singing Competition Winner', 'First place in inter-college fest', '2023-09-05', 'Approved');
