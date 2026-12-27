---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated, read-only REST/JSON API for company search and lookup, typeahead suggestions, single-company retrieval (by id or tax number), and domain WHOIS/RDAP lookups. Static bearer API-key auth (
  name: Felhő REST API v1
  slug: felhő-rest-api-v1
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/plans/felh-magyar-zleti-infrastrukt-ra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/felh-magyar-zleti-infrastrukt-ra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/rate-limits/felh-magyar-zleti-infrastrukt-ra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/felh-magyar-zleti-infrastrukt-ra-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/security/felh-magyar-zleti-infrastrukt-ra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felh-magyar-zleti-infrastrukt-ra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://felho.hu
- group: docs
  title: ''
  type: Documentation
  url: https://felho.hu/dokumentacio
- group: commercial
  title: ''
  type: Pricing
  url: https://felho.hu/arak
- group: operate
  title: ''
  type: StatusPage
  url: https://felho.hu/statusz
- group: start
  title: ''
  type: SignUp
  url: https://felho.hu/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://felho.hu/aszf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://felho.hu/adatvedelem
- group: commercial
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/terms/felh-magyar-zleti-infrastrukt-ra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/felh-magyar-zleti-infrastrukt-ra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/privacy/felh-magyar-zleti-infrastrukt-ra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/felh-magyar-zleti-infrastrukt-ra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/eligibility/felh-magyar-zleti-infrastrukt-ra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/felh-magyar-zleti-infrastrukt-ra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/felh-magyar-zleti-infrastrukt-ra/ai-preferences/felh-magyar-zleti-infrastrukt-ra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/felh-magyar-zleti-infrastrukt-ra-ai-preferences.yml
created: '2026-09-17'
description: Hungarian business-infrastructure platform offering company information (registry data, financials, officers/owners, TEÁOR'25 activity codes), business verification and risk scoring, address/tax-number and bank routing lookups, and domain/WHOIS-RDAP tools. Provides an authenticated REST/JSON API and agent-native llms.txt artifacts. Operated by Verde Holding Kft.; data is drawn from the public Hungarian company register, published financial statements and the NAV VAT registry. Missing data is returned as null, never estimated.
image: https://felho.hu/og
layout: provider
mcp_servers:
- description: No MCP server is published by Felho (hosted or local). Probed https://felho.hu/mcp, https://felho.hu/api/mcp and https://mcp.felho.hu/mcp on 2026-09-18 — the first two return the SPA 404 shell, the mc
  name: Felhő — Magyar üzleti infrastruktúra MCP Server
  slug: felh-magyar-zleti-infrastrukt-ra-mcp-yml
modified: '2026-09-18'
name: Felhő — Magyar üzleti infrastruktúra
nav: Providers
network: true
overview: 'Felhő — Magyar üzleti infrastruktúra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company Data, Business Verification, Domains, WHOIS/RDAP, and Hungary.


  Felhő — Magyar üzleti infrastruktúra''s developer surface includes documentation, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Felhő — Magyar üzleti infrastruktúra Plans Pricing
  plan_count: 3
  slug: felh-magyar-zleti-infrastrukt-ra-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Felhő — Magyar üzleti infrastruktúra Rate Limits
  slug: felh-magyar-zleti-infrastrukt-ra-rate-limits
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.0
    catalog_earned_first_party: 24.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/felh-magyar-zleti-infrastrukt-ra/felh-magyar-zleti-infrastrukt-ra-2026-10-11T104439.png
security:
- kind: authentication
  name: Felhő — Magyar üzleti infrastruktúra Authentication
  slug: felh-magyar-zleti-infrastrukt-ra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Felhő — Magyar üzleti infrastruktúra Domain Security
  slug: felh-magyar-zleti-infrastrukt-ra-domain-security
  summary_line: TLSv1.3 · DMARC
slug: felh-magyar-zleti-infrastrukt-ra
tags:
- Company Data
- Business Verification
- Domains
- WHOIS/RDAP
- Hungary
- Registry Data
- Financial Data
website: https://felho.hu
---
