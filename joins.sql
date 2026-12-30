-- L3 SQL for Data Science - Joins Practice

-- 1. INNER JOIN - Only Matching
SELECT s.student_name, c.course_name
FROM students s
INNER JOIN courses c ON s.student_id = c.student_id;

-- 2. LEFT JOIN - All Students
SELECT s.student_name, c.course_name
FROM students s
LEFT JOIN courses c ON s.student_id = c.student_id;

-- 3. Missing Match - Students with NO Course
SELECT s.student_name
FROM students s
LEFT JOIN courses c ON s.student_id = c.student_id
WHERE c.student_id IS NULL;

-- 4. UNION - Combine
SELECT student_name FROM students WHERE city = 'Bardoli'
UNION
SELECT student_name FROM students WHERE city = 'Surat';

-- 5. Verify Cardinality - Count
SELECT s.student_name, COUNT(c.course_id) AS total_courses
FROM students s
LEFT JOIN courses c ON s.student_id = c.student_id
GROUP BY s.student_name;