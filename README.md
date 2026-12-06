# Twitter Clone

A full-featured social media and microblogging web application modeled after Twitter (X), designed around real-time feed interactions, user engagement workflows, and scalable client-server architecture.

## Overview

**Twitter Clone** demonstrates end-to-end social platform engineering—covering user onboarding, post creation, nested replies, engagement tracking, and dynamic timeline rendering within a clean, responsive interface.

## Key Features

- **Authentication & Authorization:** Secure account registration, login sessions, and protected user actions
- **User Profiles & Social Graph:** Editable profile bio/avatar, follower/following relationships, and user-specific post tabs
- **Post Composer & Media Support:** Create, edit, and delete short-form posts with optional image attachments
- **Interactive Engagement:** Real-time like toggles, reposts/retweets, threaded replies, and bookmarking
- **Timeline & Discovery:** Home feed for followed accounts, global explore feed, and keyword/user search
- **Responsive Design:** Three-column desktop layout adapting smoothly to tablet and mobile viewports

## System & Stack Architecture

```mermaid
flowchart TD
    Client["Client Browser (Desktop / Mobile)"]
    UI["Frontend Layer (HTML / CSS / Tailwind / React)"]
    State["Client State & Feed Cache"]
    API["Application & API Layer (REST / HTTP Endpoints)"]
    Auth["Authentication & Middleware"]
    DB[("Primary Database (Users, Posts, Likes, Follows)")]
    Media["Object / Media Storage"]

    Client --> UI
    UI <--> State
    UI -->|JSON over HTTPS| API
    API --> Auth
    Auth --> DB
    API --> DB
    API --> Media
