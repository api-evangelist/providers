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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Lemmy Agentic Access
  operation_count: 52
  slug: lemmy-agentic-access
  summary_line: 52 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: User account management and settings
  name: Lemmy Account API
  phrasing_intents:
  - id: getMyUser
    intent: Get my account profile
    question: What are my own profile settings on Lemmy?
  - id: deleteAccount
    intent: Delete my account
    question: How do I permanently delete my Lemmy account?
  - id: getUnreadCounts
    intent: Count unread notifications
    question: How many unread notifications, messages and mentions do I have?
  - id: saveUserSettings
    intent: Update my profile settings
    question: How do I change my theme or default sort on Lemmy?
  - id: listNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: markAllNotificationsRead
    intent: Mark all notifications read
    question: How do I clear all my unread notifications at once?
  phrasing_ops: 6
  slug: lemmy-account-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Administrative actions
  name: Lemmy Admin API
  phrasing_intents:
  - id: addAdmin
    intent: Grant or revoke admin privileges
    question: How do I make a moderator an admin on my Lemmy instance?
  - id: banFromSite
    intent: Ban or unban a user from the instance
    question: How do I ban a spammer from my Lemmy instance?
  phrasing_ops: 2
  slug: lemmy-admin-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Account registration, login, and password management
  name: Lemmy Authentication API
  phrasing_intents:
  - id: register
    intent: Register a Lemmy account
    question: How do I create a new user account on a Lemmy instance?
  - id: login
    intent: Log in and get a JWT token
    question: How do I authenticate to a Lemmy instance and get a JWT?
  - id: logout
    intent: Invalidate the current JWT token
    question: How do I sign out of my Lemmy account?
  - id: resetPassword
    intent: Send a password reset email
    question: How do I get a password reset link sent to my email?
  - id: changePassword
    intent: Change my account password
    question: How do I change my Lemmy password?
  phrasing_ops: 5
  slug: lemmy-authentication-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Creating and managing comments
  name: Lemmy Comment API
  phrasing_intents:
  - id: getComment
    intent: Get a comment by ID
    question: How do I fetch a single comment from Lemmy by its ID?
  - id: createComment
    intent: Post a comment on a post
    question: How do I reply to a post with a comment?
  - id: editComment
    intent: Edit a comment
    question: Can I edit a comment I posted?
  - id: deleteComment
    intent: Delete or restore a comment
    question: How do I delete a comment I posted?
  - id: listComments
    intent: List comments on a post
    question: What comments have been posted on a post?
  - id: likeComment
    intent: Vote on a comment
    question: How do I upvote or downvote a comment?
  - id: saveComment
    intent: Save or unsave a comment
    question: How do I bookmark a comment for later?
  - id: createCommentReport
    intent: Report a comment
    question: How do I report a comment to the instance moderators?
  phrasing_ops: 8
  slug: lemmy-comment-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Community management and discovery
  name: Lemmy Community API
  phrasing_intents:
  - id: getCommunity
    intent: Get a community's details
    question: What are the details of a Lemmy community?
  - id: createCommunity
    intent: Create a new community
    question: How do I create a new community on my Lemmy instance?
  - id: editCommunity
    intent: Edit a community's settings
    question: How do I rename or change the description of a community?
  - id: deleteCommunity
    intent: Delete a community
    question: How do I delete a community I created?
  - id: listCommunities
    intent: List communities
    question: Which communities exist on this Lemmy instance?
  - id: followCommunity
    intent: Follow or unfollow a community
    question: How do I subscribe to a community?
  - id: getRandomCommunity
    intent: Get a random community
    question: Can I get a random community from the instance?
  phrasing_ops: 7
  slug: lemmy-community-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: ActivityPub federation and cross-instance operations
  name: Lemmy Federation API
  phrasing_intents:
  - id: resolveObject
    intent: Fetch a remote federated object by URL
    question: How do I fetch a remote ActivityPub object so my instance caches it?
  - id: getFederatedInstances
    intent: List federated instances
    question: Which instances does this Lemmy instance federate with?
  phrasing_ops: 2
  slug: lemmy-federation-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Image upload and retrieval
  name: Lemmy Images API
  phrasing_intents:
  - id: uploadImage
    intent: Upload an image file
    question: How do I upload a photo to store on my Lemmy instance?
  - id: getImage
    intent: Get an uploaded image
    question: How do I retrieve an image I uploaded by its filename?
  - id: imageProxy
    intent: Proxy an external image
    question: How do I proxy an external image through the instance?
  phrasing_ops: 3
  slug: lemmy-images-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: User notifications and alerts
  name: Lemmy Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my notifications
    question: What notifications have I received on Lemmy?
  - id: markAllNotificationsRead
    intent: Mark all notifications read
    question: How do I mark every pending notification as read?
  phrasing_ops: 2
  slug: lemmy-notifications-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: User profiles and discovery
  name: Lemmy Person API
  phrasing_intents:
  - id: getPerson
    intent: Get a user's profile
    question: What profile details can I see for a Lemmy user?
  - id: listPersons
    intent: List users on the instance
    question: Who are the users on this Lemmy instance?
  phrasing_ops: 2
  slug: lemmy-person-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Creating and managing posts
  name: Lemmy Post API
  phrasing_intents:
  - id: getPost
    intent: Get a post by ID
    question: How do I fetch a single post by its ID?
  - id: createPost
    intent: Create a post in a community
    question: How do I submit a link post to a community?
  - id: editPost
    intent: Edit a post
    question: How do I change the title or URL of a post I created?
  - id: deletePost
    intent: Delete or restore a post
    question: How do I delete a post I posted?
  - id: listPosts
    intent: List posts
    question: What posts are showing up on the front page?
  - id: likePost
    intent: Vote on a post
    question: How do I upvote or downvote a post?
  - id: savePost
    intent: Save or unsave a post
    question: How do I bookmark a post to read later?
  - id: createPostReport
    intent: Report a post to moderators
    question: How do I report a post for spam or abuse?
  phrasing_ops: 8
  slug: lemmy-post-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Direct messaging between users
  name: Lemmy Private Messages API
  phrasing_intents:
  - id: createPrivateMessage
    intent: Send a private message
    question: How do I send a direct message to another Lemmy user?
  - id: editPrivateMessage
    intent: Edit a private message
    question: Can I edit the content of a private message I sent?
  - id: deletePrivateMessage
    intent: Delete a private message
    question: Can I delete a private message I sent?
  phrasing_ops: 3
  slug: lemmy-private-messages-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Content reporting and moderation
  name: Lemmy Reports API
  phrasing_intents:
  - id: createPostReport
    intent: Report a post to moderators
    question: How do I report a post for breaking the rules?
  - id: createCommentReport
    intent: Report a comment to moderators
    question: How do I report a comment on a post?
  - id: listReports
    intent: List content reports
    question: What reports have been filed on my instance?
  phrasing_ops: 3
  slug: lemmy-reports-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Search across posts, comments, communities, and users
  name: Lemmy Search API
  phrasing_intents:
  - id: search
    intent: Search posts, comments, communities and users
    question: How do I search the Lemmy network for a keyword?
  phrasing_ops: 1
  slug: lemmy-search-api
- baseURL: https://lemmy.world/api/v4
  baseurl_source: declared
  description: Site-level information and configuration
  name: Lemmy Site API
  phrasing_intents:
  - id: getSite
    intent: Get site information
    question: What is my instance's name, description and sidebar?
  - id: createSite
    intent: Create the site (initial setup)
    question: How do I set up a new Lemmy instance for the first time?
  - id: editSite
    intent: Edit site settings
    question: How do I turn off downvotes site-wide?
  - id: getModLog
    intent: Get the moderation log
    question: What has been done to a particular user or community?
  - id: getFederatedInstances
    intent: List federated instances
    question: Which instances does this instance federate with?
  phrasing_ops: 5
  slug: lemmy-site-api
artifact_total: 47
collections:
- collection_type: open
  name: Lemmy REST Account API
  slug: open-lemmy-account-api
- collection_type: open
  name: Lemmy REST Account Admin API
  slug: open-lemmy-admin-api
- collection_type: open
  name: Lemmy REST Account Authentication API
  slug: open-lemmy-authentication-api
- collection_type: open
  name: Lemmy REST Account Comment API
  slug: open-lemmy-comment-api
- collection_type: open
  name: Lemmy REST Account Community API
  slug: open-lemmy-community-api
- collection_type: open
  name: Lemmy REST Account Federation API
  slug: open-lemmy-federation-api
- collection_type: open
  name: Lemmy REST Account Images API
  slug: open-lemmy-images-api
- collection_type: open
  name: Lemmy REST Account Notifications API
  slug: open-lemmy-notifications-api
- collection_type: open
  name: Lemmy REST Account Person API
  slug: open-lemmy-person-api
- collection_type: open
  name: Lemmy REST Account Post API
  slug: open-lemmy-post-api
- collection_type: open
  name: Lemmy REST Account Private Messages API
  slug: open-lemmy-private-messages-api
- collection_type: open
  name: Lemmy REST Account Reports API
  slug: open-lemmy-reports-api
- collection_type: open
  name: Lemmy REST Account Search API
  slug: open-lemmy-search-api
- collection_type: open
  name: Lemmy REST Account Site API
  slug: open-lemmy-site-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://join-lemmy.org/docs/users/01-getting-started.html
- group: design
  href: https://artifacts.apis.io/lemmy/rules/lemmy-rules.yml
  title: ''
  type: Spectral
  url: rules/lemmy-rules.yml
- group: design
  href: https://artifacts.apis.io/lemmy/rules/lemmy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lemmy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lemmy/json-ld/lemmy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lemmy-context.jsonld
- group: agent
  href: https://artifacts.apis.io/lemmy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lemmy/data-model/lemmy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lemmy-data-model.yml
- group: design
  href: https://artifacts.apis.io/lemmy/errors/lemmy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lemmy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lemmy/conformance/lemmy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemmy-conformance.yml
- group: other
  href: https://artifacts.apis.io/lemmy/overlays/lemmy-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lemmy-account-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/lemmy/well-known/lemmy-lemmy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lemmy-lemmy-security.txt
- group: agent
  href: https://artifacts.apis.io/lemmy/well-known/lemmy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemmy-well-known.yml
- group: other
  href: https://artifacts.apis.io/lemmy/hosts/lemmy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemmy-hosts.yml
- group: build
  href: https://artifacts.apis.io/lemmy/integrations/lemmy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lemmy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lemmy/vendors/lemmy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lemmy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://join-lemmy.org/news
- group: other
  href: https://artifacts.apis.io/lemmy/capabilities/lemmy-capability-edges.yml
  title: Lemmy Business Capability Map
  type: CapabilityMap
  url: capabilities/lemmy-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/LemmyNet/lemmy/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/LemmyNet/lemmy/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/LemmyNet/lemmy/blob/main/.github/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/lemmy/agentic-access/lemmy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lemmy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lemmy/security/lemmy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemmy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lemmy/authentication/lemmy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lemmy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LemmyNet
- group: company
  title: ''
  type: Website
  url: https://join-lemmy.org
- group: docs
  title: ''
  type: Documentation
  url: https://join-lemmy.org/docs/
- group: commercial
  title: ''
  type: License
  url: https://github.com/LemmyNet/lemmy/blob/main/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://join-lemmy.org/news/
- group: operate
  href: https://artifacts.apis.io/lemmy/rate-limits/lemmy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lemmy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lemmy/plans/lemmy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemmy-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/lemmy/finops/lemmy-finops.yml
  title: ''
  type: FinOps
  url: finops/lemmy-finops.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/LemmyNet/lemmy
- group: other
  title: ''
  type: ActivityPub
  url: https://www.w3.org/TR/activitypub/
created: '2026-06-13'
description: Lemmy is a free, open-source, self-hostable federated link aggregator and discussion platform built as a Reddit alternative. It exposes a versioned REST API at /api/v4/ for creating posts, commenting, managing communities, voting, searching, and administering instances. Lemmy federates across the Fediverse using the ActivityPub protocol, allowing users on different Lemmy instances and compatible platforms (Mastodon, PeerTube, Friendica) to interact without a central server. Each instance operator configures their own rate limits; default limits include 50 comments per 10 minutes, 100 searches per 10 minutes, and 5 new registrations per day. Authentication uses JWT bearer tokens obtained via the login endpoint. The software is licensed under AGPL-3.0 and written in Rust with an Actix web framework backend.
examples:
- key_count: 4
  name: Create Post
  slug: create-post
- key_count: 5
  name: Login
  slug: login
- key_count: 4
  name: Search
  slug: search
finops:
- has_sources: true
  method: generated
  name: Lemmy Finops
  primary_unit: ''
  service_category: Social Network Data
  slug: lemmy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lemmy.png
json_schemas:
- name: Comment
  property_count: 13
  slug: comment
- name: Community
  property_count: 17
  slug: community
- name: Post
  property_count: 21
  slug: post
jsonld:
- class_count: 34
  name: Lemmy Context
  property_count: 34
  slug: lemmy-context
layout: provider
modified: '2026-06-13'
name: Lemmy
nav: Providers
network: true
overview: 'Lemmy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Admin API, Authentication API, and 11 more. Tagged areas include Community, Federated, Fediverse, Link Aggregator, and Open Source.


  The Lemmy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Lemmy''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 28 more developer resources.'
plans:
- name: Lemmy Plans Pricing
  plan_count: 3
  slug: lemmy-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Lemmy Rate Limits
  slug: lemmy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lemmy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lemmy-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Lemmy API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 6
  slug: lemmy-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    - against: base
      contribution: -1.59
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.93
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 79.0
    developer_ergonomics: 17.9
    discoverability: 78.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 25.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lemmy/lemmy-2026-06-20T184415.png
security:
- kind: authentication
  name: Lemmy Authentication
  slug: lemmy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lemmy Domain Security
  slug: lemmy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: lemmy-check-unread-notifications
  slug: lemmy-check-unread-notifications
  url: https://artifacts.apis.io/lemmy/skills/lemmy-check-unread-notifications.md
- name: lemmy-comment-create-edit-delete
  slug: lemmy-comment-create-edit-delete
  url: https://artifacts.apis.io/lemmy/skills/lemmy-comment-create-edit-delete.md
- name: lemmy-list-and-get-community
  slug: lemmy-list-and-get-community
  url: https://artifacts.apis.io/lemmy/skills/lemmy-list-and-get-community.md
- name: lemmy-notifications-mark-read
  slug: lemmy-notifications-mark-read
  url: https://artifacts.apis.io/lemmy/skills/lemmy-notifications-mark-read.md
slug: lemmy
tags:
- Community
- Federated
- Fediverse
- Link Aggregator
- Open Source
- Social Network
website: https://join-lemmy.org
---
