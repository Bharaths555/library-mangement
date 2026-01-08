-- Sample Data for Library Management System
-- Run this after creating the schema

-- Insert Categories
INSERT INTO categories (category_name, description) VALUES
('Fiction', 'Fiction novels and stories'),
('Non-Fiction', 'Non-fiction books and reference materials'),
('Science', 'Science and technology books'),
('History', 'Historical books and biographies'),
('Programming', 'Computer programming and software development'),
('Mathematics', 'Mathematics and related subjects'),
('Literature', 'Classic and modern literature'),
('Biography', 'Biographies and autobiographies'),
('Self-Help', 'Personal development and self-improvement'),
('Mystery', 'Mystery and thriller novels');

-- Note: Default admin user is created by the application
-- Password for admin: admin123 (hashed)

-- Insert Sample Books
INSERT INTO books (isbn, title, author, publisher, publication_year, category_id, total_copies, available_copies, description, location) VALUES
('9780132350884', 'Clean Code', 'Robert C. Martin', 'Prentice Hall', 2008, 5, 3, 3, 'A handbook of agile software craftsmanship', 'A-101'),
('9780134685991', 'Effective Java', 'Joshua Bloch', 'Addison-Wesley', 2018, 5, 2, 2, 'Best practices for Java programming', 'A-102'),
('9780596517748', 'JavaScript: The Good Parts', 'Douglas Crockford', 'O''Reilly Media', 2008, 5, 2, 2, 'Understanding JavaScript language features', 'A-103'),
('9780735619678', 'Code Complete', 'Steve McConnell', 'Microsoft Press', 2004, 5, 2, 2, 'A practical handbook of software construction', 'A-104'),
('9780201633610', 'Design Patterns', 'Gang of Four', 'Addison-Wesley', 1994, 5, 2, 2, 'Elements of reusable object-oriented software', 'A-105'),

('9780545010221', 'Harry Potter and the Deathly Hallows', 'J.K. Rowling', 'Scholastic', 2007, 1, 5, 5, 'The final book in the Harry Potter series', 'B-201'),
('9780061120084', 'To Kill a Mockingbird', 'Harper Lee', 'Harper Perennial', 1960, 7, 4, 4, 'A classic American novel', 'B-202'),
('9780743273565', 'The Great Gatsby', 'F. Scott Fitzgerald', 'Scribner', 1925, 7, 3, 3, 'The story of the mysteriously wealthy Jay Gatsby', 'B-203'),
('9780451524935', '1984', 'George Orwell', 'Signet Classic', 1949, 1, 4, 4, 'A dystopian social science fiction novel', 'B-204'),
('9780316769174', 'The Catcher in the Rye', 'J.D. Salinger', 'Little, Brown', 1951, 7, 3, 3, 'A story of teenage rebellion', 'B-205'),

('9780307887436', 'The Lean Startup', 'Eric Ries', 'Crown Business', 2011, 2, 2, 2, 'How today''s entrepreneurs build successful businesses', 'C-301'),
('9781501110368', 'When Breath Becomes Air', 'Paul Kalanithi', 'Random House', 2016, 8, 2, 2, 'A neurosurgeon''s memoir', 'C-302'),
('9780062315007', 'The Alchemist', 'Paulo Coelho', 'HarperOne', 1988, 1, 4, 4, 'A fable about following your dreams', 'C-303'),
('9780385490818', 'The Diary of a Young Girl', 'Anne Frank', 'Doubleday', 1947, 8, 3, 3, 'The diary of Anne Frank', 'C-304'),
('9780544272996', 'The Hobbit', 'J.R.R. Tolkien', 'Houghton Mifflin', 1937, 1, 4, 4, 'A fantasy adventure novel', 'C-305'),

('9780465025275', 'Sapiens', 'Yuval Noah Harari', 'Harper', 2015, 4, 3, 3, 'A brief history of humankind', 'D-401'),
('9780385537858', 'Thinking, Fast and Slow', 'Daniel Kahneman', 'Farrar, Straus and Giroux', 2011, 2, 2, 2, 'Psychology of judgment and decision-making', 'D-402'),
('9780307474278', 'Zero to One', 'Peter Thiel', 'Crown Business', 2014, 2, 2, 2, 'Notes on startups and building the future', 'D-403'),
('9780143127741', 'Educated', 'Tara Westover', 'Random House', 2018, 8, 2, 2, 'A memoir about education and family', 'D-404'),
('9780316346627', 'The Subtle Art of Not Giving a F*ck', 'Mark Manson', 'HarperOne', 2016, 9, 3, 3, 'A counterintuitive approach to living a good life', 'D-405');
