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
    consent_identity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/clever-real-estate/hosts/clever-real-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clever-real-estate-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleverrealtors.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleverrealtors.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://cleverrealtors.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/clever-real-estate/security/clever-real-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clever-real-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleverrealtors.com
- group: commercial
  href: https://artifacts.apis.io/clever-real-estate/terms/clever-real-estate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clever-real-estate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clever-real-estate/privacy/clever-real-estate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clever-real-estate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clever-real-estate/eligibility/clever-real-estate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clever-real-estate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clever-real-estate/ai-preferences/clever-real-estate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clever-real-estate-ai-preferences.yml
coverage:
  checked: '2026-10-09'
  detail: The provider's website does not offer a developer program or public API documentation.
  evidence:
  - status: 200
    url: https://cleverrealtors.com
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Clever Real Estate operates a real‑estate brokerage platform based in Dallas, Texas, offering a low‑commission model for buying, selling, and renting properties. The site provides tools for agents, listings, community information, and a streamlined process for clients, emphasizing customer service and transparency. It includes a public API for accessing property data, agent details, and transaction services, supporting integration with third‑party real‑estate applications.
image: https://cleverrealtors.com/wp-content/uploads/2026/07/output1-11.webp
layout: provider
modified: '2026-10-08'
name: Clever Real Estate
nav: Providers
network: true
overview: 'Clever Real Estate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, Dallas, and Low Commission.


  Clever Real Estate''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clever-real-estate/clever-real-estate-2026-11-03T124407.png
security:
- kind: domain-security
  name: Clever Real Estate Domain Security
  slug: clever-real-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clever-real-estate
tags:
- Real Estate
- Brokerage
- Dallas
- Low Commission
website: https://cleverrealtors.com
---
