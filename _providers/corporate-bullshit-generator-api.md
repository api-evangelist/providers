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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Corporate Bullshit Generator API Agentic Access
  operation_count: 1
  slug: corporate-bullshit-generator-api-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://corporatebs-generator.sameerkumar.website
  baseurl_source: spec
  conformant_ops: 1
  description: Random corporate jargon phrase generation.
  name: Corporate Bullshit Generator API Phrases API
  slug: corporate-bullshit-generator-api-phrases-api
artifact_total: 10
collections:
- collection_type: open
  name: Corporate Bullshit Generator Phrases API
  slug: open-corporate-bullshit-generator-api-phrases-api
- collection_type: open
  name: Corporate Bullshit Generator API
  slug: open-corporate-bullshit-generator-api
common:
- group: commercial
  href: https://artifacts.apis.io/corporate-bullshit-generator-api/plans/corporate-bullshit-generator-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corporate-bullshit-generator-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corporate-bullshit-generator-api/rate-limits/corporate-bullshit-generator-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corporate-bullshit-generator-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corporate-bullshit-generator-api/finops/corporate-bullshit-generator-api-finops.yml
  title: ''
  type: FinOps
  url: finops/corporate-bullshit-generator-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/corporate-bullshit-generator-api/agentic-access/corporate-bullshit-generator-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corporate-bullshit-generator-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/corporate-bullshit-generator-api/security/corporate-bullshit-generator-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corporate-bullshit-generator-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporatebs-generator.sameerkumar.website/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sameerkumar18/corporate-bs-generator
- group: auth
  title: ''
  type: Author
  url: https://sameerkumar.website/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2024-12-25'
description: The Corporate Bullshit Generator API is a free public REST API that returns randomly-generated corporate jargon phrases as JSON. Each request returns a single buzzword-laden phrase suitable for placeholder text, parody content, test fixtures, or comic relief in mock dashboards. The API is unauthenticated and returns a single phrase property in the JSON response body.
finops:
- has_sources: false
  method: generated
  name: Corporate Bullshit Generator API Finops
  primary_unit: request
  service_category: API
  slug: corporate-bullshit-generator-api-finops
  template: true
jsonld:
- class_count: 2
  name: Corporate Bullshit Generator Context
  property_count: 0
  slug: corporate-bullshit-generator-context
layout: provider
modified: '2026-05-19'
name: Corporate Bullshit Generator API
nav: Providers
network: true
overview: 'Corporate Bullshit Generator API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Phrases API. Tagged areas include Buzzwords, Comedy, Corporate Jargon, Fake Data, and Free.


  The Corporate Bullshit Generator API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corporate Bullshit Generator API''s developer surface includes GitHub presence and 8 more developer resources.'
plans:
- name: Corporate Bullshit Generator API Plans Pricing
  plan_count: 3
  slug: corporate-bullshit-generator-api-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Corporate Bullshit Generator API Rate Limits
  slug: corporate-bullshit-generator-api-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Corporate Bullshit Generator API API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 3
  slug: corporate-bullshit-generator-api-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 25.0
    contract_quality: 53.7
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/corporate-bullshit-generator-api/corporate-bullshit-generator-api-2026-06-20T175036.png
security:
- kind: domain-security
  name: Corporate Bullshit Generator API Domain Security
  slug: corporate-bullshit-generator-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corporate-bullshit-generator-api
tags:
- Buzzwords
- Comedy
- Corporate Jargon
- Fake Data
- Free
- Generator
- JSON
- Mock Data
- Phrases
- Public APIs
- REST
- Test Data
- unauthenticated
website: https://corporatebs-generator.sameerkumar.website/
---
