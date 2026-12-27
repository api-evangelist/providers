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
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Spiceworks Agentic Access
  operation_count: 10
  slug: spiceworks-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://community.spiceworks.com
  baseurl_source: spec
  description: Ticket comment operations for adding and retrieving comments on Help Desk support tickets
  name: Spiceworks Comments API
  slug: spiceworks-comments-api
- baseURL: https://community.spiceworks.com
  baseurl_source: spec
  description: Device inventory operations for accessing information about managed IT devices including computers, servers, and network equipment
  name: Spiceworks Devices API
  slug: spiceworks-devices-api
- baseURL: https://community.spiceworks.com
  baseurl_source: spec
  description: Help Desk ticket management operations for creating, reading, updating, and listing support tickets within the Spiceworks IT management platform
  name: Spiceworks Tickets API
  slug: spiceworks-tickets-api
- baseURL: https://community.spiceworks.com
  baseurl_source: spec
  description: User management operations for accessing Spiceworks user and technician profiles
  name: Spiceworks Users API
  slug: spiceworks-users-api
artifact_total: 37
collections:
- collection_type: postman
  name: Spiceworks Cloud Apps Comments API
  slug: postman-spiceworks-comments-api
- collection_type: postman
  name: Spiceworks Cloud Apps Comments Devices API
  slug: postman-spiceworks-devices-api
- collection_type: postman
  name: Spiceworks Cloud Apps Comments Tickets API
  slug: postman-spiceworks-tickets-api
- collection_type: postman
  name: Spiceworks Cloud Apps Comments Users API
  slug: postman-spiceworks-users-api
- collection_type: open
  name: Spiceworks Cloud Apps API
  slug: open-spiceworks-cloud-apps
- collection_type: open
  name: Spiceworks Cloud Apps Comments API
  slug: open-spiceworks-comments-api
- collection_type: open
  name: Spiceworks Cloud Apps Comments Devices API
  slug: open-spiceworks-devices-api
- collection_type: open
  name: Spiceworks Cloud Apps Comments Tickets API
  slug: open-spiceworks-tickets-api
- collection_type: open
  name: Spiceworks Cloud Apps Comments Users API
  slug: open-spiceworks-users-api
common:
- group: design
  href: https://artifacts.apis.io/spiceworks/rules/spiceworks-rules.yml
  title: ''
  type: Spectral
  url: rules/spiceworks-rules.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/rules/spiceworks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spiceworks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/json-ld/spiceworks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spiceworks-context.jsonld
- group: agent
  href: https://artifacts.apis.io/spiceworks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/data-model/spiceworks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spiceworks-data-model.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/errors/spiceworks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spiceworks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/conformance/spiceworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spiceworks-conformance.yml
- group: other
  href: https://artifacts.apis.io/spiceworks/hosts/spiceworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spiceworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/spiceworks/vendors/spiceworks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spiceworks-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spiceworks.com/
- group: auth
  title: ''
  type: Security
  url: https://community.spiceworks.com/t/security/3074
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.spiceworks.com/t/changelog/2096
- group: commercial
  href: https://artifacts.apis.io/spiceworks/plans/spiceworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spiceworks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spiceworks/rate-limits/spiceworks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spiceworks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spiceworks/finops/spiceworks-finops.yml
  title: ''
  type: FinOps
  url: finops/spiceworks-finops.yml
- group: other
  href: https://artifacts.apis.io/spiceworks/capabilities/spiceworks-capability-edges.yml
  title: Spiceworks Business Capability Map
  type: X-CapabilityMap
  url: capabilities/spiceworks-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spiceworks/overview
- group: agent
  href: https://artifacts.apis.io/spiceworks/agentic-access/spiceworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spiceworks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spiceworks/security/spiceworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiceworks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spiceworks/authentication/spiceworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spiceworks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spiceworks/scopes/spiceworks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spiceworks-scopes.yml
- group: company
  title: Spiceworks Community Website
  type: Website
  url: https://community.spiceworks.com/
- group: company
  title: Spiceworks Website
  type: Website
  url: https://www.spiceworks.com/
- group: start
  title: Sign Up
  type: Signup
  url: https://community.spiceworks.com/register
- group: start
  title: Login
  type: Login
  url: https://community.spiceworks.com/login
- group: start
  title: Developer Portal
  type: Portal
  url: https://spiceworks.github.io/developers.spiceworks.com/
- group: docs
  title: Developer Documentation
  type: Documentation
  url: https://spiceworks.github.io/developers.spiceworks.com/documentation/cloud-apps/
- group: build
  title: Spiceworks JavaScript SDK
  type: SDKs
  url: https://github.com/spiceworks/spiceworks-js-sdk
- group: operate
  title: Help Center
  type: Support
  url: https://community.spiceworks.com/help
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://community.spiceworks.com/legal/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://community.spiceworks.com/legal/privacy
- group: company
  title: Spiceworks Blog
  type: Blog
  url: https://community.spiceworks.com/blog
- group: other
  title: Spiceworks on X (Twitter)
  type: X
  url: https://twitter.com/spiceworks
- group: company
  title: Spiceworks on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/spiceworks
- group: company
  title: Spiceworks on Facebook
  type: Facebook
  url: https://www.facebook.com/Spiceworks
- group: learn
  title: Spiceworks on YouTube
  type: YouTube
  url: https://www.youtube.com/spiceworks
- group: build
  title: Spiceworks on GitHub
  type: GitHub
  url: https://github.com/spiceworks
- group: docs
  href: https://artifacts.apis.io/spiceworks/openapi/_original/spiceworks-cloud-apps-openapi.yml
  title: Spiceworks Cloud Apps OpenAPI
  type: OpenAPI
  url: openapi/_original/spiceworks-cloud-apps-openapi.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/rules/spiceworks-rules.yml
  title: Spiceworks Spectral Rules
  type: SpectralRules
  url: rules/spiceworks-rules.yml
- group: design
  href: https://artifacts.apis.io/spiceworks/vocabulary/spiceworks-vocabulary.yml
  title: Spiceworks Vocabulary
  type: Vocabulary
  url: vocabulary/spiceworks-vocabulary.yml
created: '2024-01-01'
description: Spiceworks is a global technology marketplace and community founded in 2006 that connects IT professionals with tech vendors. It offers free IT management tools, a vibrant community forum, research reports, and a marketplace where buyers and sellers meet. Through its platform, millions of IT pros manage networks, discover solutions, and engage with brands, while vendors reach targeted audiences via advertising and AI‑driven insights. The company provides cloud‑based help desk, remote support, inventory, and other tools, all accessible via a JavaScript SDK with OAuth authentication.rchase IT products and services. The Spiceworks Cloud Apps API enables developers to build integrated applications within the Spiceworks platform, accessing Help Desk ticketing, device inventory, and user management data through a JavaScript SDK with OAuth-based authentication.
examples:
- key_count: 2
  name: Spiceworks Get Device Example
  slug: spiceworks-get-device-example
- key_count: 2
  name: Spiceworks List Tickets Example
  slug: spiceworks-list-tickets-example
finops:
- has_sources: false
  method: generated
  name: Spiceworks Finops
  primary_unit: request
  service_category: API
  slug: spiceworks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spiceworks.png
json_schemas:
- name: CommentCreate
  property_count: 2
  slug: spiceworks-comment-create
- name: Comment
  property_count: 5
  slug: spiceworks-comment
- name: DeviceDetail
  property_count: 16
  slug: spiceworks-device-detail
- name: Spiceworks Inventory Device
  property_count: 16
  slug: spiceworks-device
- name: PaginationMeta
  property_count: 4
  slug: spiceworks-pagination-meta
- name: TicketCreate
  property_count: 5
  slug: spiceworks-ticket-create
- name: TicketDetail
  property_count: 12
  slug: spiceworks-ticket-detail
- name: Spiceworks Help Desk Ticket
  property_count: 12
  slug: spiceworks-ticket
- name: TicketUpdate
  property_count: 5
  slug: spiceworks-ticket-update
- name: User
  property_count: 8
  slug: spiceworks-user
json_structures:
- name: Spiceworks Ticket Structure
  property_count: 0
  slug: spiceworks-ticket-structure
jsonld:
- class_count: 5
  name: Spiceworks Context
  property_count: 29
  slug: spiceworks-context
layout: provider
modified: '2026-05-19'
name: Spiceworks
nav: Providers
network: true
overview: 'Spiceworks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Comments API, Devices API, Tickets API, and 1 more. Tagged areas include Community, Enterprise IT, IT Management, IT, and Technology Professionals.


  The Spiceworks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spiceworks'' developer surface includes changelog, authentication, signup flow, developer portal, documentation, support, engineering blog, and 33 more developer resources.'
plans:
- name: Spiceworks Plans Pricing
  plan_count: 3
  slug: spiceworks-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Spiceworks Rate Limits
  slug: spiceworks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spiceworks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spiceworks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spiceworks API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: spiceworks-rules
scopes:
- name: Spiceworks Scopes
  scope_count: 3
  slug: spiceworks-scopes
  summary_line: 3 scopes · implicit
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 74.3
    developer_ergonomics: 37.8
    discoverability: 57.1
    operational_transparency: 50.0
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spiceworks/spiceworks-2026-06-20T194312.png
security:
- kind: authentication
  name: Spiceworks Authentication
  slug: spiceworks-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Spiceworks Domain Security
  slug: spiceworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: spiceworks-add-and-list-ticket-comments
  slug: spiceworks-add-and-list-ticket-comments
  url: https://artifacts.apis.io/spiceworks/skills/spiceworks-add-and-list-ticket-comments.md
slug: spiceworks
tags:
- Community
- Enterprise IT
- IT Management
- IT
- Technology Professionals
website: https://community.spiceworks.com/
---
