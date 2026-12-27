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
- group: auth
  href: https://artifacts.apis.io/petal/security/petal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.petalcard.com/
- group: company
  title: ''
  type: Blog
  url: https://www.petalcard.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.petalcard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tilt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tilt.com/privacy/
- group: agent
  href: https://artifacts.apis.io/petal/llms/petal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petal-llms.txt
- group: commercial
  href: https://artifacts.apis.io/petal/terms/petal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/petal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/petal/eligibility/petal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/petal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/petal/ai-preferences/petal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/petal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/petal/data-license/petal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/petal-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Petal is a direct-to-consumer Visa card issuer whose only integration surface is the private nginx origin behind its mobile apps at api.petalcard.com, which serves a bare 404 at every documented-spec path and is not accompanied by any developer portal, reference or SDK.
  evidence:
  - status: 404
    url: https://api.petalcard.com/openapi.json
  - status: 404
    url: https://www.petalcard.com/developers
  - status: 0
    url: https://developers.petalcard.com/
  - status: 404
    url: https://www.petalcard.com/llms.txt
  - status: 200
    url: https://www.petalcard.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Petal is a New York-based consumer fintech that issues Visa credit cards aimed at people with limited or no credit history, underwriting applicants from their bank-account cash flow (its proprietary CashScore metric) rather than a traditional credit score alone. Its Petal 1, Petal 1 Rise and Petal 2 cards are issued by WebBank, and the business is now part of the Tilt family of consumer finance brands (Tilt Card, Inc., NMLS #2295169). Petal reaches customers through iOS and Android apps plus a web dashboard and help center. It is a direct-to-consumer card issuer: as of this profile it operates no developer program, publishes no API documentation, and exposes no machine-readable API contract on any of its public hosts.'
image: https://cdn.prod.website-files.com/636a6f81a287f5628189d717/6377fffaa265e3a2b2945444_petal-og%20(1).jpg
layout: provider
modified: '2026-08-05'
name: Petal
nav: Providers
network: true
overview: 'Petal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Credit Cards, and Consumer Finance.


  Petal''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petal/petal-2026-09-02T151111.png
security:
- kind: domain-security
  name: Petal Domain Security
  slug: petal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: petal
tags:
- Company
- Financial Services
- Fintech
- Credit Cards
- Consumer Finance
- Credit Building
- Lending
website: https://www.petalcard.com/
---
