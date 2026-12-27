---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Horoscope API Agentic Access
  operation_count: 22
  slug: horoscope-api-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://freehoroscopeapi.com/api/v1
  baseurl_source: declared
  description: Location-based daily calendar and Sun/Moon data.
  name: Horoscope API Calendar API
  slug: horoscope-api-calendar-api
- baseURL: https://freehoroscopeapi.com/api/v1
  baseurl_source: declared
  description: Written daily, weekly and monthly readings.
  name: Horoscope API Horoscopes API
  slug: horoscope-api-horoscopes-api
- baseURL: https://freehoroscopeapi.com/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Calculated positions and classifications.
  name: Horoscope API Planetary data API
  slug: horoscope-api-planetary-data-api
- baseURL: https://freehoroscopeapi.com/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The 78-card deck and random draws.
  name: Horoscope API Tarot API
  slug: horoscope-api-tarot-api
artifact_total: 12
collections:
- collection_type: open
  name: Horoscope API
  slug: open-horoscope-api-horoscope-api
- collection_type: open
  name: Horoscope API
  slug: open-horoscope-api
common:
- group: commercial
  href: https://artifacts.apis.io/horoscope-api/plans/horoscope-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/horoscope-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/horoscope-api/rate-limits/horoscope-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/horoscope-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/horoscope-api/finops/horoscope-api-finops.yml
  title: ''
  type: FinOps
  url: finops/horoscope-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/horoscope-api/agentic-access/horoscope-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/horoscope-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/horoscope-api/security/horoscope-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horoscope-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freehoroscopeapi.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://freehoroscopeapi.com/.well-known/agent-skills/index.json
created: '2025-01-07'
description: The Horoscope API offers a versatile solution for accessing daily, weekly, and monthly horoscope predictions tailored to each zodiac sign. With intuitive endpoints, developers can seamlessly integrate astrological insights into their applications, delivering accurate and personalized horoscope data in JSON format.
finops:
- has_sources: false
  method: generated
  name: Horoscope API Finops
  primary_unit: request
  service_category: API
  slug: horoscope-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/horoscope-api.png
layout: provider
modified: '2026-05-19'
name: Horoscope API
nav: Providers
network: true
overview: 'Horoscope API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Calendar API, Horoscopes API, Planetary data API, and 1 more. Tagged areas include Astrology, Content, Horoscope, and Zodiac.


  The Horoscope API catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Horoscope API Plans Pricing
  plan_count: 3
  slug: horoscope-api-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Horoscope API Rate Limits
  slug: horoscope-api-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Horoscope API API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: horoscope-api-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 25.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 53.7
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/horoscope-api/horoscope-api-2026-06-20T182833.png
security:
- kind: domain-security
  name: Horoscope API Domain Security
  slug: horoscope-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: horoscope-api
tags:
- Astrology
- Content
- Horoscope
- Zodiac
website: https://freehoroscopeapi.com
---
