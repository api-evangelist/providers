---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pocket Worlds Agentic Access
  operation_count: 11
  slug: pocket-worlds-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 2
apis:
- description: Realtime websocket API that lets bots join Highrise rooms and interact with players, authenticated with a bot API token generated in the Highrise Create Portal. Pocket Worlds ships the official Python
  name: Highrise Bot API
  slug: highrise-bot-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The conversations API from Pocket Worlds, for conversations.
  name: Pocket Worlds Conversations API
  slug: pocket-worlds-conversations-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The grabs API from Pocket Worlds, for grabs.
  name: Pocket Worlds Grabs API
  slug: pocket-worlds-grabs-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The items API from Pocket Worlds, for items.
  name: Pocket Worlds Items API
  slug: pocket-worlds-items-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The posts API from Pocket Worlds, for posts.
  name: Pocket Worlds Posts API
  slug: pocket-worlds-posts-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The rooms API from Pocket Worlds, for rooms.
  name: Pocket Worlds Rooms API
  slug: pocket-worlds-rooms-api
- baseURL: https://webapi.highrise.game
  baseurl_source: declared
  description: The users API from Pocket Worlds, for users.
  name: Pocket Worlds Users API
  slug: pocket-worlds-users-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/pocket-worlds/agentic-access/pocket-worlds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pocket-worlds-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pocket-worlds/rate-limits/pocket-worlds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocket-worlds-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pocket-worlds/rules/pocket-worlds-rules.yml
  title: ''
  type: Spectral
  url: rules/pocket-worlds-rules.yml
- group: design
  href: https://artifacts.apis.io/pocket-worlds/json-ld/pocket-worlds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pocket-worlds-context.jsonld
- group: design
  href: https://artifacts.apis.io/pocket-worlds/vocabulary/pocket-worlds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pocket-worlds-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pocket-worlds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pocket-worlds/data-model/pocket-worlds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pocket-worlds-data-model.yml
- group: design
  href: https://artifacts.apis.io/pocket-worlds/conventions/pocket-worlds-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocket-worlds-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pocket-worlds/authentication/pocket-worlds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocket-worlds-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://highrise.game/issues
- group: design
  href: https://artifacts.apis.io/pocket-worlds/lifecycle/pocket-worlds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pocket-worlds-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pocket-worlds/conformance/pocket-worlds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocket-worlds-conformance.yml
- group: other
  href: https://artifacts.apis.io/pocket-worlds/overlays/pocket-worlds-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pocket-worlds-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pocket-worlds/hosts/pocket-worlds-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocket-worlds-hosts.yml
- group: other
  href: https://artifacts.apis.io/pocket-worlds/vendors/pocket-worlds-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocket-worlds-vendors.yml
- group: build
  href: https://artifacts.apis.io/pocket-worlds/packages/pocket-worlds-packages.yml
  title: ''
  type: SDKs
  url: packages/pocket-worlds-packages.yml
- group: build
  href: https://artifacts.apis.io/pocket-worlds/packages/pocket-worlds-packages.yml
  title: ''
  type: Packages
  url: packages/pocket-worlds-packages.yml
- group: auth
  href: https://artifacts.apis.io/pocket-worlds/security/pocket-worlds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocket-worlds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketworlds.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://create.highrise.game
- group: docs
  title: ''
  type: Documentation
  url: https://create.highrise.game/learn/web-api/general/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://create.highrise.game/learn/guides/bots/creating-a-bot
- group: operate
  title: ''
  type: Support
  url: https://support.highrise.game
- group: company
  title: ''
  type: Blog
  url: https://pocketlabs.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://pocketlabs.ai/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pocketzworld
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocketworlds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocketworlds.com/privacy
- group: operate
  title: ''
  type: Forum
  url: https://createforum.highrise.game
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pocketworlds
- group: other
  title: ''
  type: X
  url: http://twitter.com/itspocketworlds
- group: company
  title: ''
  type: Careers
  url: https://pocketworlds.com/careers
created: '2026-12-23'
description: 'Pocket Worlds (PocketzWorld Inc., a Y Combinator S18 company) operates long-lived social worlds and avatar games: Highrise, its flagship virtual world since 2013, Everskies and Hotel Hideaway. Its shared World Engine platform is built by Pocket Labs, the company''s applied AI division. For developers, Highrise publishes a public, read-only Web API at webapi.highrise.game for users, rooms, posts, items and grabs, a Bot API with an official Python Bot SDK, and Highrise Studio documentation for creators building worlds.'
image: https://cdn.highrisegame.com/web/pw/images/og-home.jpg
json_schemas:
- name: GetGrabsResponse
  property_count: 4
  slug: pocket-worlds-get-grabs-response
- name: GetItemResponse
  property_count: 3
  slug: pocket-worlds-get-item-response
- name: GetItemsResponse
  property_count: 4
  slug: pocket-worlds-get-items-response
- name: GetPostsResponse
  property_count: 4
  slug: pocket-worlds-get-posts-response
- name: GetRoomsResponse
  property_count: 4
  slug: pocket-worlds-get-rooms-response
- name: SearchItemsResponse
  property_count: 2
  slug: pocket-worlds-search-items-response
jsonld:
- class_count: 39
  name: Pocket Worlds Context
  property_count: 125
  slug: pocket-worlds-context
layout: provider
modified: '2026-12-23'
name: Pocket Worlds
nav: Providers
network: true
overview: 'Pocket Worlds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Conversations API, Grabs API, Items API, and 4 more. Tagged areas include Company, Gaming, Virtual Worlds, Social, and Avatars.


  The Pocket Worlds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pocket Worlds'' developer surface includes authentication, documentation, getting-started guide, support, engineering blog, and 27 more developer resources.'
plans:
- name: Pocket Worlds Plans Pricing
  plan_count: 0
  slug: pocket-worlds-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Pocket Worlds Rate Limits
  slug: pocket-worlds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Pocket Worlds API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: pocket-worlds-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pocket Worlds Authentication
  slug: pocket-worlds-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pocket Worlds Domain Security
  slug: pocket-worlds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: browse-highrise-catalog
  slug: pocket-worlds-browse-highrise-catalog
  url: https://artifacts.apis.io/pocket-worlds/skills/pocket-worlds-browse-highrise-catalog.md
- name: explore-highrise-rooms
  slug: pocket-worlds-explore-highrise-rooms
  url: https://artifacts.apis.io/pocket-worlds/skills/pocket-worlds-explore-highrise-rooms.md
slug: pocket-worlds
tags:
- Company
- Gaming
- Virtual Worlds
- Social
- Avatars
- Metaverse
- Creator Economy
- Bots
website: https://pocketworlds.com
---
