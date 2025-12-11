#!/usr/bin/env python3
"""
WebArena GitLab MCP Server - FastMCP implementation for GitLab REST APIs
Provides MCP functions for all major GitLab operations
"""

import os
import json
import httpx
from typing import Optional, Dict, Any, List
from fastmcp import FastMCP
from pydantic import BaseModel, Field
from urllib.parse import quote

# Initialize FastMCP server
mcp = FastMCP("WebArena GitLab API Server")

# Configuration
BASE_URL = os.getenv("GITLAB_BASE_URL", "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8023")
API_PREFIX = "/api/v4"
DEFAULT_TIMEOUT = 30.0

# Store tokens for authenticated requests
auth_tokens = {
    "private_token": None,  # Personal Access Token
    "oauth_token": None,    # OAuth2 Token
}


# ============================================================================
# PYDANTIC MODELS
# ============================================================================

class ProjectData(BaseModel):
    """Project data for creation"""
    name: str = Field(description="Project name")
    path: Optional[str] = Field(default=None, description="Project path/slug")
    description: Optional[str] = Field(default=None, description="Project description")
    visibility: str = Field(default="private", description="Visibility level: private, internal, or public")
    namespace_id: Optional[int] = Field(default=None, description="Namespace ID for the project")
    initialize_with_readme: bool = Field(default=False, description="Initialize with README")


class IssueData(BaseModel):
    """Issue data for creation/update"""
    title: str = Field(description="Issue title")
    description: Optional[str] = Field(default=None, description="Issue description")
    assignee_ids: Optional[List[int]] = Field(default=None, description="Assignee user IDs")
    milestone_id: Optional[int] = Field(default=None, description="Milestone ID")
    labels: Optional[str] = Field(default=None, description="Comma-separated label names")
    confidential: bool = Field(default=False, description="Whether issue is confidential")
    due_date: Optional[str] = Field(default=None, description="Due date in YYYY-MM-DD format")


class MergeRequestData(BaseModel):
    """Merge request data for creation"""
    source_branch: str = Field(description="Source branch name")
    target_branch: str = Field(description="Target branch name")
    title: str = Field(description="MR title")
    description: Optional[str] = Field(default=None, description="MR description")
    assignee_id: Optional[int] = Field(default=None, description="Assignee user ID")
    reviewer_ids: Optional[List[int]] = Field(default=None, description="Reviewer user IDs")
    labels: Optional[str] = Field(default=None, description="Comma-separated label names")
    milestone_id: Optional[int] = Field(default=None, description="Milestone ID")
    remove_source_branch: bool = Field(default=False, description="Remove source branch after merge")
    squash: bool = Field(default=False, description="Squash commits on merge")


class GroupData(BaseModel):
    """Group data for creation"""
    name: str = Field(description="Group name")
    path: str = Field(description="Group path/slug")
    description: Optional[str] = Field(default=None, description="Group description")
    visibility: str = Field(default="private", description="Visibility level: private, internal, or public")
    parent_id: Optional[int] = Field(default=None, description="Parent group ID for subgroups")


class BranchData(BaseModel):
    """Branch data for creation"""
    branch: str = Field(description="Branch name")
    ref: str = Field(description="Reference to create branch from (branch name, tag, or commit SHA)")


class FileData(BaseModel):
    """File data for creation/update"""
    file_path: str = Field(description="Path of the file in the repository")
    branch: str = Field(description="Branch name")
    content: str = Field(description="File content")
    commit_message: str = Field(description="Commit message")
    author_email: Optional[str] = Field(default=None, description="Author email")
    author_name: Optional[str] = Field(default=None, description="Author name")


class NoteData(BaseModel):
    """Note/comment data"""
    body: str = Field(description="Note content")


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def encode_project_id(project_id: str) -> str:
    """URL encode project ID (for path-based IDs like 'group/project')"""
    if isinstance(project_id, int) or project_id.isdigit():
        return str(project_id)
    return quote(project_id, safe='')


async def make_request(
    method: str,
    endpoint: str,
    data: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    token: Optional[str] = None,
) -> Dict[str, Any]:
    """Make HTTP request to GitLab API"""
    url = f"{BASE_URL}{API_PREFIX}{endpoint}"
    headers = {"Content-Type": "application/json"}

    # Add authentication token
    if token:
        headers["PRIVATE-TOKEN"] = token
    elif auth_tokens["private_token"]:
        headers["PRIVATE-TOKEN"] = auth_tokens["private_token"]
    elif auth_tokens["oauth_token"]:
        headers["Authorization"] = f"Bearer {auth_tokens['oauth_token']}"

    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
                params=params
            )
            response.raise_for_status()

            # Handle empty responses
            if response.text:
                return response.json() if response.headers.get("content-type", "").startswith("application/json") else {"result": response.text}
            return {"success": True, "status_code": response.status_code}

        except httpx.HTTPStatusError as e:
            error_detail = e.response.text
            try:
                error_detail = e.response.json()
            except:
                pass
            return {
                "error": True,
                "status_code": e.response.status_code,
                "message": error_detail,
                "url": url
            }
        except Exception as e:
            return {
                "error": True,
                "message": str(e),
                "url": url
            }


# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

@mcp.tool()
async def set_private_token(token: str) -> Dict[str, str]:
    """
    Set GitLab Personal Access Token for API authentication.
    This token will be used for all subsequent API requests.
    """
    auth_tokens["private_token"] = token
    auth_tokens["oauth_token"] = None
    return {"message": "Private token set successfully"}


@mcp.tool()
async def set_oauth_token(token: str) -> Dict[str, str]:
    """
    Set GitLab OAuth2 token for API authentication.
    This token will be used for all subsequent API requests.
    """
    auth_tokens["oauth_token"] = token
    auth_tokens["private_token"] = None
    return {"message": "OAuth token set successfully"}


@mcp.tool()
async def clear_tokens() -> Dict[str, str]:
    """Clear all stored authentication tokens"""
    auth_tokens["private_token"] = None
    auth_tokens["oauth_token"] = None
    return {"message": "All tokens cleared"}


@mcp.tool()
async def get_current_tokens() -> Dict[str, Any]:
    """Get currently stored authentication tokens (masked for security)"""
    return {
        "private_token": auth_tokens["private_token"][:10] + "..." if auth_tokens["private_token"] else None,
        "oauth_token": auth_tokens["oauth_token"][:10] + "..." if auth_tokens["oauth_token"] else None
    }


# ============================================================================
# USER ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_current_user() -> Dict[str, Any]:
    """
    Get the currently authenticated user
    GET /api/v4/user
    """
    return await make_request("GET", "/user")


@mcp.tool()
async def get_users(
    page: int = 1,
    per_page: int = 20,
    search: Optional[str] = None,
    username: Optional[str] = None,
    active: Optional[bool] = None,
    blocked: Optional[bool] = None
) -> Dict[str, Any]:
    """
    Get list of users
    GET /api/v4/users
    """
    params = {"page": page, "per_page": per_page}
    if search:
        params["search"] = search
    if username:
        params["username"] = username
    if active is not None:
        params["active"] = active
    if blocked is not None:
        params["blocked"] = blocked

    return await make_request("GET", "/users", params=params)


@mcp.tool()
async def get_user(user_id: int) -> Dict[str, Any]:
    """
    Get a specific user by ID
    GET /api/v4/users/:id
    """
    return await make_request("GET", f"/users/{user_id}")


@mcp.tool()
async def get_user_projects(user_id: int, page: int = 1, per_page: int = 20) -> Dict[str, Any]:
    """
    Get projects owned by a user
    GET /api/v4/users/:id/projects
    """
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/users/{user_id}/projects", params=params)


# ============================================================================
# PROJECT ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_projects(
    page: int = 1,
    per_page: int = 20,
    search: Optional[str] = None,
    visibility: Optional[str] = None,
    owned: bool = False,
    membership: bool = False,
    starred: bool = False,
    order_by: str = "created_at",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get list of projects
    GET /api/v4/projects
    """
    params = {
        "page": page,
        "per_page": per_page,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if visibility:
        params["visibility"] = visibility
    if owned:
        params["owned"] = True
    if membership:
        params["membership"] = True
    if starred:
        params["starred"] = True

    return await make_request("GET", "/projects", params=params)


@mcp.tool()
async def get_project(project_id: str) -> Dict[str, Any]:
    """
    Get a specific project by ID or path (e.g., 'group/project')
    GET /api/v4/projects/:id
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}")


@mcp.tool()
async def create_project(project: ProjectData) -> Dict[str, Any]:
    """
    Create a new project
    POST /api/v4/projects
    """
    data = {
        "name": project.name,
        "visibility": project.visibility,
        "initialize_with_readme": project.initialize_with_readme
    }
    if project.path:
        data["path"] = project.path
    if project.description:
        data["description"] = project.description
    if project.namespace_id:
        data["namespace_id"] = project.namespace_id

    return await make_request("POST", "/projects", data)


@mcp.tool()
async def update_project(
    project_id: str,
    name: Optional[str] = None,
    description: Optional[str] = None,
    visibility: Optional[str] = None,
    default_branch: Optional[str] = None
) -> Dict[str, Any]:
    """
    Update a project
    PUT /api/v4/projects/:id
    """
    encoded_id = encode_project_id(project_id)
    data = {}
    if name:
        data["name"] = name
    if description:
        data["description"] = description
    if visibility:
        data["visibility"] = visibility
    if default_branch:
        data["default_branch"] = default_branch

    return await make_request("PUT", f"/projects/{encoded_id}", data)


@mcp.tool()
async def delete_project(project_id: str) -> Dict[str, Any]:
    """
    Delete a project
    DELETE /api/v4/projects/:id
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("DELETE", f"/projects/{encoded_id}")


@mcp.tool()
async def fork_project(project_id: str, namespace_id: Optional[int] = None) -> Dict[str, Any]:
    """
    Fork a project
    POST /api/v4/projects/:id/fork
    """
    encoded_id = encode_project_id(project_id)
    data = {}
    if namespace_id:
        data["namespace_id"] = namespace_id
    return await make_request("POST", f"/projects/{encoded_id}/fork", data if data else None)


@mcp.tool()
async def star_project(project_id: str) -> Dict[str, Any]:
    """
    Star a project
    POST /api/v4/projects/:id/star
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("POST", f"/projects/{encoded_id}/star")


@mcp.tool()
async def unstar_project(project_id: str) -> Dict[str, Any]:
    """
    Unstar a project
    POST /api/v4/projects/:id/unstar
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("POST", f"/projects/{encoded_id}/unstar")


# ============================================================================
# ISSUE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_issues(
    page: int = 1,
    per_page: int = 20,
    state: str = "opened",
    scope: str = "all",
    search: Optional[str] = None,
    labels: Optional[str] = None,
    milestone: Optional[str] = None,
    assignee_id: Optional[int] = None,
    author_id: Optional[int] = None,
    order_by: str = "created_at",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get all issues the authenticated user has access to
    GET /api/v4/issues
    """
    params = {
        "page": page,
        "per_page": per_page,
        "state": state,
        "scope": scope,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if labels:
        params["labels"] = labels
    if milestone:
        params["milestone"] = milestone
    if assignee_id:
        params["assignee_id"] = assignee_id
    if author_id:
        params["author_id"] = author_id

    return await make_request("GET", "/issues", params=params)


@mcp.tool()
async def get_project_issues(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    state: str = "opened",
    search: Optional[str] = None,
    labels: Optional[str] = None,
    milestone: Optional[str] = None,
    assignee_id: Optional[int] = None,
    order_by: str = "created_at",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get issues for a specific project
    GET /api/v4/projects/:id/issues
    """
    encoded_id = encode_project_id(project_id)
    params = {
        "page": page,
        "per_page": per_page,
        "state": state,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if labels:
        params["labels"] = labels
    if milestone:
        params["milestone"] = milestone
    if assignee_id:
        params["assignee_id"] = assignee_id

    return await make_request("GET", f"/projects/{encoded_id}/issues", params=params)


@mcp.tool()
async def get_issue(project_id: str, issue_iid: int) -> Dict[str, Any]:
    """
    Get a single issue from a project
    GET /api/v4/projects/:id/issues/:issue_iid
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/issues/{issue_iid}")


@mcp.tool()
async def create_issue(project_id: str, issue: IssueData) -> Dict[str, Any]:
    """
    Create a new issue in a project
    POST /api/v4/projects/:id/issues
    """
    encoded_id = encode_project_id(project_id)
    data = {"title": issue.title}
    if issue.description:
        data["description"] = issue.description
    if issue.assignee_ids:
        data["assignee_ids"] = issue.assignee_ids
    if issue.milestone_id:
        data["milestone_id"] = issue.milestone_id
    if issue.labels:
        data["labels"] = issue.labels
    if issue.confidential:
        data["confidential"] = issue.confidential
    if issue.due_date:
        data["due_date"] = issue.due_date

    return await make_request("POST", f"/projects/{encoded_id}/issues", data)


@mcp.tool()
async def update_issue(
    project_id: str,
    issue_iid: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    state_event: Optional[str] = None,
    labels: Optional[str] = None,
    assignee_ids: Optional[List[int]] = None,
    milestone_id: Optional[int] = None,
    due_date: Optional[str] = None
) -> Dict[str, Any]:
    """
    Update an issue. Use state_event='close' to close or 'reopen' to reopen.
    PUT /api/v4/projects/:id/issues/:issue_iid
    """
    encoded_id = encode_project_id(project_id)
    data = {}
    if title:
        data["title"] = title
    if description:
        data["description"] = description
    if state_event:
        data["state_event"] = state_event
    if labels:
        data["labels"] = labels
    if assignee_ids is not None:
        data["assignee_ids"] = assignee_ids
    if milestone_id:
        data["milestone_id"] = milestone_id
    if due_date:
        data["due_date"] = due_date

    return await make_request("PUT", f"/projects/{encoded_id}/issues/{issue_iid}", data)


@mcp.tool()
async def delete_issue(project_id: str, issue_iid: int) -> Dict[str, Any]:
    """
    Delete an issue (requires admin or project owner)
    DELETE /api/v4/projects/:id/issues/:issue_iid
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("DELETE", f"/projects/{encoded_id}/issues/{issue_iid}")


@mcp.tool()
async def add_issue_comment(project_id: str, issue_iid: int, note: NoteData) -> Dict[str, Any]:
    """
    Add a comment to an issue
    POST /api/v4/projects/:id/issues/:issue_iid/notes
    """
    encoded_id = encode_project_id(project_id)
    data = {"body": note.body}
    return await make_request("POST", f"/projects/{encoded_id}/issues/{issue_iid}/notes", data)


@mcp.tool()
async def get_issue_comments(project_id: str, issue_iid: int, page: int = 1, per_page: int = 20) -> Dict[str, Any]:
    """
    Get comments on an issue
    GET /api/v4/projects/:id/issues/:issue_iid/notes
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/projects/{encoded_id}/issues/{issue_iid}/notes", params=params)


# ============================================================================
# MERGE REQUEST ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_merge_requests(
    page: int = 1,
    per_page: int = 20,
    state: str = "opened",
    scope: str = "all",
    search: Optional[str] = None,
    labels: Optional[str] = None,
    milestone: Optional[str] = None,
    source_branch: Optional[str] = None,
    target_branch: Optional[str] = None,
    order_by: str = "created_at",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get all merge requests the authenticated user has access to
    GET /api/v4/merge_requests
    """
    params = {
        "page": page,
        "per_page": per_page,
        "state": state,
        "scope": scope,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if labels:
        params["labels"] = labels
    if milestone:
        params["milestone"] = milestone
    if source_branch:
        params["source_branch"] = source_branch
    if target_branch:
        params["target_branch"] = target_branch

    return await make_request("GET", "/merge_requests", params=params)


@mcp.tool()
async def get_project_merge_requests(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    state: str = "opened",
    search: Optional[str] = None,
    labels: Optional[str] = None,
    source_branch: Optional[str] = None,
    target_branch: Optional[str] = None,
    order_by: str = "created_at",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get merge requests for a specific project
    GET /api/v4/projects/:id/merge_requests
    """
    encoded_id = encode_project_id(project_id)
    params = {
        "page": page,
        "per_page": per_page,
        "state": state,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if labels:
        params["labels"] = labels
    if source_branch:
        params["source_branch"] = source_branch
    if target_branch:
        params["target_branch"] = target_branch

    return await make_request("GET", f"/projects/{encoded_id}/merge_requests", params=params)


@mcp.tool()
async def get_merge_request(project_id: str, mr_iid: int) -> Dict[str, Any]:
    """
    Get a single merge request
    GET /api/v4/projects/:id/merge_requests/:merge_request_iid
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/merge_requests/{mr_iid}")


@mcp.tool()
async def create_merge_request(project_id: str, mr: MergeRequestData) -> Dict[str, Any]:
    """
    Create a new merge request
    POST /api/v4/projects/:id/merge_requests
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "source_branch": mr.source_branch,
        "target_branch": mr.target_branch,
        "title": mr.title
    }
    if mr.description:
        data["description"] = mr.description
    if mr.assignee_id:
        data["assignee_id"] = mr.assignee_id
    if mr.reviewer_ids:
        data["reviewer_ids"] = mr.reviewer_ids
    if mr.labels:
        data["labels"] = mr.labels
    if mr.milestone_id:
        data["milestone_id"] = mr.milestone_id
    if mr.remove_source_branch:
        data["remove_source_branch"] = mr.remove_source_branch
    if mr.squash:
        data["squash"] = mr.squash

    return await make_request("POST", f"/projects/{encoded_id}/merge_requests", data)


@mcp.tool()
async def update_merge_request(
    project_id: str,
    mr_iid: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    target_branch: Optional[str] = None,
    state_event: Optional[str] = None,
    labels: Optional[str] = None,
    assignee_id: Optional[int] = None,
    milestone_id: Optional[int] = None,
    remove_source_branch: Optional[bool] = None,
    squash: Optional[bool] = None
) -> Dict[str, Any]:
    """
    Update a merge request. Use state_event='close' to close or 'reopen' to reopen.
    PUT /api/v4/projects/:id/merge_requests/:merge_request_iid
    """
    encoded_id = encode_project_id(project_id)
    data = {}
    if title:
        data["title"] = title
    if description:
        data["description"] = description
    if target_branch:
        data["target_branch"] = target_branch
    if state_event:
        data["state_event"] = state_event
    if labels:
        data["labels"] = labels
    if assignee_id is not None:
        data["assignee_id"] = assignee_id
    if milestone_id:
        data["milestone_id"] = milestone_id
    if remove_source_branch is not None:
        data["remove_source_branch"] = remove_source_branch
    if squash is not None:
        data["squash"] = squash

    return await make_request("PUT", f"/projects/{encoded_id}/merge_requests/{mr_iid}", data)


@mcp.tool()
async def merge_merge_request(
    project_id: str,
    mr_iid: int,
    merge_commit_message: Optional[str] = None,
    squash_commit_message: Optional[str] = None,
    squash: bool = False,
    should_remove_source_branch: bool = False,
    merge_when_pipeline_succeeds: bool = False
) -> Dict[str, Any]:
    """
    Merge a merge request
    PUT /api/v4/projects/:id/merge_requests/:merge_request_iid/merge
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "squash": squash,
        "should_remove_source_branch": should_remove_source_branch,
        "merge_when_pipeline_succeeds": merge_when_pipeline_succeeds
    }
    if merge_commit_message:
        data["merge_commit_message"] = merge_commit_message
    if squash_commit_message:
        data["squash_commit_message"] = squash_commit_message

    return await make_request("PUT", f"/projects/{encoded_id}/merge_requests/{mr_iid}/merge", data)


@mcp.tool()
async def approve_merge_request(project_id: str, mr_iid: int) -> Dict[str, Any]:
    """
    Approve a merge request
    POST /api/v4/projects/:id/merge_requests/:merge_request_iid/approve
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("POST", f"/projects/{encoded_id}/merge_requests/{mr_iid}/approve")


@mcp.tool()
async def get_merge_request_changes(project_id: str, mr_iid: int) -> Dict[str, Any]:
    """
    Get changes (diff) of a merge request
    GET /api/v4/projects/:id/merge_requests/:merge_request_iid/changes
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/merge_requests/{mr_iid}/changes")


@mcp.tool()
async def add_merge_request_comment(project_id: str, mr_iid: int, note: NoteData) -> Dict[str, Any]:
    """
    Add a comment to a merge request
    POST /api/v4/projects/:id/merge_requests/:merge_request_iid/notes
    """
    encoded_id = encode_project_id(project_id)
    data = {"body": note.body}
    return await make_request("POST", f"/projects/{encoded_id}/merge_requests/{mr_iid}/notes", data)


# ============================================================================
# REPOSITORY ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_branches(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    search: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get list of repository branches
    GET /api/v4/projects/:id/repository/branches
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    if search:
        params["search"] = search
    return await make_request("GET", f"/projects/{encoded_id}/repository/branches", params=params)


@mcp.tool()
async def get_branch(project_id: str, branch_name: str) -> Dict[str, Any]:
    """
    Get a single branch
    GET /api/v4/projects/:id/repository/branches/:branch
    """
    encoded_id = encode_project_id(project_id)
    encoded_branch = quote(branch_name, safe='')
    return await make_request("GET", f"/projects/{encoded_id}/repository/branches/{encoded_branch}")


@mcp.tool()
async def create_branch(project_id: str, branch: BranchData) -> Dict[str, Any]:
    """
    Create a new branch
    POST /api/v4/projects/:id/repository/branches
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "branch": branch.branch,
        "ref": branch.ref
    }
    return await make_request("POST", f"/projects/{encoded_id}/repository/branches", data)


@mcp.tool()
async def delete_branch(project_id: str, branch_name: str) -> Dict[str, Any]:
    """
    Delete a branch
    DELETE /api/v4/projects/:id/repository/branches/:branch
    """
    encoded_id = encode_project_id(project_id)
    encoded_branch = quote(branch_name, safe='')
    return await make_request("DELETE", f"/projects/{encoded_id}/repository/branches/{encoded_branch}")


@mcp.tool()
async def protect_branch(
    project_id: str,
    branch_name: str,
    push_access_level: int = 40,
    merge_access_level: int = 40,
    allow_force_push: bool = False
) -> Dict[str, Any]:
    """
    Protect a branch. Access levels: 0=No access, 30=Developer, 40=Maintainer, 60=Admin
    POST /api/v4/projects/:id/protected_branches
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "name": branch_name,
        "push_access_level": push_access_level,
        "merge_access_level": merge_access_level,
        "allow_force_push": allow_force_push
    }
    return await make_request("POST", f"/projects/{encoded_id}/protected_branches", data)


@mcp.tool()
async def get_commits(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    ref_name: Optional[str] = None,
    since: Optional[str] = None,
    until: Optional[str] = None,
    path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get repository commits
    GET /api/v4/projects/:id/repository/commits
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    if ref_name:
        params["ref_name"] = ref_name
    if since:
        params["since"] = since
    if until:
        params["until"] = until
    if path:
        params["path"] = path

    return await make_request("GET", f"/projects/{encoded_id}/repository/commits", params=params)


@mcp.tool()
async def get_commit(project_id: str, sha: str) -> Dict[str, Any]:
    """
    Get a specific commit by SHA
    GET /api/v4/projects/:id/repository/commits/:sha
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/repository/commits/{sha}")


@mcp.tool()
async def get_commit_diff(project_id: str, sha: str) -> Dict[str, Any]:
    """
    Get diff of a commit
    GET /api/v4/projects/:id/repository/commits/:sha/diff
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/repository/commits/{sha}/diff")


@mcp.tool()
async def get_repository_tree(
    project_id: str,
    path: str = "",
    ref: str = "main",
    recursive: bool = False,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Get repository file tree
    GET /api/v4/projects/:id/repository/tree
    """
    encoded_id = encode_project_id(project_id)
    params = {
        "path": path,
        "ref": ref,
        "recursive": recursive,
        "page": page,
        "per_page": per_page
    }
    return await make_request("GET", f"/projects/{encoded_id}/repository/tree", params=params)


@mcp.tool()
async def get_file(project_id: str, file_path: str, ref: str = "main") -> Dict[str, Any]:
    """
    Get file from repository (content is base64 encoded)
    GET /api/v4/projects/:id/repository/files/:file_path
    """
    encoded_id = encode_project_id(project_id)
    encoded_path = quote(file_path, safe='')
    params = {"ref": ref}
    return await make_request("GET", f"/projects/{encoded_id}/repository/files/{encoded_path}", params=params)


@mcp.tool()
async def get_file_raw(project_id: str, file_path: str, ref: str = "main") -> Dict[str, Any]:
    """
    Get raw file content from repository
    GET /api/v4/projects/:id/repository/files/:file_path/raw
    """
    encoded_id = encode_project_id(project_id)
    encoded_path = quote(file_path, safe='')
    params = {"ref": ref}
    return await make_request("GET", f"/projects/{encoded_id}/repository/files/{encoded_path}/raw", params=params)


@mcp.tool()
async def create_file(project_id: str, file: FileData) -> Dict[str, Any]:
    """
    Create a new file in repository
    POST /api/v4/projects/:id/repository/files/:file_path
    """
    encoded_id = encode_project_id(project_id)
    encoded_path = quote(file.file_path, safe='')
    data = {
        "branch": file.branch,
        "content": file.content,
        "commit_message": file.commit_message
    }
    if file.author_email:
        data["author_email"] = file.author_email
    if file.author_name:
        data["author_name"] = file.author_name

    return await make_request("POST", f"/projects/{encoded_id}/repository/files/{encoded_path}", data)


@mcp.tool()
async def update_file(project_id: str, file: FileData) -> Dict[str, Any]:
    """
    Update a file in repository
    PUT /api/v4/projects/:id/repository/files/:file_path
    """
    encoded_id = encode_project_id(project_id)
    encoded_path = quote(file.file_path, safe='')
    data = {
        "branch": file.branch,
        "content": file.content,
        "commit_message": file.commit_message
    }
    if file.author_email:
        data["author_email"] = file.author_email
    if file.author_name:
        data["author_name"] = file.author_name

    return await make_request("PUT", f"/projects/{encoded_id}/repository/files/{encoded_path}", data)


@mcp.tool()
async def delete_file(
    project_id: str,
    file_path: str,
    branch: str,
    commit_message: str
) -> Dict[str, Any]:
    """
    Delete a file from repository
    DELETE /api/v4/projects/:id/repository/files/:file_path
    """
    encoded_id = encode_project_id(project_id)
    encoded_path = quote(file_path, safe='')
    data = {
        "branch": branch,
        "commit_message": commit_message
    }
    return await make_request("DELETE", f"/projects/{encoded_id}/repository/files/{encoded_path}", data)


@mcp.tool()
async def get_tags(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    search: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get repository tags
    GET /api/v4/projects/:id/repository/tags
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    if search:
        params["search"] = search
    return await make_request("GET", f"/projects/{encoded_id}/repository/tags", params=params)


@mcp.tool()
async def create_tag(
    project_id: str,
    tag_name: str,
    ref: str,
    message: Optional[str] = None
) -> Dict[str, Any]:
    """
    Create a new tag
    POST /api/v4/projects/:id/repository/tags
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "tag_name": tag_name,
        "ref": ref
    }
    if message:
        data["message"] = message
    return await make_request("POST", f"/projects/{encoded_id}/repository/tags", data)


# ============================================================================
# GROUP ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_groups(
    page: int = 1,
    per_page: int = 20,
    search: Optional[str] = None,
    owned: bool = False,
    order_by: str = "name",
    sort: str = "asc"
) -> Dict[str, Any]:
    """
    Get list of groups
    GET /api/v4/groups
    """
    params = {
        "page": page,
        "per_page": per_page,
        "order_by": order_by,
        "sort": sort
    }
    if search:
        params["search"] = search
    if owned:
        params["owned"] = True

    return await make_request("GET", "/groups", params=params)


@mcp.tool()
async def get_group(group_id: str) -> Dict[str, Any]:
    """
    Get details of a group by ID or path
    GET /api/v4/groups/:id
    """
    encoded_id = encode_project_id(group_id)  # Same encoding works for groups
    return await make_request("GET", f"/groups/{encoded_id}")


@mcp.tool()
async def create_group(group: GroupData) -> Dict[str, Any]:
    """
    Create a new group
    POST /api/v4/groups
    """
    data = {
        "name": group.name,
        "path": group.path,
        "visibility": group.visibility
    }
    if group.description:
        data["description"] = group.description
    if group.parent_id:
        data["parent_id"] = group.parent_id

    return await make_request("POST", "/groups", data)


@mcp.tool()
async def get_group_projects(
    group_id: str,
    page: int = 1,
    per_page: int = 20,
    include_subgroups: bool = False
) -> Dict[str, Any]:
    """
    Get projects in a group
    GET /api/v4/groups/:id/projects
    """
    encoded_id = encode_project_id(group_id)
    params = {
        "page": page,
        "per_page": per_page,
        "include_subgroups": include_subgroups
    }
    return await make_request("GET", f"/groups/{encoded_id}/projects", params=params)


@mcp.tool()
async def get_group_members(
    group_id: str,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Get members of a group
    GET /api/v4/groups/:id/members
    """
    encoded_id = encode_project_id(group_id)
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/groups/{encoded_id}/members", params=params)


@mcp.tool()
async def add_group_member(
    group_id: str,
    user_id: int,
    access_level: int = 30
) -> Dict[str, Any]:
    """
    Add a member to a group. Access levels: 10=Guest, 20=Reporter, 30=Developer, 40=Maintainer, 50=Owner
    POST /api/v4/groups/:id/members
    """
    encoded_id = encode_project_id(group_id)
    data = {
        "user_id": user_id,
        "access_level": access_level
    }
    return await make_request("POST", f"/groups/{encoded_id}/members", data)


# ============================================================================
# PROJECT MEMBERS ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_project_members(
    project_id: str,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Get members of a project
    GET /api/v4/projects/:id/members
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/projects/{encoded_id}/members", params=params)


@mcp.tool()
async def add_project_member(
    project_id: str,
    user_id: int,
    access_level: int = 30
) -> Dict[str, Any]:
    """
    Add a member to a project. Access levels: 10=Guest, 20=Reporter, 30=Developer, 40=Maintainer, 50=Owner
    POST /api/v4/projects/:id/members
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "user_id": user_id,
        "access_level": access_level
    }
    return await make_request("POST", f"/projects/{encoded_id}/members", data)


@mcp.tool()
async def remove_project_member(project_id: str, user_id: int) -> Dict[str, Any]:
    """
    Remove a member from a project
    DELETE /api/v4/projects/:id/members/:user_id
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("DELETE", f"/projects/{encoded_id}/members/{user_id}")


# ============================================================================
# LABEL ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_project_labels(
    project_id: str,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Get labels for a project
    GET /api/v4/projects/:id/labels
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/projects/{encoded_id}/labels", params=params)


@mcp.tool()
async def create_project_label(
    project_id: str,
    name: str,
    color: str,
    description: Optional[str] = None
) -> Dict[str, Any]:
    """
    Create a new label in a project
    POST /api/v4/projects/:id/labels
    """
    encoded_id = encode_project_id(project_id)
    data = {
        "name": name,
        "color": color
    }
    if description:
        data["description"] = description
    return await make_request("POST", f"/projects/{encoded_id}/labels", data)


# ============================================================================
# MILESTONE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_project_milestones(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    state: str = "active"
) -> Dict[str, Any]:
    """
    Get milestones for a project
    GET /api/v4/projects/:id/milestones
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page, "state": state}
    return await make_request("GET", f"/projects/{encoded_id}/milestones", params=params)


@mcp.tool()
async def create_project_milestone(
    project_id: str,
    title: str,
    description: Optional[str] = None,
    due_date: Optional[str] = None,
    start_date: Optional[str] = None
) -> Dict[str, Any]:
    """
    Create a new milestone in a project
    POST /api/v4/projects/:id/milestones
    """
    encoded_id = encode_project_id(project_id)
    data = {"title": title}
    if description:
        data["description"] = description
    if due_date:
        data["due_date"] = due_date
    if start_date:
        data["start_date"] = start_date
    return await make_request("POST", f"/projects/{encoded_id}/milestones", data)


# ============================================================================
# PIPELINE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_pipelines(
    project_id: str,
    page: int = 1,
    per_page: int = 20,
    status: Optional[str] = None,
    ref: Optional[str] = None,
    sha: Optional[str] = None,
    order_by: str = "id",
    sort: str = "desc"
) -> Dict[str, Any]:
    """
    Get pipelines for a project
    GET /api/v4/projects/:id/pipelines
    """
    encoded_id = encode_project_id(project_id)
    params = {
        "page": page,
        "per_page": per_page,
        "order_by": order_by,
        "sort": sort
    }
    if status:
        params["status"] = status
    if ref:
        params["ref"] = ref
    if sha:
        params["sha"] = sha
    return await make_request("GET", f"/projects/{encoded_id}/pipelines", params=params)


@mcp.tool()
async def get_pipeline(project_id: str, pipeline_id: int) -> Dict[str, Any]:
    """
    Get a specific pipeline
    GET /api/v4/projects/:id/pipelines/:pipeline_id
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("GET", f"/projects/{encoded_id}/pipelines/{pipeline_id}")


@mcp.tool()
async def get_pipeline_jobs(
    project_id: str,
    pipeline_id: int,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Get jobs for a pipeline
    GET /api/v4/projects/:id/pipelines/:pipeline_id/jobs
    """
    encoded_id = encode_project_id(project_id)
    params = {"page": page, "per_page": per_page}
    return await make_request("GET", f"/projects/{encoded_id}/pipelines/{pipeline_id}/jobs", params=params)


@mcp.tool()
async def retry_pipeline(project_id: str, pipeline_id: int) -> Dict[str, Any]:
    """
    Retry a pipeline
    POST /api/v4/projects/:id/pipelines/:pipeline_id/retry
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("POST", f"/projects/{encoded_id}/pipelines/{pipeline_id}/retry")


@mcp.tool()
async def cancel_pipeline(project_id: str, pipeline_id: int) -> Dict[str, Any]:
    """
    Cancel a pipeline
    POST /api/v4/projects/:id/pipelines/:pipeline_id/cancel
    """
    encoded_id = encode_project_id(project_id)
    return await make_request("POST", f"/projects/{encoded_id}/pipelines/{pipeline_id}/cancel")


# ============================================================================
# SEARCH ENDPOINTS
# ============================================================================

@mcp.tool()
async def search_global(
    scope: str,
    search: str,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Global search. Scope can be: projects, issues, merge_requests, milestones, users, etc.
    GET /api/v4/search
    """
    params = {
        "scope": scope,
        "search": search,
        "page": page,
        "per_page": per_page
    }
    return await make_request("GET", "/search", params=params)


@mcp.tool()
async def search_in_project(
    project_id: str,
    scope: str,
    search: str,
    page: int = 1,
    per_page: int = 20
) -> Dict[str, Any]:
    """
    Search within a project. Scope can be: issues, merge_requests, milestones, notes, wiki_blobs, commits, blobs, users
    GET /api/v4/projects/:id/search
    """
    encoded_id = encode_project_id(project_id)
    params = {
        "scope": scope,
        "search": search,
        "page": page,
        "per_page": per_page
    }
    return await make_request("GET", f"/projects/{encoded_id}/search", params=params)


# ============================================================================
# METADATA ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_version() -> Dict[str, Any]:
    """
    Get GitLab version
    GET /api/v4/version
    """
    return await make_request("GET", "/version")


@mcp.tool()
async def get_metadata() -> Dict[str, Any]:
    """
    Get GitLab metadata
    GET /api/v4/metadata
    """
    return await make_request("GET", "/metadata")


# Run the MCP server
if __name__ == "__main__":
    import asyncio
    import sys

    # For testing individual functions
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        async def test():
            # Set token for testing
            await set_private_token("your-test-token")
            # Test getting projects
            result = await get_projects(per_page=5)
            print("Projects:", json.dumps(result, indent=2))

        asyncio.run(test())
    else:
        # Run as MCP server
        mcp.run()
