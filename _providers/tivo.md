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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tivo Agentic Access
  operation_count: 6
  slug: tivo-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: The TiVo Music Metadata API provides access to high-quality music information including artist details, album data, track information, and music imagery. Uses the same HTTP-based query structure and J
  name: TiVo Music Metadata API
  slug: tivo-music-metadata
- baseURL: https://data.tivo.com
  baseurl_source: declared
  description: Search and retrieve entertainment content metadata
  name: Tivo Content API
  slug: tivo-content-api
- baseURL: https://data.tivo.com
  baseurl_source: declared
  description: Look up content by known identifiers
  name: Tivo Lookup API
  slug: tivo-lookup-api
artifact_total: 19
collections:
- collection_type: open
  name: TiVo Video Metadata Content API
  slug: open-tivo-content-api
- collection_type: open
  name: TiVo Video Metadata Content Lookup API
  slug: open-tivo-lookup-api
- collection_type: open
  name: TiVo Video Metadata API
  slug: open-tivo-video-metadata
common:
- group: commercial
  href: https://artifacts.apis.io/tivo/plans/tivo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tivo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tivo/rate-limits/tivo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tivo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tivo/finops/tivo-finops.yml
  title: ''
  type: FinOps
  url: finops/tivo-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.tivo.com/feed/
- group: other
  href: https://artifacts.apis.io/tivo/capabilities/tivo-capability-edges.yml
  title: Tivo Business Capability Map
  type: CapabilityMap
  url: capabilities/tivo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tivo/agentic-access/tivo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tivo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tivo/security/tivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tivo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tivo/authentication/tivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tivo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tivo
- group: company
  title: ''
  type: Website
  url: https://business.tivo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://business.tivo.com/products-solutions/metadata/tv-movie-metadata-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tivo.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/tivo/refs/heads/main/openapi/tivo-video-metadata-openapi.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/tivo/refs/heads/main/json-ld/tivo-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tivo/refs/heads/main/vocabulary/tivo-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/tivo/refs/heads/main/rules/tivo-rules.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tivo
created: '2025-03-01'
description: TiVo provides a universe of high-quality entertainment imagery and information through its metadata APIs. The company offers Video Metadata API and Music Metadata API delivering TV, movie, and music content data for streaming platforms, smart TVs, IPTV systems, and entertainment applications.
examples:
- key_count: 2
  name: Tivo Lookup Content By Id Example
  slug: tivo-lookup-content-by-id-example
- key_count: 2
  name: Tivo Search Content Example
  slug: tivo-search-content-example
finops:
- has_sources: false
  method: generated
  name: Tivo Finops
  primary_unit: request
  service_category: API
  slug: tivo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tivo.png
json_schemas:
- name: TiVo Content Item
  property_count: 13
  slug: tivo-content
json_structures:
- name: Tivo Content Structure
  property_count: 0
  slug: tivo-content-structure
jsonld:
- class_count: 37
  name: Tivo Context
  property_count: 4
  slug: tivo-context
layout: provider
modified: '2026-10-06'
name: Tivo
nav: Providers
network: true
overview: 'Tivo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Content API, Lookup API, and 1 more. Tagged areas include Entertainment, Metadata, Television, Movies, and Music.


  The Tivo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tivo''s developer surface includes authentication, documentation, and 15 more developer resources.'
plans:
- name: Tivo Plans Pricing
  plan_count: 3
  slug: tivo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Tivo Rate Limits
  slug: tivo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tivo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tivo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Tivo API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 2
    info: 0
    warn: 5
  slug: tivo-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 32.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 63.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tivo/tivo-2026-06-20T195418.png
security:
- kind: authentication
  name: Tivo Authentication
  slug: tivo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tivo Domain Security
  slug: tivo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tivo
tags:
- Entertainment
- Metadata
- Television
- Movies
- Music
- Streaming
website: https://business.tivo.com/
---
