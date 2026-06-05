# Stage 1

## Core Actions

* Create Notification
* Get Notifications
* Mark Notification as Read
* Delete Notification

### Create Notification

POST /notifications

Request:

```json
{
  "studentId": 1042,
  "title": "Placement Drive",
  "message": "Company registration opened",
  "priority": "high"
}
```

Response:

```json
{
  "notificationId": 1,
  "status": "created"
}
```

### Get Notifications

GET /notifications/{studentId}

### Mark As Read

PUT /notifications/{id}/read

### Delete Notification

DELETE /notifications/{id}

### Real Time Notifications

Use WebSocket or Server Sent Events (SSE).

# Stage 2

## Database

Suggested DB: PostgreSQL

### Notifications Table

| Column     | Type      |
| ---------- | --------- |
| id         | UUID      |
| student_id | INT       |
| title      | VARCHAR   |
| message    | TEXT      |
| priority   | VARCHAR   |
| is_read    | BOOLEAN   |
| created_at | TIMESTAMP |

Indexes:

* student_id
* is_read
* created_at

# Stage 3

Query is slow because notifications table is large.

Solutions:

* Create composite index on (student_id, is_read, created_at)
* Use pagination
* Avoid SELECT *

Optimized Query:

```sql
SELECT id,title,message,createdAt
FROM notifications
WHERE studentID=1042
AND isRead=false
ORDER BY createdAt DESC
LIMIT 50;
```

# Stage 4

Performance Improvements:

* Redis Cache
* Pagination
* Database Indexing
* Read Replicas
* Lazy Loading

Tradeoff:

* More infrastructure cost
* Increased complexity

# Stage 5

Problems:

* Sequential processing
* Slow execution
* Failure recovery difficult

Improved Design:

1. Save notification in DB.
2. Push message to Queue (Kafka/RabbitMQ).
3. Worker services send emails.
4. Retry failed emails.
5. Dead Letter Queue for failures.

Benefits:

* Scalable
* Reliable
* Fast

# Stage 6

Priority Score Formula:

Priority Score =
(Event Weight × 0.6) +
(Recency Weight × 0.4)

Event Weight:

Placement = 10
Result = 8
Event = 5

Approach:

* Fetch notifications from API
* Calculate score
* Sort descending
* Display Top 10 notifications

Complexity:

O(n log n)
