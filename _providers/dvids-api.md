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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DVIDS API Agentic Access
  operation_count: 4
  slug: dvids-api-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.dvidshub.net
  baseurl_source: declared
  description: Retrieve and relate individual assets
  name: DVIDS API Asset API
  slug: dvids-api-asset-api
- baseURL: https://api.dvidshub.net
  baseurl_source: declared
  description: Full-text search across DVIDS assets
  name: DVIDS API Search API
  slug: dvids-api-search-api
- baseURL: https://api.dvidshub.net
  baseurl_source: declared
  description: Search and retrieve military units
  name: DVIDS API Unit API
  slug: dvids-api-unit-api
artifact_total: 15
collections:
- collection_type: open
  name: DVIDS Asset API
  slug: open-dvids-api-asset-api
- collection_type: open
  name: DVIDS Asset Search API
  slug: open-dvids-api-search-api
- collection_type: open
  name: DVIDS Asset Unit API
  slug: open-dvids-api-unit-api
- collection_type: open
  name: DVIDS API
  slug: open-dvids-api
common:
- group: other
  href: https://artifacts.apis.io/dvids-api/capabilities/dvids-api-capability-edges.yml
  title: DVIDS API Business Capability Map
  type: CapabilityMap
  url: capabilities/dvids-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/dvids-api/plans/dvids-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dvids-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dvids-api/rate-limits/dvids-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dvids-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dvids-api/finops/dvids-api-finops.yml
  title: ''
  type: FinOps
  url: finops/dvids-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/dvids-api/agentic-access/dvids-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dvids-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dvids-api/security/dvids-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dvids-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dvids-api/security/dvids-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dvids-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dvids-api/authentication/dvids-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dvids-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dvidshub.net
- group: docs
  title: ''
  type: Documentation
  url: https://api.dvidshub.net/docs
- group: company
  title: ''
  type: Blog
  url: https://www.dvidshub.net/rss/news
created: '2025-05-02'
description: The Defense Visual Information Distribution Service (DVIDS) API provides programmatic access to over 1.8 million U.S. military news, photos, video, audio, publications, and unit assets. The API is implemented as JSON over HTTP and integration is possible from any language that can make an HTTP request and parse JSON responses.
finops:
- has_sources: false
  method: generated
  name: DVIDS API Finops
  primary_unit: request
  service_category: API
  slug: dvids-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dvids-api.png
layout: provider
modified: '2026-05-19'
name: DVIDS API
nav: Providers
network: true
overview: 'DVIDS API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Asset API, Search API, and Unit API. Tagged areas include Media, Defense, Government, and Search.


  The DVIDS API catalog on APIs.io includes 1 Spectral governance ruleset.


  DVIDS API''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: DVIDS API Plans Pricing
  plan_count: 3
  slug: dvids-api-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: DVIDS API Rate Limits
  slug: dvids-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DVIDS API API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: dvids-api-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 13.3
      score: 20.0
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dvids-api/dvids-api-2026-06-20T180330.png
security:
- kind: authentication
  name: DVIDS API Authentication
  slug: dvids-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DVIDS API Domain Security
  slug: dvids-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DVIDS API Vulnerability Disclosure
  slug: dvids-api-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: dvids-api
tags:
- Media
- Defense
- Government
- Search
website: https://www.dvidshub.net
---
