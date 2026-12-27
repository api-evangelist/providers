---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Mattermost Agentic Access
  operation_count: 43
  slug: mattermost-agentic-access
  summary_line: 43 operations · 26 acting
api_count: 1
apis:
- description: REST API v4 for managing users, teams, channels, posts, threads, files, integrations, plugins, webhooks, slash commands, and OAuth applications. Authentication uses Personal Access Tokens or session t
  name: Mattermost REST API
  slug: rest-api
- description: Real-time WebSocket event stream for Mattermost v4. Clients connect to /api/v4/websocket, authenticate via cookie, Authorization header, or an authentication_challenge action, and receive event envelo
  name: Mattermost WebSocket API
  slug: websocket-api
- baseURL: https://your-mattermost-server.com/api/v4
  baseurl_source: declared
  description: The Channels API from Mattermost — 7 operation(s) for channels.
  name: Mattermost Channels API
  phrasing_intents:
  - id: getChannels
    intent: List all channels (sysadmin)
    question: Which channels exist across the whole Mattermost server?
  - id: postChannels
    intent: Create a channel
    question: How do I create a new public or private channel?
  - id: getChannelsByChannelId
    intent: Get a channel
    question: What are the details of one channel?
  - id: putChannelsByChannelId
    intent: Update a channel
    question: How do I rename a channel or change its purpose?
  - id: deleteChannelsByChannelId
    intent: Archive a channel
    question: How do I archive a channel?
  - id: postChannelsDirect
    intent: Create a direct message channel
    question: How do I create a direct message channel between two users?
  - id: postChannelsGroup
    intent: Create a group message channel
    question: How do I create a group message channel for several users?
  - id: getChannelsByChannelIdMembers
    intent: List members of a channel
    question: Who are the members of a channel?
  phrasing_ops: 11
  slug: mattermost-channels-api
- baseURL: https://your-mattermost-server.com/api/v4
  baseurl_source: declared
  description: The Posts API from Mattermost — 9 operation(s) for posts.
  name: Mattermost Posts API
  phrasing_intents:
  - id: getChannelsByChannelIdPosts
    intent: List posts in a channel
    question: What messages have been posted in a channel recently?
  - id: postPosts
    intent: Post a message in a channel
    question: How do I post a message in a Mattermost channel?
  - id: postPostsEphemeral
    intent: Send an ephemeral post
    question: Can I post a message that only the sender sees?
  - id: getPostsByPostId
    intent: Get a post
    question: What does a specific post say?
  - id: putPostsByPostId
    intent: Edit a post
    question: How do I edit a post I already sent?
  - id: deletePostsByPostId
    intent: Delete a post
    question: How do I delete a post from a channel?
  - id: putPostsByPostIdPatch
    intent: Patch a post's text
    question: Can I change just part of a post's text?
  - id: getPostsByPostIdThread
    intent: Get a thread
    question: What replies are in a thread?
  phrasing_ops: 11
  slug: mattermost-posts-api
- baseURL: https://your-mattermost-server.com/api/v4
  baseurl_source: declared
  description: The Teams API from Mattermost — 6 operation(s) for teams.
  name: Mattermost Teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams
    question: Which teams exist on my Mattermost server?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team?
  - id: getTeamsByTeamId
    intent: Get a team
    question: What are the details of one team?
  - id: putTeamsByTeamId
    intent: Update a team's details
    question: How do I rename a team or change its allowed domains?
  - id: deleteTeamsByTeamId
    intent: Soft delete a team
    question: How do I delete a team?
  - id: putTeamsByTeamIdPatch
    intent: Patch a team
    question: Can I change just one field of a team without resending the rest?
  - id: postTeamsSearch
    intent: Search teams by name
    question: Which teams match a search term?
  - id: getTeamsByTeamIdMembers
    intent: List a team's members
    question: Who belongs to a given team?
  phrasing_ops: 10
  slug: mattermost-teams-api
- baseURL: https://your-mattermost-server.com/api/v4
  baseurl_source: declared
  description: The Users API from Mattermost — 8 operation(s) for users.
  name: Mattermost Users API
  phrasing_intents:
  - id: postUsersLogin
    intent: Log in to Mattermost
    question: How do I log in to Mattermost with a username and password?
  - id: postUsersLogout
    intent: End my Mattermost session
    question: How do I log myself out of Mattermost?
  - id: getUsers
    intent: List Mattermost users
    question: Which users are on my Mattermost server?
  - id: postUsers
    intent: Create a user
    question: How do I create a new user on Mattermost?
  - id: getUsersByUserId
    intent: Get a user
    question: What are the details of a specific user?
  - id: putUsersByUserId
    intent: Update a user's profile
    question: How do I change a user's email or name?
  - id: deleteUsersByUserId
    intent: Deactivate a user
    question: How do I deactivate a user account?
  - id: putUsersByUserIdPatch
    intent: Partially update a user
    question: Can I change just a user's email without resending their full profile?
  phrasing_ops: 11
  slug: mattermost-users-api
artifact_total: 19
asyncapis:
- description: Mattermost's WebSocket API delivers real-time events from a Mattermost server to authenticated clients and accepts a small set of WebSocket actions for client-to-server interaction. A client opens a s
  name: Mattermost WebSocket API
  slug: mattermost-asyncapi
collections:
- collection_type: open
  name: Mattermost REST Channels API
  slug: open-mattermost-channels-api
- collection_type: open
  name: Mattermost REST Channels Posts API
  slug: open-mattermost-posts-api
- collection_type: open
  name: Mattermost REST Channels Teams API
  slug: open-mattermost-teams-api
- collection_type: open
  name: Mattermost REST Channels Users API
  slug: open-mattermost-users-api
- collection_type: open
  name: Mattermost REST API
  slug: open-mattermost
common:
- group: other
  href: https://artifacts.apis.io/mattermost/capabilities/mattermost-capability-edges.yml
  title: Mattermost Business Capability Map
  type: CapabilityMap
  url: capabilities/mattermost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mattermost/agentic-access/mattermost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mattermost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mattermost/security/mattermost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mattermost-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mattermost/security/mattermost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mattermost-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mattermost/security/mattermost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattermost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mattermost/authentication/mattermost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mattermost-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mattermost
- group: company
  title: ''
  type: Website
  url: https://mattermost.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mattermost.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mattermost.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mattermost
- group: start
  title: ''
  type: Signup
  url: https://mattermost.com/sign-up/
- group: commercial
  title: ''
  type: Pricing
  url: https://mattermost.com/pricing/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/mattermost/mmctl-mcp
- group: company
  title: ''
  type: Blog
  url: https://mattermost.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/mattermost/compliance/mattermost-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mattermost-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-plugin-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-plugin-boards
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-plugin-playbooks
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-plugin-cursor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-plugin-academy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mattermost/mattermost-ai-marketplace
created: '2026-05-11'
description: Mattermost is an open-source collaboration platform for technical teams that combines secure team messaging, workflow automation, voice/video calling, and integrations as a self-hosted Slack alternative. The Mattermost REST API exposes full programmatic control over users, teams, channels, posts, files, integrations, plugins, and webhooks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mattermost.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-29'
name: Mattermost
nav: Providers
network: true
overview: 'Mattermost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including WebSocket API, Channels API, Posts API, and 3 more. Tagged areas include Messaging, Collaboration, Team Chat, Open Source, and DevOps.


  The Mattermost catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mattermost''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Mattermost — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: mattermost-asyncapi-spectral-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 11.4
    contract_quality: 52.9
    developer_ergonomics: 45.8
    discoverability: 65.0
    operational_transparency: 14.3
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mattermost/mattermost-2026-06-20T185042.png
security:
- kind: authentication
  name: Mattermost Authentication
  slug: mattermost-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mattermost Domain Security
  slug: mattermost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mattermost Vulnerability Disclosure
  slug: mattermost-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mattermost Trust Center
  slug: mattermost-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: mattermost
tags:
- Messaging
- Collaboration
- Team Chat
- Open Source
- DevOps
- Self-Hosted
- Real-Time
website: https://mattermost.com
---
