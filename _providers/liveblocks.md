---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 81
  human_in_the_loop: 0
  name: Liveblocks Agentic Access
  operation_count: 121
  slug: liveblocks-agentic-access
  summary_line: 121 operations · 81 acting
api_count: 1
apis:
- description: 'Server-side REST API for managing rooms, room access, storage, active users, broadcast events, comments and threads, notifications, Yjs documents, and version history. Authenticated with a secret key '
  name: Liveblocks REST API
  slug: rest-api
- description: Public-facing authorization endpoint used by client SDKs to exchange a server-issued token for a Liveblocks session. Supports access token and ID token authorization patterns.
  name: Liveblocks Authorization API
  slug: authorization-api
- description: WebSocket-based client API exposed through Liveblocks client SDKs for React, JavaScript, Redux, Zustand, Vue (community), and Yjs. Provides presence, broadcast events, Live storage data structures, an
  name: Liveblocks Realtime Client API
  slug: realtime-client-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Comments API from Liveblocks — 2 operation(s) for comments.
  name: Liveblocks Comments API
  phrasing_intents:
  - id: get-threads
    intent: List threads in a room
    question: What discussion threads exist in a room?
  - id: create-thread
    intent: Start a new discussion thread
    question: How do I start a new discussion thread in a room?
  - id: get-thread
    intent: Get a discussion thread
    question: What is in a specific discussion thread?
  - id: delete-thread
    intent: Delete a discussion thread
    question: How do I delete a whole discussion thread?
  - id: get-thread-participants
    intent: List participants in a thread
    question: Who has commented or been mentioned in a thread?
  - id: edit-thread-metadata
    intent: Update a thread's metadata
    question: How do I attach custom metadata to a discussion thread?
  - id: mark-thread-as-resolved
    intent: Mark a discussion thread as resolved
    question: How do I mark a discussion thread as resolved?
  - id: mark-thread-as-unresolved
    intent: Mark a discussion thread as unresolved
    question: How do I reopen a discussion thread that was marked resolved?
  phrasing_ops: 25
  slug: liveblocks-comments-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Storage API from Liveblocks — 2 operation(s) for storage.
  name: Liveblocks Storage API
  phrasing_intents:
  - id: get-storage-document
    intent: Get a room's Storage tree
    question: What is stored in a room's Storage tree?
  - id: initialize-storage-document
    intent: Initialize a room's Storage tree
    question: How do I set up the initial Storage tree for a room?
  - id: delete-storage-document
    intent: Delete a room's Storage data
    question: How do I wipe all Storage data from a room?
  - id: patch-storage-document
    intent: Apply JSON Patch operations to Storage
    question: Can I change several Storage nodes in one request?
  - id: get-storage-file
    intent: Get a Storage file's download URL
    question: How do I download a file stored in a room?
  - id: upload-storage-file
    intent: Upload a file to a room's Storage
    question: How do I upload a file to a room's Storage?
  - id: create-storage-file-multipart-upload
    intent: Start a multipart upload for a Storage file
    question: How do I upload a large file to a room's storage as several parts?
  - id: upload-storage-file-multipart-part
    intent: Upload one part of a Storage file multipart upload
    question: How do I send the next part of a file I'm uploading to room storage?
  phrasing_ops: 10
  slug: liveblocks-storage-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Yjs API from Liveblocks — 2 operation(s) for yjs.
  name: Liveblocks Yjs API
  phrasing_intents:
  - id: get-yjs-document
    intent: Get a room's Yjs document as JSON
    question: How do I get the collaborative document of a Liveblocks room as JSON?
  - id: send-yjs-binary-update
    intent: Send a Yjs binary update to a room
    question: How do I initialize or update a room's collaborative document with a Yjs binary update?
  - id: get-yjs-document-as-binary-update
    intent: Get a room's Yjs document as a binary update
    question: How do I get a room's collaborative document as a single Yjs binary update?
  phrasing_ops: 3
  slug: liveblocks-yjs-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The AI API from Liveblocks — 9 operation(s) for ai.
  name: Liveblocks AI API
  phrasing_intents:
  - id: get-ai-copilots
    intent: List AI copilots
    question: Which AI copilots have I created?
  - id: create-ai-copilot
    intent: Create an AI copilot
    question: How do I set up an AI co-pilot for my Liveblocks rooms?
  - id: get-ai-copilot
    intent: Get an AI copilot
    question: What provider and model does a specific AI copilot use?
  - id: update-ai-copilot
    intent: Update an AI copilot
    question: How do I change the provider model of an existing AI copilot?
  - id: delete-ai-copilot
    intent: Delete an AI copilot
    question: Can I permanently delete an AI copilot?
  - id: get-knowledge-sources
    intent: List a copilot's knowledge sources
    question: Which knowledge sources are attached to an AI copilot?
  - id: get-knowledge-source
    intent: Get a knowledge source
    question: What type and URL does a specific knowledge source have?
  - id: create-web-knowledge-source
    intent: Add a web knowledge source
    question: How do I make an AI copilot read a website?
  phrasing_ops: 13
  slug: liveblocks-ai-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Auth API from Liveblocks — 2 operation(s) for auth.
  name: Liveblocks Auth API
  phrasing_intents:
  - id: authorize-user
    intent: Issue an access token for a user
    question: How does my server give a client an access token to enter a room?
  - id: identify-user
    intent: Issue an ID token for a user
    question: Can I issue an ID token instead of an access token?
  phrasing_ops: 2
  slug: liveblocks-auth-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Feeds API from Liveblocks — 4 operation(s) for feeds.
  name: Liveblocks Feeds API
  phrasing_intents:
  - id: get-feeds
    intent: List a room's feeds
    question: What feeds exist in a room?
  - id: create-feed
    intent: Create a feed in a room
    question: How do I add a new feed to a room?
  - id: get-feed
    intent: Get a feed by ID
    question: How do I fetch one feed from a room?
  - id: update-feed
    intent: Update a feed's metadata
    question: Can I change the metadata on an existing feed?
  - id: delete-feed
    intent: Delete a feed
    question: How do I remove a feed from a room?
  - id: get-feed-messages
    intent: List messages in a feed
    question: What messages are in a feed?
  - id: create-feed-message
    intent: Post a message to a feed
    question: How do I post a message to a feed?
  - id: update-feed-message
    intent: Edit a feed message
    question: Can I edit the text of a feed message?
  phrasing_ops: 9
  slug: liveblocks-feeds-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Groups API from Liveblocks — 5 operation(s) for groups.
  name: Liveblocks Groups API
  phrasing_intents:
  - id: create-group
    intent: Create a group
    question: How do I create a new group with a set of members?
  - id: get-groups
    intent: List groups in the project
    question: Which groups exist across my Liveblocks project?
  - id: get-group
    intent: Get a group
    question: What scopes and members does a particular group have?
  - id: delete-group
    intent: Delete a group
    question: How do I delete a group I no longer need?
  - id: add-group-members
    intent: Add members to a group
    question: How do I add new members to an existing group?
  - id: remove-group-members
    intent: Remove members from a group
    question: How do I remove users from a group?
  - id: get-user-groups
    intent: List the groups a user belongs to
    question: Which groups is a given user a member of?
  phrasing_ops: 7
  slug: liveblocks-groups-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Management API from Liveblocks — 13 operation(s) for management.
  name: Liveblocks Management API
  phrasing_intents:
  - id: get-management-projects
    intent: List projects
    question: Which projects exist in my Liveblocks account?
  - id: create-management-project
    intent: Create a project
    question: How do I create a new project for my account?
  - id: get-management-project
    intent: Get a project
    question: What are the settings of one project?
  - id: update-management-project
    intent: Update a project's settings
    question: How do I rename an existing project?
  - id: delete-management-project
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: activate-project-public-api-key
    intent: Activate a project's public key
    question: How do I turn on the public API key for a project?
  - id: deactivate-project-public-api-key
    intent: Deactivate a project's public API key
    question: Can I revoke the public API key a project uses for client SDKs?
  - id: roll-project-public-api-key
    intent: Rotate a project's public key
    question: How do I rotate the public API key for a project?
  phrasing_ops: 20
  slug: liveblocks-management-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Notifications API from Liveblocks — 8 operation(s) for notifications.
  name: Liveblocks Notifications API
  phrasing_intents:
  - id: get-inbox-notification
    intent: Get one user inbox notification
    question: Can I fetch a single inbox notification by its ID?
  - id: delete-inbox-notification
    intent: Delete one user inbox notification
    question: How do I clear a single inbox notification from a user?
  - id: delete-all-inbox-notifications
    intent: Clear all of a user's inbox notifications
    question: How do I clear every notification from a user's inbox?
  - id: get-inbox-notifications
    intent: List a user's inbox notifications
    question: Which inbox notifications has a user received?
  - id: get-notification-settings
    intent: Get a user's project notification settings
    question: What notification settings does a user have for the whole project?
  - id: update-notification-settings
    intent: Update a user's project notification settings
    question: How do I turn off email notifications for a user?
  - id: delete-notification-settings
    intent: Delete a user's project notification settings
    question: How do I reset a user's notification settings to defaults?
  - id: get-room-subscription-settings
    intent: Get a user's room subscription settings
    question: Which notifications is a user subscribed to in one room?
  phrasing_ops: 16
  slug: liveblocks-notifications-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Room API from Liveblocks — 9 operation(s) for room.
  name: Liveblocks Room API
  phrasing_intents:
  - id: get-rooms
    intent: List rooms
    question: Which rooms exist in my Liveblocks organization?
  - id: create-room
    intent: Create a room
    question: How do I create a new room with default read access for everyone?
  - id: get-room
    intent: Get a room
    question: What are the current settings of a specific room?
  - id: update-room
    intent: Update a room's settings
    question: How do I change the default access permissions on an existing room?
  - id: delete-room
    intent: Delete a room
    question: What happens to a room once it is deleted?
  - id: prewarm-room
    intent: Prewarm a room for faster connect
    question: How do I speed up the next user's connection to a room?
  - id: upsert-room
    intent: Update or create a room
    question: How do I update a room's settings if it already exists?
  - id: update-room-id
    intent: Rename a room
    question: How do I change a room's ID permanently?
  phrasing_ops: 12
  slug: liveblocks-room-api
- baseURL: https://api.liveblocks.io/v2
  baseurl_source: declared
  description: The Version History API from Liveblocks — 3 operation(s) for version history.
  name: Liveblocks Version History API
  phrasing_intents:
  - id: get-version-history
    intent: List a room's version history
    question: What snapshots exist in a room's version history?
  - id: create-version-history-snapshot
    intent: Take a version history snapshot
    question: How do I capture a room's Storage and Yjs state as a snapshot?
  - id: get-yjs-version
    intent: Get a Yjs document version
    question: How do I fetch a specific version of a room's Yjs document?
  - id: delete-version
    intent: Delete a version from history
    question: How do I permanently remove an old version from a room's history?
  phrasing_ops: 4
  slug: liveblocks-version-history-api
artifact_total: 35
asyncapis:
- description: ''
  name: Review
  slug: review
collections:
- collection_type: open
  name: Liveblocks REST Active Users API
  slug: open-liveblocks-active-users-api
- collection_type: open
  name: Liveblocks REST Active Users Comments API
  slug: open-liveblocks-comments-api
- collection_type: open
  name: Liveblocks REST Active Users Events API
  slug: open-liveblocks-events-api
- collection_type: open
  name: Liveblocks REST Active Users Reactions API
  slug: open-liveblocks-reactions-api
- collection_type: open
  name: Liveblocks REST Active Users Rooms API
  slug: open-liveblocks-rooms-api
- collection_type: open
  name: Liveblocks REST Active Users Storage API
  slug: open-liveblocks-storage-api
- collection_type: open
  name: Liveblocks REST Active Users Threads API
  slug: open-liveblocks-threads-api
- collection_type: open
  name: Liveblocks REST Active Users Versions API
  slug: open-liveblocks-versions-api
- collection_type: open
  name: Liveblocks REST Active Users Yjs API
  slug: open-liveblocks-yjs-api
- collection_type: open
  name: Liveblocks REST API
  slug: open-liveblocks
common:
- group: other
  href: https://artifacts.apis.io/liveblocks/capabilities/liveblocks-capability-edges.yml
  title: Liveblocks Business Capability Map
  type: CapabilityMap
  url: capabilities/liveblocks-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/liveblocks/plans/liveblocks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveblocks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liveblocks/rate-limits/liveblocks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liveblocks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liveblocks/finops/liveblocks-finops.yml
  title: ''
  type: FinOps
  url: finops/liveblocks-finops.yml
- group: agent
  href: https://artifacts.apis.io/liveblocks/agentic-access/liveblocks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liveblocks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/liveblocks/security/liveblocks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveblocks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/liveblocks/security/liveblocks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liveblocks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liveblocks/security/liveblocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveblocks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/liveblocks/authentication/liveblocks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liveblocks-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://liveblocks.io
- group: start
  title: ''
  type: Portal
  url: https://liveblocks.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://liveblocks.io/docs
- group: start
  title: ''
  type: Signup
  url: https://liveblocks.io/signup
- group: start
  title: ''
  type: Login
  url: https://liveblocks.io/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://liveblocks.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://liveblocks.io/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/liveblocks/liveblocks
- group: build
  title: ''
  type: Examples
  url: https://liveblocks.io/examples
- group: operate
  title: ''
  type: ChangeLog
  url: https://liveblocks.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liveblocks.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveblocks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveblocks.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://liveblocks.io/support
- group: operate
  title: ''
  type: Community
  url: https://liveblocks.io/discord
- group: agent
  title: ''
  type: LlmsText
  url: https://liveblocks.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/liveblocks/terms/liveblocks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveblocks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveblocks/privacy/liveblocks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveblocks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liveblocks/compliance/liveblocks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liveblocks-compliance.yml
- group: other
  href: https://artifacts.apis.io/liveblocks/eligibility/liveblocks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveblocks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liveblocks/ai-preferences/liveblocks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liveblocks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liveblocks/data-license/liveblocks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liveblocks-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liveblocks/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liveblocks/liveblocks-plugin
created: '2026-05-23'
description: Liveblocks is a real-time collaboration platform that provides ready-made building blocks for multiplayer experiences, including presence, broadcast events, shared storage (LiveObject/LiveList/LiveMap), comments and threads, notifications, and Yjs-based collaborative documents. It exposes a public authorization endpoint, a server-side private REST API, and SDKs for React, JavaScript, Node.js, Python, Redux, Zustand, and Yjs.
finops:
- has_sources: true
  method: derived
  name: Liveblocks Finops
  primary_unit: month billed annually
  service_category: ''
  slug: liveblocks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liveblocks.png
layout: provider
modified: '2026-05-23'
name: Liveblocks
nav: Providers
network: true
overview: 'Liveblocks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Comments API, Storage API, Yjs API, and 11 more. Tagged areas include Real-Time, Collaboration, Multiplayer, Presence, and CRDT.


  The Liveblocks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Liveblocks'' developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, GitHub presence, and 26 more developer resources.'
plans:
- name: Liveblocks Plans Pricing
  plan_count: 4
  slug: liveblocks-plans-pricing
- name: Liveblocks Price Estimates
  plan_count: 0
  slug: liveblocks-price-estimates
random_paper: 30
rate_limits:
- limit_count: 2
  name: Liveblocks Rate Limits
  slug: liveblocks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Liveblocks API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 8
  slug: liveblocks-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.0
  coverage:
    artifact_dirs: 31
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 93.6
    contract_governance: 13.6
    contract_quality: 72.1
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 68.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/liveblocks/liveblocks-2026-06-20T184615.png
security:
- kind: authentication
  name: Liveblocks Authentication
  slug: liveblocks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Liveblocks Domain Security
  slug: liveblocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Liveblocks Vulnerability Disclosure
  slug: liveblocks-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Liveblocks Trust Center
  slug: liveblocks-trust-center
  summary_line: SOC 2, HIPAA
slug: liveblocks
tags:
- Real-Time
- Collaboration
- Multiplayer
- Presence
- CRDT
- Yjs
- Comments
- Threads
- Notification
- WebSocket
website: https://liveblocks.io
---
