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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-20'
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
artifact_total: 28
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
  type: CapabilityMap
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
description: Spiceworks is an online community and marketplace where IT professionals can find advice, manage their networks, and discover and purchase IT products and services. The Spiceworks Cloud Apps API enables developers to build integrated applications within the Spiceworks platform, accessing Help Desk ticketing, device inventory, and user management data through a JavaScript SDK with OAuth-based authentication.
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
- name: Spiceworks Inventory Device
  property_count: 16
  slug: spiceworks-device
- name: Spiceworks Help Desk Ticket
  property_count: 12
  slug: spiceworks-ticket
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
overview: 'Spiceworks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Comments API, Devices API, Tickets API, and 1 more. Tagged areas include Community, Enterprise IT, and IT Management.


  The Spiceworks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spiceworks'' developer surface includes authentication, signup flow, developer portal, documentation, support, engineering blog, YouTube channel, and 20 more developer resources.'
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
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 67.6
    developer_ergonomics: 36.0
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
slug: spiceworks
tags:
- Community
- Enterprise IT
- IT Management
website: https://community.spiceworks.com/
---
