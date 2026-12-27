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
    consent_identity: signal
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Toornament Agentic Access
  operation_count: 16
  slug: toornament-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- description: Read-only public API for accessing tournament information without full organizer authentication. Ideal for embedding tournament brackets, leaderboards, and match schedules in applications, streaming o
  name: Toornament Viewer API
  slug: viewer-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Access esports discipline metadata.
  name: Toornament Disciplines API
  slug: toornament-disciplines-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Manage tournament matches and results.
  name: Toornament Matches API
  slug: toornament-matches-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Manage tournament participants and registrations.
  name: Toornament Participants API
  slug: toornament-participants-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Retrieve tournament rankings and standings.
  name: Toornament Rankings API
  slug: toornament-rankings-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Manage tournament registrations.
  name: Toornament Registrations API
  slug: toornament-registrations-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Manage tournament stages and brackets.
  name: Toornament Stages API
  slug: toornament-stages-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Create, manage, and retrieve tournament information.
  name: Toornament Tournaments API
  slug: toornament-tournaments-api
- baseURL: https://api.toornament.com/organizer/v2
  baseurl_source: declared
  description: Manage webhook subscriptions for tournament events.
  name: Toornament Webhooks API
  slug: toornament-webhooks-api
artifact_total: 54
collections:
- collection_type: open
  name: Toornament Disciplines API
  slug: open-toornament-disciplines-api
- collection_type: open
  name: Toornament Disciplines Matches API
  slug: open-toornament-matches-api
- collection_type: open
  name: Toornament Disciplines Participants API
  slug: open-toornament-participants-api
- collection_type: open
  name: Toornament Disciplines Rankings API
  slug: open-toornament-rankings-api
- collection_type: open
  name: Toornament Disciplines Registrations API
  slug: open-toornament-registrations-api
- collection_type: open
  name: Toornament Disciplines Stages API
  slug: open-toornament-stages-api
- collection_type: open
  name: Toornament Disciplines Tournaments API
  slug: open-toornament-tournaments-api
- collection_type: open
  name: Toornament Disciplines Webhooks API
  slug: open-toornament-webhooks-api
- collection_type: open
  name: Toornament API
  slug: open-toornament
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/toornament/overview
- group: commercial
  href: https://artifacts.apis.io/toornament/plans/toornament-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toornament-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toornament/rate-limits/toornament-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toornament-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toornament/finops/toornament-finops.yml
  title: ''
  type: FinOps
  url: finops/toornament-finops.yml
- group: agent
  href: https://artifacts.apis.io/toornament/agentic-access/toornament-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toornament-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toornament/security/toornament-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toornament-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toornament/authentication/toornament-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toornament-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toornament/scopes/toornament-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toornament-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toornament
- group: company
  title: Toornament Website
  type: Website
  url: https://www.toornament.com/
- group: docs
  title: Toornament Developer Documentation
  type: Documentation
  url: https://developer.toornament.com/
- group: start
  title: Getting Started Guide
  type: GettingStarted
  url: https://developer.toornament.com/v2/overview/get-started
- group: start
  title: Toornament Sign Up
  type: Signup
  url: https://www.toornament.com/signup/
- group: start
  title: Toornament Login
  type: Login
  url: https://app.toornament.com/
- group: commercial
  title: API Pricing
  type: Pricing
  url: https://www.toornament.com/en_US/p/tournament-api
- group: design
  href: https://artifacts.apis.io/toornament/json-ld/toornament-context.jsonld
  title: Toornament JSON-LD Context
  type: JSONLD
  url: json-ld/toornament-context.jsonld
- group: docs
  href: https://artifacts.apis.io/toornament/json-schema/toornament-tournament-schema.json
  title: Toornament Tournament Schema
  type: JSONSchema
  url: json-schema/toornament-tournament-schema.json
- group: design
  href: https://artifacts.apis.io/toornament/json-structure/toornament-tournament-structure.json
  title: Toornament Tournament Structure
  type: JSONStructure
  url: json-structure/toornament-tournament-structure.json
- group: design
  href: https://artifacts.apis.io/toornament/rules/toornament-rules.yml
  title: Toornament Spectral Rules
  type: SpectralRules
  url: rules/toornament-rules.yml
- group: design
  href: https://artifacts.apis.io/toornament/vocabulary/toornament-vocabulary.yml
  title: Toornament Vocabulary
  type: Vocabulary
  url: vocabulary/toornament-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.toornament.com/feed/
created: '2025-02-06'
description: Toornament is an esports tournament management platform providing a comprehensive API for creating, managing, and viewing tournaments across 100+ esports disciplines. The API supports full tournament lifecycle management including participant registration, bracket generation, match reporting, and real-time standings. Used by game publishers, esports organizers, broadcasters, and gaming communities worldwide.
examples:
- key_count: 4
  name: Toornament Create Tournament Example
  slug: toornament-create-tournament-example
- key_count: 4
  name: Toornament Report Match Example
  slug: toornament-report-match-example
features:
- name: Tournament Creation and Management
- name: Participant Registration
- name: Bracket Generation (Single/Double Elimination)
- name: Group Stage Management
- name: Match Reporting
- name: Live Rankings and Standings
- name: Custom Registration Fields
- name: Check-in Management
- name: Webhook Event Notifications
- name: Multi-discipline Support (100+ games)
- name: Team and Player Support
- name: Public Tournament Viewer API
finops:
- has_sources: false
  method: generated
  name: Toornament Finops
  primary_unit: request
  service_category: API
  slug: toornament-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toornament.png
integrations:
- name: Postman
- name: Insomnia
- name: OAuth2 Identity Providers
json_schemas:
- name: Toornament Participant
  property_count: 9
  slug: toornament-participant
- name: Toornament Tournament
  property_count: 25
  slug: toornament-tournament
json_structures:
- name: Toornament Tournament Structure
  property_count: 0
  slug: toornament-tournament-structure
jsonld:
- class_count: 0
  name: Toornament Context
  property_count: 7
  slug: toornament-context
layout: provider
modified: '2026-05-19'
name: Toornament
nav: Providers
network: true
overview: 'Toornament publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Disciplines API, Matches API, Participants API, and 6 more. Tagged areas include Esports, Gaming, Tournaments, Brackets, and Competitions.


  The Toornament catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Toornament''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Toornament Plans Pricing
  plan_count: 3
  slug: toornament-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Toornament Rate Limits
  slug: toornament-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Toornament — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: toornament-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Toornament API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 5
  slug: toornament-rules
scopes:
- name: Toornament Scopes
  scope_count: 3
  slug: toornament-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 65.4
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toornament/toornament-2026-06-20T195451.png
security:
- kind: authentication
  name: Toornament Authentication
  slug: toornament-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Toornament Domain Security
  slug: toornament-domain-security
  summary_line: TLSv1.3 · HSTS
slug: toornament
tags:
- Esports
- Gaming
- Tournaments
- Brackets
- Competitions
use_cases:
- name: Esports Tournament Platform
- name: Game Publisher Tournament Integration
- name: Streaming Overlay Bracket Display
- name: Community Tournament Management
- name: Fan Site Tournament Viewer
- name: Circuit and League Management
website: https://www.toornament.com/
---
