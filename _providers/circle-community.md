---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Circle Agentic Access
  operation_count: 69
  slug: circle-community-agentic-access
  summary_line: 69 operations · 38 acting
api_count: 1
apis:
- baseURL: wss://app.circle.so/cable
  baseurl_source: declared
  description: Beta ActionCable (Rails) WebSocket surface for realtime chat and notifications, connected at wss://app.circle.so/cable with a member Bearer access token and a whitelisted Origin header. Exposes a Noti
  name: Circle Realtime WebSocket API
  slug: circle-community-realtime-websocket-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Course sections, lessons, and progress.
  name: Circle Admin - Courses API
  phrasing_intents:
  - id: getApiAdminV2CourseSections
    intent: List course sections
    question: What sections make up a course?
  - id: postApiAdminV2CourseSections
    intent: Create a course section
    question: How do I add a new section to a course?
  - id: getApiAdminV2CourseLessons
    intent: List course lessons
    question: Which lessons are in a course?
  - id: postApiAdminV2CourseLessons
    intent: Create a course lesson
    question: How do I add a lesson to a course?
  - id: getApiAdminV2CourseLessonsById
    intent: Get a course lesson
    question: What is the title and content of one lesson?
  - id: patchApiAdminV2CourseLessonsById
    intent: Update a course lesson
    question: How do I edit the title or content of a lesson?
  - id: deleteApiAdminV2CourseLessonsById
    intent: Delete a course lesson
    question: How do I remove a lesson from a course?
  - id: putApiAdminV2CourseLessonProgress
    intent: Set a member's course progress
    question: How do I mark a member's progress on a course lesson?
  phrasing_ops: 8
  slug: circle-community-admin-courses-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Events and event attendees.
  name: Circle Admin - Events API
  phrasing_intents:
  - id: getApiAdminV2Events
    intent: List events
    question: What events have been created in my Circle community?
  - id: postApiAdminV2Events
    intent: Create an event
    question: How do I create a new event for my community?
  - id: getApiAdminV2EventsById
    intent: Retrieve an event
    question: How do I look up one event by its ID?
  - id: putApiAdminV2EventsById
    intent: Update an event
    question: How do I edit an existing event?
  - id: deleteApiAdminV2EventsById
    intent: Delete an event
    question: How do I delete an event I no longer need?
  - id: getApiAdminV2EventAttendees
    intent: List event attendees
    question: Who is signed up for my events?
  - id: postApiAdminV2EventAttendees
    intent: Add an event attendee
    question: How do I add someone to an event?
  - id: deleteApiAdminV2EventAttendees
    intent: Remove an event attendee
    question: How do I remove someone from an event?
  phrasing_ops: 8
  slug: circle-community-admin-events-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Admin-authenticated community member management.
  name: Circle Admin - Members API
  phrasing_intents:
  - id: getApiAdminV2CommunityMembers
    intent: List community members
    question: Who are the members of my Circle community?
  - id: postApiAdminV2CommunityMembers
    intent: Invite or create a community member
    question: How do I invite a new member to my community?
  - id: getApiAdminV2CommunityMembersSearch
    intent: Search community members
    question: Can I search members by name or email?
  - id: getApiAdminV2CommunityMembersById
    intent: Retrieve a community member
    question: What are the details of one community member?
  - id: putApiAdminV2CommunityMembersById
    intent: Update a community member
    question: Can I change a member's profile details?
  - id: deleteApiAdminV2CommunityMembersById
    intent: Delete a community member
    question: How do I remove a member from my community?
  - id: putApiAdminV2CommunityMembersByIdBanMember
    intent: Ban a community member
    question: How do I ban a member from the community?
  - id: getApiAdminV2MemberTags
    intent: List member tags
    question: What tags are used on members?
  phrasing_ops: 12
  slug: circle-community-admin-members-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Posts, comments, and topics.
  name: Circle Admin - Posts API
  phrasing_intents:
  - id: getApiAdminV2Posts
    intent: List posts
    question: Which posts are published on my Circle site?
  - id: postApiAdminV2Posts
    intent: Create a post
    question: How do I create a new post for my members?
  - id: getApiAdminV2PostsById
    intent: Retrieve a post
    question: How do I fetch one post by its ID?
  - id: putApiAdminV2PostsById
    intent: Update or move a post
    question: Can I edit an existing post?
  - id: deleteApiAdminV2PostsById
    intent: Delete a post
    question: How do I delete a post?
  - id: getApiAdminV2PostsByPostIdSummary
    intent: Get an AI summary of a post
    question: Can Circle generate a short summary of a long post?
  - id: getApiAdminV2Comments
    intent: List all comments
    question: Which comments have been posted in the community?
  - id: postApiAdminV2Comments
    intent: Create a comment
    question: How do I add a comment to a post?
  phrasing_ops: 12
  slug: circle-community-admin-posts-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Spaces, space groups, and their memberships.
  name: Circle Admin - Spaces API
  phrasing_intents:
  - id: getApiAdminV2Spaces
    intent: List spaces
    question: Which spaces exist in my Circle admin?
  - id: postApiAdminV2Spaces
    intent: Create a space
    question: How do I create a new space?
  - id: getApiAdminV2SpacesById
    intent: Retrieve a space
    question: How do I look up one space by ID?
  - id: putApiAdminV2SpacesById
    intent: Update a space
    question: Can I rename or edit an existing space?
  - id: deleteApiAdminV2SpacesById
    intent: Delete a space
    question: How do I delete a space?
  - id: getApiAdminV2SpaceGroups
    intent: List space groups
    question: Which space groups are set up?
  - id: postApiAdminV2SpaceGroups
    intent: Create a space group
    question: How do I create a space group?
  - id: getApiAdminV2SpaceMembers
    intent: List space members
    question: Who are the members of my spaces?
  phrasing_ops: 10
  slug: circle-community-admin-spaces-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Member JWT token exchange for the Headless Member API.
  name: Circle Headless - Auth API
  phrasing_intents:
  - id: postApiV1HeadlessAuthToken
    intent: Exchange a headless auth token for a member JWT
    question: How do I turn a headless auth token into a member access token?
  phrasing_ops: 1
  slug: circle-community-headless-auth-api
- baseURL: https://app.circle.so/api/admin/v2
  baseurl_source: declared
  description: Member-authenticated experience endpoints.
  name: Circle Headless - Member API
  phrasing_intents:
  - id: getApiHeadlessV1Home
    intent: Get the member home feed
    question: What's on my Circle member home feed?
  - id: getApiHeadlessV1Spaces
    intent: List spaces visible to the member
    question: Which Circle spaces can I see?
  - id: postApiHeadlessV1SpacesByIdJoin
    intent: Join a Circle space
    question: How do I join a Circle space?
  - id: getApiHeadlessV1SpacesBySpaceIdPosts
    intent: List posts in a space
    question: What posts are in a Circle space?
  - id: postApiHeadlessV1SpacesBySpaceIdPosts
    intent: Create a post in a space
    question: How do I post in a Circle space?
  - id: getApiHeadlessV1PostsByPostIdComments
    intent: List comments on a post
    question: What comments have been left on a post?
  - id: postApiHeadlessV1PostsByPostIdComments
    intent: Comment on a post
    question: How do I reply to a post?
  - id: postApiHeadlessV1PostsByPostIdUserLikes
    intent: Like a post
    question: How do I like a post?
  phrasing_ops: 18
  slug: circle-community-headless-member-api
artifact_total: 32
asyncapis:
- description: Circle exposes a documented public WebSocket API for realtime chat and notifications, in beta for customers on the Business plan and above. The transport is ActionCable (Rails' WebSocket framework), a
  name: Circle Realtime WebSocket API (Beta)
  slug: circle-community-asyncapi
collections:
- collection_type: open
  name: Circle Developer Platform Admin - Courses API
  slug: open-circle-community-admin-courses-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Admin - Events API
  slug: open-circle-community-admin-events-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Admin - Members API
  slug: open-circle-community-admin-members-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Admin - Posts API
  slug: open-circle-community-admin-posts-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Admin - Spaces API
  slug: open-circle-community-admin-spaces-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Headless - Auth API
  slug: open-circle-community-headless-auth-api
- collection_type: open
  name: Circle Developer Platform Admin - Courses Headless - Member API
  slug: open-circle-community-headless-member-api
- collection_type: open
  name: Circle Developer Platform API
  slug: open-circle-community
common:
- group: design
  href: https://artifacts.apis.io/circle-community/rules/circle-community-rules.yml
  title: ''
  type: Spectral
  url: rules/circle-community-rules.yml
- group: design
  href: https://artifacts.apis.io/circle-community/rules/circle-community-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/circle-community-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/circle-community/json-ld/circle-community-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/circle-community-context.jsonld
- group: design
  href: https://artifacts.apis.io/circle-community/vocabulary/circle-community-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/circle-community-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/circle-community/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/circle-community/data-model/circle-community-data-model.yml
  title: ''
  type: DataModel
  url: data-model/circle-community-data-model.yml
- group: design
  href: https://artifacts.apis.io/circle-community/conformance/circle-community-conformance.yml
  title: ''
  type: Conformance
  url: conformance/circle-community-conformance.yml
- group: other
  href: https://artifacts.apis.io/circle-community/overlays/circle-community-admin-courses-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/circle-community-admin-courses-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/circle-community/llms/circle-community-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/circle-community-llms.txt
- group: agent
  href: https://artifacts.apis.io/circle-community/mcp/circle-community-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/circle-community-mcp.yml
- group: agent
  href: https://artifacts.apis.io/circle-community/well-known/circle-community-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circle-community-well-known.yml
- group: other
  href: https://artifacts.apis.io/circle-community/hosts/circle-community-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circle-community-hosts.yml
- group: build
  href: https://artifacts.apis.io/circle-community/integrations/circle-community-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/circle-community-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/circle-community/vendors/circle-community-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circle-community-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.circle.so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://circle.so/terms
- group: operate
  title: ''
  type: Support
  url: https://help.circle.so/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.circle.so/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circle.so/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://circle.so/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.circle.so/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.circle.so/p/audience/onboarding
- group: other
  href: https://artifacts.apis.io/circle-community/capabilities/circle-community-capability-edges.yml
  title: Circle Business Capability Map
  type: CapabilityMap
  url: capabilities/circle-community-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://circle.so/blog
- group: other
  href: https://artifacts.apis.io/circle-community/vendor-facets/circle-community-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/circle-community-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/circle-community/agentic-access/circle-community-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/circle-community-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/circle-community/security/circle-community-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circle-community-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/circle-community/authentication/circle-community-authentication.yml
  title: ''
  type: Authentication
  url: authentication/circle-community-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/circleco
- group: company
  title: ''
  type: Website
  url: https://circle.so
- group: docs
  title: ''
  type: Documentation
  url: https://api.circle.so
- group: commercial
  href: https://artifacts.apis.io/circle-community/plans/circle-community-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/circle-community-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/circle-community/rate-limits/circle-community-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/circle-community-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/circle-community/finops/circle-community-finops.yml
  title: ''
  type: FinOps
  url: finops/circle-community-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://circle.so/.well-known/agent-skills/index.json
created: '2026-07-05'
description: 'Circle (circle.so) is an all-in-one community platform for creators, coaches, and brands - hosting discussions, courses, events, live streams, memberships, paywalls, and chat under a single branded space. This is the community software company at circle.so, NOT the USDC / stablecoin financial-services company. Circle exposes a documented public developer platform: an admin-authenticated Admin API (V2) for automations, migrations, and bulk administration; a Headless offering (Member API plus Auth API) for embedding Circle features into your own website or app via member-scoped JWT tokens; and a beta ActionCable WebSocket surface for realtime chat and notifications. API access is plan-gated to the Business plan and above.'
finops:
- has_sources: true
  method: generated
  name: Circle Finops
  primary_unit: ''
  service_category: Community and Collaboration
  slug: circle-community-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/circle-community.png
json_schemas:
- name: HeadlessAuthToken
  property_count: 6
  slug: circle-community-headless-auth-token
jsonld:
- class_count: 1
  name: Circle Community Context
  property_count: 6
  slug: circle-community-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.circle.so over HTTP.
  name: Circle MCP Server
  slug: circle-community
modified: '2026-10-06'
name: Circle
nav: Providers
network: true
overview: 'Circle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Realtime WebSocket API, Admin - Courses API, Admin - Events API, and 5 more. Tagged areas include Community, Creators, Courses, Membership, and Event.


  The Circle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Circle''s developer surface includes support, pricing, getting-started guide, engineering blog, authentication, documentation, and 29 more developer resources.'
plans:
- name: Circle Plans Pricing
  plan_count: 4
  slug: circle-community-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Circle Rate Limits
  slug: circle-community-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Circle — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: circle-community-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Circle API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: circle-community-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/circle-community/circle-community-2026-07-25T205412.png
security:
- kind: authentication
  name: Circle Authentication
  slug: circle-community-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Circle Domain Security
  slug: circle-community-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: circle-community-admin-courses-set-lesson-progress
  slug: circle-community-admin-courses-set-lesson-progress
  url: https://artifacts.apis.io/circle-community/skills/circle-community-admin-courses-set-lesson-progress.md
- name: circle-community-admin-members-invite-and-list
  slug: circle-community-admin-members-invite-and-list
  url: https://artifacts.apis.io/circle-community/skills/circle-community-admin-members-invite-and-list.md
- name: circle-community-admin-spaces-create-and-add-members
  slug: circle-community-admin-spaces-create-and-add-members
  url: https://artifacts.apis.io/circle-community/skills/circle-community-admin-spaces-create-and-add-members.md
- name: circle-community-create-event-with-attendees
  slug: circle-community-create-event-with-attendees
  url: https://artifacts.apis.io/circle-community/skills/circle-community-create-event-with-attendees.md
slug: circle-community
tags:
- Community
- Creators
- Courses
- Membership
- Event
- Chat
- Community Platform
- Real-Time
website: https://circle.so
---
