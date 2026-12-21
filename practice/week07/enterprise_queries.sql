-- Query 1: Count incidents by status

SELECT state, COUNT(*) AS ticket_count
FROM incident
GROUP BY state
ORDER BY state;


-- Query 2: Count open incidents by priority

SELECT priority, COUNT(*) AS open_incidents
FROM incident
WHERE state IN ('new', 'in_progress')
GROUP BY priority
ORDER BY priority;


-- Query 3: Count open incidents by department

SELECT u.department, COUNT(*) AS open_incidents
FROM incident AS i
JOIN sys_user AS u
    ON i.caller_id = u.sys_id
WHERE i.state IN ('new', 'in_progress')
GROUP BY u.department
ORDER BY open_incidents DESC;

-- Query 4: Count service requests by status

SELECT request_state, COUNT(*) AS request_count
FROM sc_request
GROUP BY request_state
ORDER BY request_state;


-- Query 5: Count urgent open incidents

SELECT COUNT(*) AS urgent_open_incidents
FROM incident
WHERE state IN ('new', 'in_progress')
AND priority IN (1, 2);
