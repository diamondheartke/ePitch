# ePitch — Development Roadmap

This roadmap describes the intended development sequence for ePitch. It is a planning document, not a claim that every listed feature already exists. The Django application is the primary product; prototype screens are references until their behaviour is connected to real backend functionality.

## Delivery approach

- Build in small, testable milestones.
- Prefer complete user journeys over disconnected UI components.
- Reuse and extend working code instead of rebuilding it.
- Keep data truthful: distinguish real, empty, pending, reported, confirmed, and disputed states.
- Test desktop and mobile layouts throughout development.
- Reassess priorities using user feedback and implementation effort.

## Phase 1 — Stabilise the foundation

**Goal:** Establish a dependable local application and account experience.

### Milestones

- [ ] Confirm the application starts cleanly from a fresh checkout.
- [ ] Verify database configuration and migrations for the supported local database options.
- [ ] Test registration, login, logout, and session persistence where account flows are implemented.
- [ ] Confirm account data is stored and retrieved correctly.
- [ ] Audit existing Django models, views, URLs, templates, and authentication before adding new structures.
- [ ] Connect homepage and dashboard elements to real application data.
- [ ] Replace misleading mock values with real values or clear empty states.
- [ ] Check navigation and responsive behaviour on desktop and mobile.

**Completion criteria**

A new or existing user can complete the implemented account journey without errors; data persists across refreshes and new sessions; core pages render correctly; and the interface does not present mock data as real activity.

## Phase 2 — Player identity

**Goal:** Give every member a useful, editable eFootball identity.

### Milestones

- [x] Define a player profile model linked to the account model.
- [x] Add profile fields for display name, avatar, cover photo, biography, eFootball ID, preferred platform, and country.
- [x] Build profile viewing and editing pages.
- [x] Add public player profile routes with privacy boundaries and UUID-based public IDs.
- [ ] Add player search or discovery.
- [ ] Add follow/connect functionality if it supports the community experience.

**Implementation note:** The profile foundation, registration/login pages, image validation, and ownership checks have been added to the Django application. Database migrations and automated tests still need to be run in the local environment before this work is considered runtime-verified.

**Completion criteria**

A member can create or complete a profile, edit it, revisit it after logging out and back in, and view other members' public profiles. Validation and ownership rules prevent users from editing another member's profile. Player search and follow/connect remain future work.

## Phase 3 — Community

**Goal:** Enable meaningful interaction around eFootball.

### Milestones

- [ ] Build a post model and a basic activity feed.
- [ ] Support text posts and, when media handling is ready, image or highlight uploads.
- [ ] Add post detail, comments, and reactions.
- [ ] Connect the feed to player profiles and follow relationships.
- [ ] Add basic content ownership and moderation controls.
- [ ] Provide useful empty, loading, and error states.

**Completion criteria**

A signed-in player can publish a post, view it in the appropriate feed, interact with another post, and see persisted content after revisiting the application. Users cannot modify content they do not own unless they have an authorised moderation role.

## Phase 4 — Tournament engine

**Goal:** Allow organisers to run a complete tournament workflow.

### Milestones

- [ ] Define tournament, participant, fixture, and result data models.
- [ ] Create and edit tournaments with clear rules and registration periods.
- [ ] Allow players to discover and register for eligible tournaments.
- [ ] Provide organiser tools for participant management.
- [ ] Start with single-elimination bracket generation.
- [ ] Generate fixtures and show tournament progression.
- [ ] Allow match scores to be submitted and confirmed by the opponent or organiser.
- [ ] Provide a process for disputed results and evidence where appropriate.
- [ ] Prevent invalid or duplicate progression through a bracket.

**Completion criteria**

An organiser can create a tournament, register participants, generate fixtures, record and resolve results, and complete the bracket. Participants can see accurate tournament status and their own fixtures.

## Phase 5 — Competitive records and rankings

**Goal:** Make player progress and competitive performance visible and trustworthy.

### Milestones

- [ ] Build match history from tournament and verified match records.
- [ ] Track wins, losses, and other statistics only when supported by stored results.
- [ ] Add player and tournament leaderboards.
- [ ] Introduce achievements tied to explicit, verifiable conditions.
- [ ] Define rules for corrections, disputes, and invalidated results.
- [ ] Consider a rating system such as Elo only after enough reliable match data exists.

**Completion criteria**

Displayed records and rankings can be traced to valid match data, update consistently when results are confirmed or corrected, and clearly explain what they measure.

## Phase 6 — Advanced football tools

**Goal:** Add useful tools that deepen the eFootball experience.

### Possible milestones

- [ ] Build an interactive tactical formation editor.
- [ ] Allow players to save and share formations or squads.
- [ ] Add tactical discussion and reusable tactical posts.
- [ ] Explore highlight organisation and player performance summaries.
- [ ] Evaluate optional player challenges or matchmaking based on demonstrated demand.

**Completion criteria**

Each released tool supports a complete workflow: users can create or edit an item, save it, revisit it, and share it where sharing is supported. Optional features are only promoted into the committed scope after validation with users.

## Phase 7 — Real-time experiences

**Goal:** Improve coordination and live awareness where real-time interaction adds clear value.

### Possible milestones

- [ ] Add in-app notifications for relevant events.
- [ ] Add private messaging if community needs justify the moderation and safety work.
- [ ] Use Django Channels for live tournament or match-state updates.
- [ ] Explore spectator or live event rooms.
- [ ] Consider audio/video streaming only if there is a validated use case and a feasible hosting plan.

**Completion criteria**

Real-time events are permission-checked, recover gracefully after reconnects, and remain consistent with persisted server-side state. Core workflows must still work when a real-time connection is unavailable.

## Phase 8 — Launch and growth

**Goal:** Prepare ePitch for reliable use beyond local development.

### Milestones

- [ ] Choose and configure production hosting and a domain.
- [ ] Configure production secrets, allowed hosts, HTTPS, and secure cookies.
- [ ] Set up database backups and a tested recovery process.
- [ ] Plan media storage and delivery.
- [ ] Review authentication, authorisation, input validation, uploads, and moderation.
- [ ] Test performance, accessibility, and responsive layouts.
- [ ] Add error monitoring, logging, and user feedback/reporting workflows.
- [ ] Run a limited community beta and prioritise issues from real usage.

**Completion criteria**

A production deployment can be operated safely, backups can be restored, critical user journeys have been tested, and users have a clear way to report problems.

## Immediate priority: Milestone 01 — Real Player Dashboard

The next practical milestone is to finish the foundation and connect the dashboard to real player data. Do not start another large feature before auditing the current Django implementation.

### Scope

- Display the signed-in user's actual account identity.
- Show profile information that exists in the database.
- Show real statistics when available; otherwise show honest empty states.
- Show tournament participation and recent activity only when backed by real records.
- Indicate profile completion where the required profile fields are defined.

### Acceptance checklist

- [ ] Inspect existing models, views, URL routes, authentication flow, and dashboard templates.
- [ ] Identify which profile and dashboard data already exists.
- [ ] Add only the missing profile structure; do not duplicate existing account fields.
- [ ] Connect dashboard components to authenticated user data.
- [ ] Test registration, login, profile update, refresh, logout, and login again.
- [ ] Verify persisted values directly in the configured database.
- [ ] Test the dashboard at desktop and mobile widths.

**Milestone complete when:** a user can register, log in, view and update their own player information, and see the same persisted information after returning to the application.

## Roadmap review

This roadmap should evolve as the application is tested and players provide feedback. Reorder or remove work when evidence shows a better path, but keep the product vision and the completion criteria clear. A feature is complete only when its user journey works with real data and has been tested—not merely when its interface has been designed.
