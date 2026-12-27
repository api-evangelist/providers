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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RAWG Agentic Access
  operation_count: 60
  slug: rawg-agentic-access
  summary_line: 60 operations
api_count: 2
apis:
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The creator-roles API from RAWG — 1 operation(s) for creator-roles.
  name: RAWG Creator Roles API
  slug: rawg-creator-roles-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The creators API from RAWG — 2 operation(s) for creators.
  name: RAWG Creators API
  slug: rawg-creators-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The developers API from RAWG — 2 operation(s) for developers.
  name: RAWG Developers API
  slug: rawg-developers-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The games API from RAWG — 14 operation(s) for games.
  name: RAWG Games API
  slug: rawg-games-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The genres API from RAWG — 2 operation(s) for genres.
  name: RAWG Genres API
  slug: rawg-genres-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The platforms API from RAWG — 3 operation(s) for platforms.
  name: RAWG Platforms API
  slug: rawg-platforms-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The publishers API from RAWG — 2 operation(s) for publishers.
  name: RAWG Publishers API
  slug: rawg-publishers-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The stores API from RAWG — 2 operation(s) for stores.
  name: RAWG Stores API
  slug: rawg-stores-api
- baseURL: https://api.rawg.io/api
  baseurl_source: declared
  description: The tags API from RAWG — 2 operation(s) for tags.
  name: RAWG Tags API
  slug: rawg-tags-api
artifact_total: 34
collections:
- collection_type: open
  name: RAWG Video Games Database creator-roles API
  slug: open-rawg-creator-roles-api
- collection_type: open
  name: RAWG Video Games Database creator-roles creators API
  slug: open-rawg-creators-api
- collection_type: open
  name: RAWG Video Games Database creator-roles developers API
  slug: open-rawg-developers-api
- collection_type: open
  name: RAWG Video Database creator-roles games API
  slug: open-rawg-games-api
- collection_type: open
  name: RAWG Video Games Database creator-roles genres API
  slug: open-rawg-genres-api
- collection_type: open
  name: RAWG Video Games Database creator-roles platforms API
  slug: open-rawg-platforms-api
- collection_type: open
  name: RAWG Video Games Database creator-roles publishers API
  slug: open-rawg-publishers-api
- collection_type: open
  name: RAWG Video Games Database creator-roles stores API
  slug: open-rawg-stores-api
- collection_type: open
  name: RAWG Video Games Database creator-roles tags API
  slug: open-rawg-tags-api
- collection_type: open
  name: RAWG Video Games Database API
  slug: open-rawg
common:
- group: design
  href: https://artifacts.apis.io/rawg/rules/rawg-rules.yml
  title: ''
  type: Spectral
  url: rules/rawg-rules.yml
- group: design
  href: https://artifacts.apis.io/rawg/rules/rawg-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rawg-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rawg/json-ld/rawg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rawg-context.jsonld
- group: design
  href: https://artifacts.apis.io/rawg/vocabulary/rawg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rawg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rawg/data-model/rawg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rawg-data-model.yml
- group: design
  href: https://artifacts.apis.io/rawg/conformance/rawg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rawg-conformance.yml
- group: other
  href: https://artifacts.apis.io/rawg/hosts/rawg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rawg-hosts.yml
- group: build
  href: https://artifacts.apis.io/rawg/integrations/rawg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rawg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rawg/vendors/rawg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rawg-vendors.yml
- group: build
  href: https://artifacts.apis.io/rawg/packages/rawg-packages.yml
  title: ''
  type: SDKs
  url: packages/rawg-packages.yml
- group: build
  href: https://artifacts.apis.io/rawg/packages/rawg-packages.yml
  title: ''
  type: Packages
  url: packages/rawg-packages.yml
- group: start
  title: ''
  type: Login
  url: https://rawg.io/login
- group: commercial
  href: https://artifacts.apis.io/rawg/plans/rawg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rawg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rawg/rate-limits/rawg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rawg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rawg/finops/rawg-finops.yml
  title: ''
  type: FinOps
  url: finops/rawg-finops.yml
- group: other
  href: https://artifacts.apis.io/rawg/capabilities/rawg-capability-edges.yml
  title: RAWG Business Capability Map
  type: CapabilityMap
  url: capabilities/rawg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rawg/agentic-access/rawg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rawg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rawg/security/rawg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rawg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rawg/authentication/rawg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rawg-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rawg
- group: company
  title: ''
  type: Website
  url: https://rawg.io
- group: docs
  title: ''
  type: Documentation
  url: https://rawg.io/apidocs
- group: start
  title: ''
  type: Signup
  url: https://rawg.io/login?forward=developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rawg.io/terms
created: '2025-02-08'
description: RAWG is the largest video game database and game discovery service, providing access to more than 350,000 games across 50+ platforms with rich metadata including tags, genres, developers, publishers, creators, release dates, Metacritic ratings, store links, ESRB ratings, average playtime, achievements, screenshots, trailers, and social media data. RAWG offers a free REST API for personal and small commercial use with API key authentication, enabling developers to search and filter games by platform, genre, developer, publisher, tag, release date, and rating. The API also provides endpoints for exploring game series, DLCs, development team members, and visually similar games (enterprise tier). RAWG is used by developers building game discovery apps, recommendation engines, gaming dashboards, and data warehouses.
examples:
- key_count: 38
  name: RAWG Game Detail Example
  slug: rawg-game-detail-example
- key_count: 4
  name: RAWG Games List Example
  slug: rawg-games-list-example
- key_count: 4
  name: RAWG Genres List Example
  slug: rawg-genres-list-example
- key_count: 4
  name: RAWG Platforms List Example
  slug: rawg-platforms-list-example
finops:
- has_sources: false
  method: generated
  name: RAWG Finops
  primary_unit: request
  service_category: API
  slug: rawg-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rawg.png
json_schemas:
- name: RAWG Game
  property_count: 34
  slug: rawg-game
json_structures:
- name: RAWG Game Structure
  property_count: 0
  slug: rawg-game-structure
jsonld:
- class_count: 39
  name: Rawg Context
  property_count: 12
  slug: rawg-context
layout: provider
modified: '2026-05-19'
name: RAWG
nav: Providers
network: true
overview: 'RAWG publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Creator Roles API, Creators API, Developers API, and 6 more. Tagged areas include Database, Entertainment, Game Discovery, Games, and Gaming.


  The RAWG catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RAWG''s developer surface includes authentication, documentation, signup flow, and 21 more developer resources.'
plans:
- name: RAWG Plans Pricing
  plan_count: 2
  slug: rawg-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: RAWG Rate Limits
  slug: rawg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: RAWG — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: rawg-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: RAWG API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: rawg-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 38.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 73.4
    catalog_earned_first_party: 8.0
    catalog_gap: 41.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 57.6
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rawg/rawg-2026-06-20T192612.png
security:
- kind: authentication
  name: RAWG Authentication
  slug: rawg-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RAWG Domain Security
  slug: rawg-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rawg
tags:
- Database
- Entertainment
- Game Discovery
- Games
- Gaming
- Metadata
- Video Games
website: https://rawg.io
---
