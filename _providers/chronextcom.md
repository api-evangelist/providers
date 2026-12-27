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
  href: https://artifacts.apis.io/chronextcom/hosts/chronextcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chronextcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/chronextcom/vendors/chronextcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chronextcom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chronextcom/security/chronextcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chronextcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/chronextcom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chronext.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chronext.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.chronext.com/imprint
- group: commercial
  href: https://artifacts.apis.io/chronextcom/terms/chronextcom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chronextcom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chronextcom/privacy/chronextcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chronextcom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chronextcom/eligibility/chronextcom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chronextcom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chronextcom/ai-preferences/chronextcom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chronextcom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chronextcom/data-license/chronextcom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chronextcom-data-license.yml
created: '2026-10-08'
description: Chronextcom is a luxury watch retailer based in Germany, offering certified pre-owned and new high-end watches from brands such as Rolex, Omega, Patek Philippe, Audemars Piguet, and Cartier. The company provides secure online purchasing, free delivery, a 14‑day return policy, and a dedicated customer service team. Their platform includes detailed product pages, a blog, and a contact center, positioning Chronext as a trusted source for premium timepieces.
layout: provider
modified: '2026-10-08'
name: Chronextcom
nav: Providers
network: true
overview: Chronextcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luxury, Watches, E-Commerce, and Germany.
random_paper: 34
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chronextcom/chronextcom-2026-11-03T124114.png
security:
- kind: domain-security
  name: Chronextcom Domain Security
  slug: chronextcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chronextcom
tags:
- Company
- Luxury
- Watches
- E-Commerce
- Germany
website: https://equityzen.com/company/chronextcom
---
