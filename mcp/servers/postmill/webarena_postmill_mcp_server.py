#!/usr/bin/env python3
"""
WebArena Postmill MCP Server - FastMCP implementation for Postmill (Reddit-like forum) APIs
Provides MCP functions for all major Postmill operations
"""

import os
import json
import httpx
from typing import Optional, Dict, Any, List
from fastmcp import FastMCP
from pydantic import BaseModel, Field
from urllib.parse import quote

# Initialize FastMCP server
mcp = FastMCP("WebArena Postmill API Server")

# Configuration
BASE_URL = os.getenv("POSTMILL_BASE_URL", "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:9999")
DEFAULT_TIMEOUT = 30.0

# Store session cookies for authenticated requests
session_data = {
    "cookies": {},
    "csrf_token": None,
}


# ============================================================================
# PYDANTIC MODELS
# ============================================================================

class SubmissionData(BaseModel):
    """Submission (post) data for creation"""
    forum: str = Field(description="Forum name to post in")
    title: str = Field(description="Submission title")
    url: Optional[str] = Field(default=None, description="URL for link submissions")
    body: Optional[str] = Field(default=None, description="Body text for text submissions")


class CommentData(BaseModel):
    """Comment data for creation/update"""
    body: str = Field(description="Comment body text")


class ForumData(BaseModel):
    """Forum data for creation"""
    name: str = Field(description="Forum name (3-25 characters, alphanumeric)")
    title: str = Field(description="Forum title")
    description: Optional[str] = Field(default=None, description="Forum description")
    sidebar: Optional[str] = Field(default=None, description="Forum sidebar content")


class UserPreferencesData(BaseModel):
    """User preferences data"""
    locale: Optional[str] = Field(default=None, description="User locale")
    nightMode: Optional[bool] = Field(default=None, description="Enable night mode")
    showCustomStylesheets: Optional[bool] = Field(default=None, description="Show custom stylesheets")
    frontPage: Optional[str] = Field(default=None, description="Front page type: featured, subscribed, all, moderated")
    frontPageSortMode: Optional[str] = Field(default=None, description="Sort mode: hot, new, top, active, controversial")


class MessageData(BaseModel):
    """Message data for composing"""
    body: str = Field(description="Message body text")


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

async def make_request(
    method: str,
    endpoint: str,
    data: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    is_api: bool = True,
    expect_json: bool = True,
    include_csrf: bool = False,
) -> Dict[str, Any]:
    """Make HTTP request to Postmill"""
    if is_api:
        url = f"{BASE_URL}/api/v1{endpoint}"
    else:
        url = f"{BASE_URL}{endpoint}"

    headers = {
        "Accept": "application/json" if expect_json else "text/html",
    }

    if data and not include_csrf:
        headers["Content-Type"] = "application/json"

    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT, follow_redirects=True) as client:
        try:
            # Add cookies if we have them
            cookies = session_data.get("cookies", {})

            # If form submission with CSRF
            if include_csrf and session_data.get("csrf_token"):
                if data is None:
                    data = {}
                data["_token"] = session_data["csrf_token"]
                headers["Content-Type"] = "application/x-www-form-urlencoded"
                response = await client.request(
                    method=method,
                    url=url,
                    headers=headers,
                    data=data,
                    cookies=cookies
                )
            else:
                response = await client.request(
                    method=method,
                    url=url,
                    headers=headers,
                    json=data if data and not include_csrf else None,
                    params=params,
                    cookies=cookies
                )

            # Store cookies from response
            if response.cookies:
                session_data["cookies"].update(dict(response.cookies))

            response.raise_for_status()

            # Handle responses
            if expect_json and response.text:
                content_type = response.headers.get("content-type", "")
                if "application/json" in content_type:
                    return response.json()
                return {"result": response.text[:500], "content_type": content_type}
            return {"success": True, "status_code": response.status_code}

        except httpx.HTTPStatusError as e:
            error_detail = e.response.text[:500] if e.response.text else "No details"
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


async def get_csrf_token() -> Optional[str]:
    """Get CSRF token from login page"""
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.get(f"{BASE_URL}/login")
            # Parse CSRF token from HTML - look for _token input
            text = response.text
            import re
            match = re.search(r'name="_token"\s+value="([^"]+)"', text)
            if match:
                token = match.group(1)
                session_data["csrf_token"] = token
                session_data["cookies"].update(dict(response.cookies))
                return token
            return None
        except:
            return None


# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

@mcp.tool()
async def login(username: str, password: str) -> Dict[str, Any]:
    """
    Login to Postmill with username and password.
    POST /login_check
    """
    # First get CSRF token
    csrf = await get_csrf_token()
    if not csrf:
        return {"error": True, "message": "Could not get CSRF token"}

    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT, follow_redirects=True) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/login_check",
                data={
                    "_username": username,
                    "_password": password,
                    "_token": csrf,
                },
                cookies=session_data.get("cookies", {}),
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            )

            # Store cookies
            session_data["cookies"].update(dict(response.cookies))

            # Check if login was successful (redirected to home or no error)
            if response.status_code == 200 and "/login" not in str(response.url):
                return {"success": True, "message": "Login successful"}
            elif "Invalid credentials" in response.text:
                return {"error": True, "message": "Invalid credentials"}
            else:
                return {"success": True, "message": "Login appears successful", "url": str(response.url)}

        except Exception as e:
            return {"error": True, "message": str(e)}


@mcp.tool()
async def logout() -> Dict[str, Any]:
    """
    Logout from Postmill.
    GET /log_out
    """
    result = await make_request("GET", "/log_out", is_api=False, expect_json=False)
    session_data["cookies"] = {}
    session_data["csrf_token"] = None
    return {"success": True, "message": "Logged out"}


@mcp.tool()
async def clear_session() -> Dict[str, str]:
    """Clear all stored session data"""
    session_data["cookies"] = {}
    session_data["csrf_token"] = None
    return {"message": "Session cleared"}


@mcp.tool()
async def get_session_status() -> Dict[str, Any]:
    """Get current session status"""
    return {
        "has_cookies": bool(session_data.get("cookies")),
        "has_csrf_token": bool(session_data.get("csrf_token")),
        "cookie_count": len(session_data.get("cookies", {}))
    }


# ============================================================================
# USER ENDPOINTS (API)
# ============================================================================

@mcp.tool()
async def get_current_user() -> Dict[str, Any]:
    """
    Get the currently authenticated user
    GET /api/v1/users/self
    """
    return await make_request("GET", "/users/self")


@mcp.tool()
async def get_user(user_id: int) -> Dict[str, Any]:
    """
    Get a user by ID
    GET /api/v1/users/{id}
    """
    return await make_request("GET", f"/users/{user_id}")


@mcp.tool()
async def get_user_preferences(user_id: int) -> Dict[str, Any]:
    """
    Get user preferences (requires being the user or admin)
    GET /api/v1/users/{id}/preferences
    """
    return await make_request("GET", f"/users/{user_id}/preferences")


@mcp.tool()
async def update_user_preferences(user_id: int, preferences: UserPreferencesData) -> Dict[str, Any]:
    """
    Update user preferences
    PUT /api/v1/users/{id}/preferences
    """
    data = {}
    if preferences.locale is not None:
        data["locale"] = preferences.locale
    if preferences.nightMode is not None:
        data["nightMode"] = preferences.nightMode
    if preferences.showCustomStylesheets is not None:
        data["showCustomStylesheets"] = preferences.showCustomStylesheets
    if preferences.frontPage is not None:
        data["frontPage"] = preferences.frontPage
    if preferences.frontPageSortMode is not None:
        data["frontPageSortMode"] = preferences.frontPageSortMode

    return await make_request("PUT", f"/users/{user_id}/preferences", data)


@mcp.tool()
async def get_user_submissions(user_id: int) -> Dict[str, Any]:
    """
    Get submissions by a user
    GET /api/v1/users/{id}/submissions
    """
    return await make_request("GET", f"/users/{user_id}/submissions")


@mcp.tool()
async def get_user_moderated_forums(user_id: int) -> Dict[str, Any]:
    """
    Get forums moderated by a user
    GET /api/v1/users/{id}/moderator_of
    """
    return await make_request("GET", f"/users/{user_id}/moderator_of")


# ============================================================================
# SUBMISSION ENDPOINTS (API)
# ============================================================================

@mcp.tool()
async def get_submissions(
    sortBy: str = "hot",
    filter: str = "featured"
) -> Dict[str, Any]:
    """
    Get list of submissions
    GET /api/v1/submissions

    sortBy: hot, new, top, active, controversial, most_commented
    filter: featured, subscribed, all, moderated
    """
    params = {"sortBy": sortBy, "filter": filter}
    return await make_request("GET", "/submissions", params=params)


@mcp.tool()
async def get_submission(submission_id: int) -> Dict[str, Any]:
    """
    Get a specific submission by ID
    GET /api/v1/submissions/{id}
    """
    return await make_request("GET", f"/submissions/{submission_id}")


@mcp.tool()
async def create_submission(submission: SubmissionData) -> Dict[str, Any]:
    """
    Create a new submission (post)
    POST /api/v1/submissions
    """
    data = {
        "forum": submission.forum,
        "title": submission.title,
    }
    if submission.url:
        data["url"] = submission.url
    if submission.body:
        data["body"] = submission.body

    return await make_request("POST", "/submissions", data)


@mcp.tool()
async def update_submission(submission_id: int, title: Optional[str] = None, body: Optional[str] = None, url: Optional[str] = None) -> Dict[str, Any]:
    """
    Update a submission
    PUT /api/v1/submissions/{id}
    """
    data = {}
    if title:
        data["title"] = title
    if body:
        data["body"] = body
    if url:
        data["url"] = url

    return await make_request("PUT", f"/submissions/{submission_id}", data)


@mcp.tool()
async def delete_submission(submission_id: int) -> Dict[str, Any]:
    """
    Delete a submission
    DELETE /api/v1/submissions/{id}
    """
    return await make_request("DELETE", f"/submissions/{submission_id}")


@mcp.tool()
async def get_submission_comments(submission_id: int) -> Dict[str, Any]:
    """
    Get comments on a submission
    GET /api/v1/submissions/{id}/comments
    """
    return await make_request("GET", f"/submissions/{submission_id}/comments")


# ============================================================================
# COMMENT ENDPOINTS (API)
# ============================================================================

@mcp.tool()
async def get_comments() -> Dict[str, Any]:
    """
    Get list of comments
    GET /api/v1/comments
    """
    return await make_request("GET", "/comments")


@mcp.tool()
async def get_comment(comment_id: int) -> Dict[str, Any]:
    """
    Get a specific comment by ID
    GET /api/v1/comments/{id}
    """
    return await make_request("GET", f"/comments/{comment_id}")


@mcp.tool()
async def update_comment(comment_id: int, body: str) -> Dict[str, Any]:
    """
    Update a comment
    PUT /api/v1/comments/{id}
    """
    data = {"body": body}
    return await make_request("PUT", f"/comments/{comment_id}", data)


# ============================================================================
# FORUM ENDPOINTS (API)
# ============================================================================

@mcp.tool()
async def get_forum_by_id(forum_id: int) -> Dict[str, Any]:
    """
    Get a forum by ID
    GET /api/v1/forums/{id}
    """
    return await make_request("GET", f"/forums/{forum_id}")


@mcp.tool()
async def get_forum_by_name(forum_name: str) -> Dict[str, Any]:
    """
    Get a forum by name
    GET /api/v1/forums/by_name/{name}
    """
    return await make_request("GET", f"/forums/by_name/{forum_name}")


@mcp.tool()
async def create_forum(forum: ForumData) -> Dict[str, Any]:
    """
    Create a new forum
    POST /api/v1/forums
    """
    data = {
        "name": forum.name,
        "title": forum.title,
    }
    if forum.description:
        data["description"] = forum.description
    if forum.sidebar:
        data["sidebar"] = forum.sidebar

    return await make_request("POST", "/forums", data)


@mcp.tool()
async def update_forum(forum_id: int, title: Optional[str] = None, description: Optional[str] = None, sidebar: Optional[str] = None) -> Dict[str, Any]:
    """
    Update a forum (requires moderator)
    PUT /api/v1/forums/{id}
    """
    data = {}
    if title:
        data["title"] = title
    if description:
        data["description"] = description
    if sidebar:
        data["sidebar"] = sidebar

    return await make_request("PUT", f"/forums/{forum_id}", data)


# ============================================================================
# WEB ROUTES - VOTING
# ============================================================================

@mcp.tool()
async def vote_submission(submission_id: int, choice: int, csrf_token: str) -> Dict[str, Any]:
    """
    Vote on a submission.
    POST /sv/{id}.json

    choice: 1 for upvote, -1 for downvote, 0 to remove vote
    csrf_token: CSRF token from the page
    """
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/sv/{submission_id}.json",
                data={"choice": choice, "token": csrf_token},
                cookies=session_data.get("cookies", {}),
            )
            return response.json()
        except Exception as e:
            return {"error": True, "message": str(e)}


@mcp.tool()
async def vote_comment(comment_id: int, choice: int, csrf_token: str) -> Dict[str, Any]:
    """
    Vote on a comment.
    POST /cv/{id}.json

    choice: 1 for upvote, -1 for downvote, 0 to remove vote
    csrf_token: CSRF token from the page
    """
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/cv/{comment_id}.json",
                data={"choice": choice, "token": csrf_token},
                cookies=session_data.get("cookies", {}),
            )
            return response.json()
        except Exception as e:
            return {"error": True, "message": str(e)}


# ============================================================================
# WEB ROUTES - FORUM ACTIONS
# ============================================================================

@mcp.tool()
async def subscribe_forum(forum_name: str, csrf_token: str) -> Dict[str, Any]:
    """
    Subscribe to a forum
    POST /f/{forum_name}/subscribe.json
    """
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/f/{forum_name}/subscribe.json",
                data={"token": csrf_token},
                cookies=session_data.get("cookies", {}),
            )
            if response.status_code == 200:
                return {"success": True, "message": f"Subscribed to {forum_name}"}
            return response.json() if "application/json" in response.headers.get("content-type", "") else {"error": True, "message": response.text[:200]}
        except Exception as e:
            return {"error": True, "message": str(e)}


@mcp.tool()
async def unsubscribe_forum(forum_name: str, csrf_token: str) -> Dict[str, Any]:
    """
    Unsubscribe from a forum
    POST /f/{forum_name}/unsubscribe.json
    """
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/f/{forum_name}/unsubscribe.json",
                data={"token": csrf_token},
                cookies=session_data.get("cookies", {}),
            )
            if response.status_code == 200:
                return {"success": True, "message": f"Unsubscribed from {forum_name}"}
            return response.json() if "application/json" in response.headers.get("content-type", "") else {"error": True, "message": response.text[:200]}
        except Exception as e:
            return {"error": True, "message": str(e)}


# ============================================================================
# WEB ROUTES - BROWSING
# ============================================================================

@mcp.tool()
async def get_front_page(sort_by: str = "hot") -> Dict[str, Any]:
    """
    Get front page submissions
    GET /{sortBy}

    sort_by: hot, new, top, active, controversial, most_commented
    """
    return await make_request("GET", f"/{sort_by}", is_api=False, expect_json=False)


@mcp.tool()
async def get_forum_page(forum_name: str, sort_by: str = "hot") -> Dict[str, Any]:
    """
    Get forum page with submissions
    GET /f/{forum_name}/{sortBy}
    """
    return await make_request("GET", f"/f/{forum_name}/{sort_by}", is_api=False, expect_json=False)


@mcp.tool()
async def get_submission_json(forum_name: str, submission_id: int) -> Dict[str, Any]:
    """
    Get submission as JSON
    GET /f/{forum_name}/{submission_id}.json
    """
    return await make_request("GET", f"/f/{forum_name}/{submission_id}.json", is_api=False)


@mcp.tool()
async def get_forum_list(sort_by: str = "by_submissions", page: int = 1) -> Dict[str, Any]:
    """
    Get list of forums
    GET /forums/{sortBy}/{page}

    sort_by: by_name, by_title, by_subscribers, by_submissions, by_creation_date
    """
    return await make_request("GET", f"/forums/{sort_by}/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_all_forums() -> Dict[str, Any]:
    """
    Get all forums list
    GET /forums/all
    """
    return await make_request("GET", "/forums/all", is_api=False, expect_json=False)


@mcp.tool()
async def get_user_page(username: str) -> Dict[str, Any]:
    """
    Get user profile page
    GET /user/{username}
    """
    return await make_request("GET", f"/user/{username}", is_api=False, expect_json=False)


@mcp.tool()
async def get_user_submissions_page(username: str) -> Dict[str, Any]:
    """
    Get user's submissions page
    GET /user/{username}/submissions
    """
    return await make_request("GET", f"/user/{username}/submissions", is_api=False, expect_json=False)


@mcp.tool()
async def get_user_comments_page(username: str) -> Dict[str, Any]:
    """
    Get user's comments page
    GET /user/{username}/comments
    """
    return await make_request("GET", f"/user/{username}/comments", is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - SEARCH
# ============================================================================

@mcp.tool()
async def search(query: str) -> Dict[str, Any]:
    """
    Search for submissions
    GET /search?q={query}
    """
    return await make_request("GET", "/search", params={"q": query}, is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - MESSAGES
# ============================================================================

@mcp.tool()
async def get_messages(page: int = 1) -> Dict[str, Any]:
    """
    Get message threads
    GET /messages/{page}
    """
    return await make_request("GET", f"/messages/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_message_thread(thread_id: int) -> Dict[str, Any]:
    """
    Get a message thread
    GET /messages/thread/{id}
    """
    return await make_request("GET", f"/messages/thread/{thread_id}", is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - NOTIFICATIONS
# ============================================================================

@mcp.tool()
async def get_notifications(page: int = 1) -> Dict[str, Any]:
    """
    Get user notifications
    GET /notifications/{page}
    """
    return await make_request("GET", f"/notifications/{page}", is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - WIKI
# ============================================================================

@mcp.tool()
async def get_wiki_page(path: str = "index") -> Dict[str, Any]:
    """
    Get a wiki page
    GET /wiki/{path}
    """
    return await make_request("GET", f"/wiki/{path}", is_api=False, expect_json=False)


@mcp.tool()
async def get_wiki_all_pages(page: int = 1) -> Dict[str, Any]:
    """
    Get all wiki pages
    GET /wiki/_all/{page}
    """
    return await make_request("GET", f"/wiki/_all/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_wiki_recent_changes(page: int = 1) -> Dict[str, Any]:
    """
    Get recent wiki changes
    GET /wiki/_recent/{page}
    """
    return await make_request("GET", f"/wiki/_recent/{page}", is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - MODERATION
# ============================================================================

@mcp.tool()
async def get_moderation_log(forum_name: str, page: int = 1) -> Dict[str, Any]:
    """
    Get forum moderation log
    GET /f/{forum_name}/moderation_log/{page}
    """
    return await make_request("GET", f"/f/{forum_name}/moderation_log/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_global_moderation_log(page: int = 1) -> Dict[str, Any]:
    """
    Get global moderation log
    GET /moderation_log/{page}
    """
    return await make_request("GET", f"/moderation_log/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_forum_bans(forum_name: str, page: int = 1) -> Dict[str, Any]:
    """
    Get forum ban list
    GET /f/{forum_name}/bans/{page}
    """
    return await make_request("GET", f"/f/{forum_name}/bans/{page}", is_api=False, expect_json=False)


@mcp.tool()
async def get_forum_moderators(forum_name: str, page: int = 1) -> Dict[str, Any]:
    """
    Get forum moderators list
    GET /f/{forum_name}/moderators/{page}
    """
    return await make_request("GET", f"/f/{forum_name}/moderators/{page}", is_api=False, expect_json=False)


# ============================================================================
# WEB ROUTES - COMMENTS LIST
# ============================================================================

@mcp.tool()
async def get_comments_list() -> Dict[str, Any]:
    """
    Get recent comments list
    GET /comments
    """
    return await make_request("GET", "/comments", is_api=False, expect_json=False)


@mcp.tool()
async def get_forum_comments(forum_name: str) -> Dict[str, Any]:
    """
    Get comments in a forum
    GET /f/{forum_name}/comments
    """
    return await make_request("GET", f"/f/{forum_name}/comments", is_api=False, expect_json=False)


# Run the MCP server
if __name__ == "__main__":
    import asyncio
    import sys

    # For testing individual functions
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        async def test():
            # Test getting submissions
            result = await get_submissions()
            print("Submissions:", json.dumps(result, indent=2))

        asyncio.run(test())
    else:
        # Run as MCP server
        mcp.run()
