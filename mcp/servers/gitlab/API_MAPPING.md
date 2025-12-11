# GitLab MCP Server API Mapping

This document maps each MCP function in `webarena_gitlab_mcp_server.py` to the corresponding backend GitLab API source code location.

**Backend Source Base Path:** `/mnt/data/code/images/gitlab/merged/opt/gitlab/embedded/service/gitlab-rails/lib/api/`

---

## Authentication Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `set_private_token` | N/A (client-side token storage) | N/A | N/A |
| `set_oauth_token` | N/A (client-side token storage) | N/A | N/A |
| `clear_tokens` | N/A (client-side token storage) | N/A | N/A |
| `get_current_tokens` | N/A (client-side token storage) | N/A | N/A |

---

## User Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_current_user` | GET /api/v4/user | users.rb | 1010 |
| `get_users` | GET /api/v4/users | users.rb | 133 |
| `get_user` | GET /api/v4/users/:id | users.rb | 177 |
| `get_user_projects` | GET /api/v4/users/:id/projects | projects.rb | 221 |

---

## Project Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_projects` | GET /api/v4/projects | projects.rb | 264 |
| `get_project` | GET /api/v4/projects/:id | projects.rb | 373 |
| `create_project` | POST /api/v4/projects | projects.rb | 285 |
| `update_project` | PUT /api/v4/projects/:id | projects.rb | 484 |
| `delete_project` | DELETE /api/v4/projects/:id | projects.rb | 617 |
| `fork_project` | POST /api/v4/projects/:id/fork | projects.rb | 406 |
| `star_project` | POST /api/v4/projects/:id/star | projects.rb | 546 |
| `unstar_project` | POST /api/v4/projects/:id/unstar | projects.rb | 565 |

---

## Issue Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_issues` | GET /api/v4/issues | issues.rb | 134 |
| `get_project_issues` | GET /api/v4/projects/:id/issues | issues.rb | 212 |
| `get_issue` | GET /api/v4/projects/:id/issues/:issue_iid | issues.rb | 243 |
| `create_issue` | POST /api/v4/projects/:id/issues | issues.rb | 264 |
| `update_issue` | PUT /api/v4/projects/:id/issues/:issue_iid | issues.rb | 311 |
| `delete_issue` | DELETE /api/v4/projects/:id/issues/:issue_iid | issues.rb | 420 |
| `add_issue_comment` | POST /api/v4/projects/:id/issues/:issue_iid/notes | notes.rb | 81 |
| `get_issue_comments` | GET /api/v4/projects/:id/issues/:issue_iid/notes | notes.rb | 37 |

---

## Merge Request Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_merge_requests` | GET /api/v4/merge_requests | merge_requests.rb | 149 |
| `get_project_merge_requests` | GET /api/v4/projects/:id/merge_requests | merge_requests.rb | 244 |
| `get_merge_request` | GET /api/v4/projects/:id/merge_requests/:merge_request_iid | merge_requests.rb | 342 |
| `create_merge_request` | POST /api/v4/projects/:id/merge_requests | merge_requests.rb | 289 |
| `update_merge_request` | PUT /api/v4/projects/:id/merge_requests/:merge_request_iid | merge_requests.rb | 588 |
| `merge_merge_request` | PUT /api/v4/projects/:id/merge_requests/:merge_request_iid/merge | merge_requests.rb | 630 |
| `approve_merge_request` | POST /api/v4/projects/:id/merge_requests/:merge_request_iid/approve | merge_request_approvals.rb | 58 |
| `get_merge_request_changes` | GET /api/v4/projects/:id/merge_requests/:merge_request_iid/changes | merge_requests.rb | 498 |
| `add_merge_request_comment` | POST /api/v4/projects/:id/merge_requests/:merge_request_iid/notes | notes.rb | 81 |

---

## Repository - Branch Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_branches` | GET /api/v4/projects/:id/repository/branches | branches.rb | 48 |
| `get_branch` | GET /api/v4/projects/:id/repository/branches/:branch | branches.rb | 89 |
| `create_branch` | POST /api/v4/projects/:id/repository/branches | branches.rb | 174 |
| `delete_branch` | DELETE /api/v4/projects/:id/repository/branches/:branch | branches.rb | 198 |
| `protect_branch` | POST /api/v4/projects/:id/protected_branches | protected_branches.rb | 88 |

---

## Repository - Commit Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_commits` | GET /api/v4/projects/:id/repository/commits | commits.rb | 86 |
| `get_commit` | GET /api/v4/projects/:id/repository/commits/:sha | commits.rb | 246 |
| `get_commit_diff` | GET /api/v4/projects/:id/repository/commits/:sha/diff | commits.rb | 266 |

---

## Repository - File Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_repository_tree` | GET /api/v4/projects/:id/repository/tree | repositories.rb | 125 |
| `get_file` | GET /api/v4/projects/:id/repository/files/:file_path | files.rb | 215 |
| `get_file_raw` | GET /api/v4/projects/:id/repository/files/:file_path/raw | files.rb | 179 |
| `create_file` | POST /api/v4/projects/:id/repository/files/:file_path | files.rb | 231 |
| `update_file` | PUT /api/v4/projects/:id/repository/files/:file_path | files.rb | 249 |
| `delete_file` | DELETE /api/v4/projects/:id/repository/files/:file_path | files.rb | 273 |

---

## Repository - Tag Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_tags` | GET /api/v4/projects/:id/repository/tags | tags.rb | 39 |
| `create_tag` | POST /api/v4/projects/:id/repository/tags | tags.rb | 88 |

---

## Group Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_groups` | GET /api/v4/groups | groups.rb | 205 |
| `get_group` | GET /api/v4/groups/:id | groups.rb | 279 |
| `create_group` | POST /api/v4/groups | groups.rb | 221 |
| `get_group_projects` | GET /api/v4/groups/:id/projects | groups.rb | 327 |
| `get_group_members` | GET /api/v4/groups/:id/members | members.rb | 35 |
| `add_group_member` | POST /api/v4/groups/:id/members | members.rb | 121 |

---

## Project Member Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_project_members` | GET /api/v4/projects/:id/members | members.rb | 35 |
| `add_project_member` | POST /api/v4/projects/:id/members | members.rb | 121 |
| `remove_project_member` | DELETE /api/v4/projects/:id/members/:user_id | members.rb | 175 |

---

## Label Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_project_labels` | GET /api/v4/projects/:id/labels | labels.rb | 33 |
| `create_project_label` | POST /api/v4/projects/:id/labels | labels.rb | 56 |

---

## Milestone Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_project_milestones` | GET /api/v4/projects/:id/milestones | project_milestones.rb | 23 |
| `create_project_milestone` | POST /api/v4/projects/:id/milestones | project_milestones.rb | 48 |

---

## Pipeline Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_pipelines` | GET /api/v4/projects/:id/pipelines | ci/pipelines.rb | 73 |
| `get_pipeline` | GET /api/v4/projects/:id/pipelines/:pipeline_id | ci/pipelines.rb | 151 |
| `get_pipeline_jobs` | GET /api/v4/projects/:id/pipelines/:pipeline_id/jobs | ci/pipelines.rb | 173 |
| `retry_pipeline` | POST /api/v4/projects/:id/pipelines/:pipeline_id/retry | ci/pipelines.rb | 299 |
| `cancel_pipeline` | POST /api/v4/projects/:id/pipelines/:pipeline_id/cancel | ci/pipelines.rb | 323 |

---

## Search Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `search_global` | GET /api/v4/search | search.rb | 140 |
| `search_in_project` | GET /api/v4/projects/:id/search | search.rb | 162 |

---

## Metadata Endpoints

| MCP Function | API Endpoint | Backend File | Line |
|-------------|--------------|--------------|------|
| `get_version` | GET /api/v4/version | metadata.rb | 65 |
| `get_metadata` | GET /api/v4/metadata | metadata.rb | 49 |

---

## Summary

| Category | MCP Functions Count |
|----------|---------------------|
| Authentication | 4 |
| Users | 4 |
| Projects | 8 |
| Issues | 8 |
| Merge Requests | 9 |
| Repository - Branches | 5 |
| Repository - Commits | 3 |
| Repository - Files | 6 |
| Repository - Tags | 2 |
| Groups | 6 |
| Project Members | 3 |
| Labels | 2 |
| Milestones | 2 |
| Pipelines | 5 |
| Search | 2 |
| Metadata | 2 |
| **Total** | **71** |

---

## How to Verify

To verify any endpoint, navigate to the backend file and line number:

```bash
# Example: verify get_current_user endpoint
cat -n /mnt/data/code/images/gitlab/merged/opt/gitlab/embedded/service/gitlab-rails/lib/api/users.rb | sed -n '1005,1015p'
```
