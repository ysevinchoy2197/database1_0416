PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS students(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT,
	age INTEGER,
	city TEXT
);

CREATE TABLE IF NOT EXISTS courses(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	title TEXT NOT NULL,
	students_id INTEGER,
	price INTEGER
);

INSERT INTO students (name, age, city)
VALUES
('Ali', 20, 'Tashkent'),
('Vali', 22, 'Samarkand'),
('Hasan', 21, 'Bukhara');

INSERT INTO courses (title, students_id, price)
VALUES
('python', 1, 100),
('CQL', 2, 80),
('Django', 1, 120);


CREATE TABLE IF NOT EXISTS customers(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT,
	phone INTEGER,
	city TEXT
);

CREATE TABLE IF NOT EXISTS orders(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	prodect TEXT,
	customer_id INTEGER,
	amount INTEGER
);

INSERT INTO customers (name, phone, city)
VALUES
('Aziz', 99890123, 'Tashkent'),
('Lola', 99890777, 'Namangan'),
('Sardor', 99890999, 'Fergana');
