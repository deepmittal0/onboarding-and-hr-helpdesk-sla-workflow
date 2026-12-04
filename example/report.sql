-- Prioritize overdue onboarding tasks.
SELECT task,MAX(0,completed_day-due_day) AS days_late
FROM observations
ORDER BY days_late DESC;
