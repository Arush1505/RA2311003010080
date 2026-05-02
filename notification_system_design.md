## Stage 1: REST API Design

### Core Actions

The notification system should support fetching notifications, marking them as read, sending notifications, retrieving unread counts, and delivering real-time updates.

### Fetch Notifications

**Endpoint**
GET /api/v1/notifications

**Headers**
Authorization: Bearer <token>  
Content-Type: application/json  

**Query Parameters**
page, limit, type (Event | Result | Placement)

**Response**
```json
{
  "notifications": [
    {
      "id": "uuid",
      "studentId": 1042,
      "type": "Placement",
      "title": "Placement Drive",
      "message": "Company X is visiting campus",
      "isRead": false,
      "createdAt": "2026-05-01T10:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 200
  }
}
Mark Notification as Read

PATCH /api/v1/notifications/{id}/read

Mark All as Read

PATCH /api/v1/notifications/read-all

Get Unread Count

GET /api/v1/notifications/unread-count

Response

{
  "unreadCount": 12
}
Send Notification

POST /api/v1/notifications

Request

{
  "studentIds": [1042, 1043],
  "type": "Placement",
  "title": "Placement Drive",
  "message": "Company X is visiting campus"
}
Real-Time Delivery

Use WebSockets or Server-Sent Events (SSE) to push notifications instantly to connected clients. Each user maintains a persistent connection.


