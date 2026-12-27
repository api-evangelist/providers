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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Tavern Finder Agentic Access
  operation_count: 12
  slug: tavernfinder-com-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Activities API from Tavern Finder — 1 operation(s) for activities.
  name: Tavern Finder Activities API
  slug: tavernfinder-com-activities-api
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Auth API from Tavern Finder — 2 operation(s) for auth.
  name: Tavern Finder Auth API
  slug: tavernfinder-com-auth-api
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Games Bgg API from Tavern Finder — 1 operation(s) for games bgg.
  name: Tavern Finder Games Bgg API
  slug: tavernfinder-com-games-bgg-api
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Geo API from Tavern Finder — 1 operation(s) for geo.
  name: Tavern Finder Geo API
  slug: tavernfinder-com-geo-api
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Users API from Tavern Finder — 2 operation(s) for users.
  name: Tavern Finder Users API
  slug: tavernfinder-com-users-api
- baseURL: https://tavernfinder.com/api/v1
  baseurl_source: declared
  description: The Venues API from Tavern Finder — 4 operation(s) for venues.
  name: Tavern Finder Venues API
  slug: tavernfinder-com-venues-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/tavernfinder-com/agentic-access/tavernfinder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tavernfinder-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/rules/tavernfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tavernfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/json-ld/tavernfinder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tavernfinder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/vocabulary/tavernfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tavernfinder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/data-model/tavernfinder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tavernfinder-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/errors/tavernfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tavernfinder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tavernfinder-com/conformance/tavernfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tavernfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tavernfinder-com/llms/tavernfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tavernfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tavernfinder-com/hosts/tavernfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tavernfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tavernfinder-com/vendors/tavernfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tavernfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tavernfinder.com/pt/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tavernfinder.com/pt/privacy
- group: start
  title: ''
  type: Login
  url: https://tavernfinder.com/pt/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tavernfinder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://tavernfinder.com/pt/docs/api
- group: auth
  href: https://artifacts.apis.io/tavernfinder-com/authentication/tavernfinder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tavernfinder-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tavernfinder-com/security/tavernfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tavernfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tavernfinder.com/
created: '2026-11-25'
description: 'tavernfinder-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://tavernfinder.com/images/venue-hero-default-desktop.webp
json_schemas:
- name: AccessToken
  property_count: 6
  slug: tavernfinder-com-access-token
- name: Activity
  property_count: 13
  slug: tavernfinder-com-activity
- name: Game
  property_count: 5
  slug: tavernfinder-com-game
- name: Venue
  property_count: 12
  slug: tavernfinder-com-venue
jsonld:
- class_count: 5
  name: Tavernfinder Com Context
  property_count: 31
  slug: tavernfinder-com-context
layout: provider
modified: '2026-11-25'
name: Tavern Finder
nav: Providers
network: true
overview: 'Tavern Finder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Activities API, Auth API, Games Bgg API, and 3 more. Tagged areas include Gaming Events, Tabletop Games, Local Community, and Card Games.


  The Tavern Finder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tavern Finder''s developer surface includes documentation, API reference, authentication, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Tavern Finder API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: tavernfinder-com-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 65.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tavern Finder Authentication
  slug: tavernfinder-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tavern Finder Domain Security
  slug: tavernfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tavernfinder-com
tags:
- Gaming Events
- Tabletop Games
- Local Community
- Card Games
website: https://tavernfinder.com/
---
