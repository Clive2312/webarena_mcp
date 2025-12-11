# Postmill MCP Server API Mapping

This document maps each MCP function in `webarena_postmill_mcp_server.py` to the corresponding backend Postmill source code location.

**Backend Source Base Path:** `/mnt/data/code/images/postmill/merged/var/www/html/`

---

## Authentication Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `login` | POST /login_check | config/app_routes/security.yaml | 7 |
| `logout` | GET /log_out | config/app_routes/security.yaml | 14 |
| `clear_session` | N/A (client-side) | N/A | N/A |
| `get_session_status` | N/A (client-side) | N/A | N/A |

**Note:** Login is handled by Symfony security component, configured in `config/packages/security.yaml`

---

## User API Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_current_user` | GET /api/v1/users/self | src/Controller/Api/UserController.php | 34 |
| `get_user` | GET /api/v1/users/{id} | src/Controller/Api/UserController.php | 25 |
| `get_user_preferences` | GET /api/v1/users/{id}/preferences | src/Controller/Api/UserController.php | 44 |
| `update_user_preferences` | PUT /api/v1/users/{id}/preferences | src/Controller/Api/UserController.php | 54 |
| `get_user_submissions` | GET /api/v1/users/{id}/submissions | src/Controller/Api/UserController.php | 69 |
| `get_user_moderated_forums` | GET /api/v1/users/{id}/moderator_of | src/Controller/Api/UserController.php | 81 |

---

## Submission API Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_submissions` | GET /api/v1/submissions | src/Controller/Api/SubmissionController.php | 24 |
| `get_submission` | GET /api/v1/submissions/{id} | src/Controller/Api/SubmissionController.php | 65 |
| `create_submission` | POST /api/v1/submissions | src/Controller/Api/SubmissionController.php | 74 |
| `update_submission` | PUT /api/v1/submissions/{id} | src/Controller/Api/SubmissionController.php | 91 |
| `delete_submission` | DELETE /api/v1/submissions/{id} | src/Controller/Api/SubmissionController.php | 107 |
| `get_submission_comments` | GET /api/v1/submissions/{id}/comments | src/Controller/Api/SubmissionController.php | 116 |

---

## Comment API Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_comments` | GET /api/v1/comments | src/Controller/Api/CommentController.php | 22 |
| `get_comment` | GET /api/v1/comments/{id} | src/Controller/Api/CommentController.php | 31 |
| `update_comment` | PUT /api/v1/comments/{id} | src/Controller/Api/CommentController.php | 41 |

---

## Forum API Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_forum_by_id` | GET /api/v1/forums/{id} | src/Controller/Api/ForumController.php | 23 |
| `get_forum_by_name` | GET /api/v1/forums/by_name/{name} | src/Controller/Api/ForumController.php | 23 |
| `create_forum` | POST /api/v1/forums | src/Controller/Api/ForumController.php | 33 |
| `update_forum` | PUT /api/v1/forums/{id} | src/Controller/Api/ForumController.php | 51 |

---

## Web Routes - Voting

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `vote_submission` | POST /sv/{id}.json | src/Controller/VoteController.php | 24 |
| `vote_comment` | POST /cv/{id}.json | src/Controller/VoteController.php | 24 |

**Route Configuration:**
- Submission vote: config/app_routes/submission.yaml:115
- Comment vote: config/app_routes/comment.yaml:69

---

## Web Routes - Forum Actions

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `subscribe_forum` | POST /f/{forum_name}/subscribe.json | src/Controller/ForumController.php | (subscribe function) |
| `unsubscribe_forum` | POST /f/{forum_name}/unsubscribe.json | src/Controller/ForumController.php | (subscribe function) |

**Route Configuration:**
- Subscribe: config/app_routes/forum.yaml:99
- Unsubscribe: config/app_routes/forum.yaml:107

---

## Web Routes - Browsing

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_front_page` | GET /{sortBy} | src/Controller/FrontController.php | (front function) |
| `get_forum_page` | GET /f/{forum_name}/{sortBy} | src/Controller/ForumController.php | (front function) |
| `get_submission_json` | GET /f/{forum_name}/{submission_id}.json | src/Controller/SubmissionController.php | (submissionJson function) |
| `get_forum_list` | GET /forums/{sortBy}/{page} | src/Controller/ForumController.php | (list function) |
| `get_all_forums` | GET /forums/all | src/Controller/ForumController.php | (listAll function) |
| `get_user_page` | GET /user/{username} | src/Controller/UserController.php | (userPage function) |
| `get_user_submissions_page` | GET /user/{username}/submissions | src/Controller/UserController.php | (submissions function) |
| `get_user_comments_page` | GET /user/{username}/comments | src/Controller/UserController.php | (comments function) |

**Route Configuration:**
- Front: config/app_routes/front.yaml:1
- Forum: config/app_routes/forum.yaml:9
- Submission JSON: config/app_routes/submission.yaml:8
- Forum list: config/app_routes/forum.yaml:120
- Forum list all: config/app_routes/forum.yaml:127
- User page: config/app_routes/user.yaml:1
- User submissions: config/app_routes/user.yaml:14
- User comments: config/app_routes/user.yaml:20

---

## Web Routes - Search

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `search` | GET /search | src/Controller/SearchController.php | 10 |

**Route Configuration:** config/app_routes/search.yaml:1

---

## Web Routes - Messages

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_messages` | GET /messages/{page} | src/Controller/MessageController.php | (threads function) |
| `get_message_thread` | GET /messages/thread/{id} | src/Controller/MessageController.php | (thread function) |

**Route Configuration:**
- Messages: config/app_routes/message.yaml:1
- Thread: config/app_routes/message.yaml:8

---

## Web Routes - Notifications

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_notifications` | GET /notifications/{page} | src/Controller/UserController.php | (notifications function) |

**Route Configuration:** config/app_routes/user.yaml:102

---

## Web Routes - Wiki

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_wiki_page` | GET /wiki/{path} | src/Controller/WikiController.php | (wiki function) |
| `get_wiki_all_pages` | GET /wiki/_all/{page} | src/Controller/WikiController.php | (all function) |
| `get_wiki_recent_changes` | GET /wiki/_recent/{page} | src/Controller/WikiController.php | (recentChanges function) |

**Route Configuration:**
- Wiki page: config/app_routes/wiki.yaml:1
- All pages: config/app_routes/wiki.yaml:59
- Recent changes: config/app_routes/wiki.yaml:71

---

## Web Routes - Moderation

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_moderation_log` | GET /f/{forum_name}/moderation_log/{page} | src/Controller/ForumController.php | (moderationLog function) |
| `get_global_moderation_log` | GET /moderation_log/{page} | src/Controller/ForumController.php | (globalModerationLog function) |
| `get_forum_bans` | GET /f/{forum_name}/bans/{page} | src/Controller/ForumController.php | (bans function) |
| `get_forum_moderators` | GET /f/{forum_name}/moderators/{page} | src/Controller/ForumController.php | (moderators function) |

**Route Configuration:**
- Moderation log: config/app_routes/forum.yaml:85
- Global moderation log: config/app_routes/forum.yaml:92
- Forum bans: config/app_routes/forum.yaml:36
- Forum moderators: config/app_routes/forum.yaml:62

---

## Web Routes - Comments List

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_comments_list` | GET /comments | src/Controller/CommentController.php | (list function) |
| `get_forum_comments` | GET /f/{forum_name}/comments | src/Controller/ForumController.php | (comments function) |

**Route Configuration:**
- Comments list: config/app_routes/comment.yaml:64
- Forum comments: config/app_routes/forum.yaml:26

---

## Summary

| Category | MCP Functions Count |
|----------|---------------------|
| Authentication | 4 |
| User API | 6 |
| Submission API | 6 |
| Comment API | 3 |
| Forum API | 4 |
| Voting | 2 |
| Forum Actions | 2 |
| Browsing | 8 |
| Search | 1 |
| Messages | 2 |
| Notifications | 1 |
| Wiki | 3 |
| Moderation | 4 |
| Comments List | 2 |
| **Total** | **48** |

---

## Backend File Structure

```
/var/www/html/
├── config/
│   └── app_routes/
│       ├── comment.yaml       # Comment web routes
│       ├── forum.yaml         # Forum web routes
│       ├── front.yaml         # Front page routes
│       ├── message.yaml       # Message routes
│       ├── search.yaml        # Search routes
│       ├── security.yaml      # Login/logout routes
│       ├── submission.yaml    # Submission web routes
│       ├── user.yaml          # User web routes
│       └── wiki.yaml          # Wiki routes
└── src/
    └── Controller/
        ├── Api/
        │   ├── CommentController.php     # API: /api/v1/comments
        │   ├── ForumController.php       # API: /api/v1/forums
        │   ├── SubmissionController.php  # API: /api/v1/submissions
        │   └── UserController.php        # API: /api/v1/users
        ├── CommentController.php         # Web: comment actions
        ├── ForumController.php           # Web: forum pages & actions
        ├── FrontController.php           # Web: front page
        ├── MessageController.php         # Web: messages
        ├── SearchController.php          # Web: search
        ├── SecurityController.php        # Web: login page
        ├── SubmissionController.php      # Web: submission pages
        ├── UserController.php            # Web: user pages
        ├── VoteController.php            # Web: voting
        └── WikiController.php            # Web: wiki pages
```

---

## How to Verify

To verify any endpoint, navigate to the backend file:

```bash
# Example: verify get_current_user API endpoint
cat -n /mnt/data/code/images/postmill/merged/var/www/html/src/Controller/Api/UserController.php | sed -n '30,40p'

# Example: verify route configuration
cat /mnt/data/code/images/postmill/merged/var/www/html/config/app_routes/user.yaml
```

---

## Notes

1. **API vs Web Routes**: Postmill has two types of endpoints:
   - **API endpoints** (`/api/v1/*`): JSON-based REST API for programmatic access
   - **Web routes**: Traditional HTML pages that also support JSON format for some actions

2. **Authentication**: Postmill uses session-based authentication with CSRF tokens. The MCP server manages cookies for session persistence.

3. **CSRF Tokens**: Many POST endpoints require CSRF tokens. The MCP server attempts to fetch these from the login page.

4. **Symfony Framework**: Postmill is built on Symfony PHP framework. Routes are defined via annotations in controllers and YAML configuration files.
