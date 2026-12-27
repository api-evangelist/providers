---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/napkin-math/security/napkin-math-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/napkin-math-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://napkinmath.club
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperstar.cc/napkin-math/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperstar.cc/napkin-math/terms
- group: auth
  href: https://artifacts.apis.io/napkin-math/security/napkin-math-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/napkin-math-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/napkin-math/terms/napkin-math-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/napkin-math-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/napkin-math/privacy/napkin-math-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/napkin-math-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/napkin-math/eligibility/napkin-math-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/napkin-math-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/napkin-math/ai-preferences/napkin-math-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/napkin-math-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/napkin-math/data-license/napkin-math-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/napkin-math-data-license.yml
created: '2026-07-17'
description: 'Napkin Math is a personalized AI food journal from Paper Star (a Y Combinator company, founded 2026 in San Francisco by Manuel Castro, Claire Nord, and Jynnie Tang). Marketed as "an AI nutrition coach in your pocket," it is a simple, beautiful food diary that helps people log meals and understand their eating habits over time. The product is a consumer mobile application rather than a developer platform: as of this profile Napkin Math publishes no public API, developer documentation, SDKs, OpenAPI, MCP server, or /.well-known discovery surface. This entry is maintained in the API Evangelist network as a company profile and enrichment lead; it will be upgraded to carry API artifacts if and when Napkin Math or Paper Star exposes a public API surface.'
image: https://napkinmath.club/opengraph-image.png
layout: provider
modified: '2026-07-20'
name: Napkin Math
nav: Providers
network: true
overview: Napkin Math is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Food Journal, Health, and Diet.
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/napkin-math/napkin-math-2026-08-07T184623.png
security:
- kind: domain-security
  name: Napkin Math Domain Security
  slug: napkin-math-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: napkin-math
tags:
- Company
- Nutrition
- Food Journal
- Health
- Diet
- Artificial Intelligence
- Consumer Applications
- Mobile App
- iOS
website: https://napkinmath.club
---
