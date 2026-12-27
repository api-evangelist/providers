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
- group: company
  title: ''
  type: Website
  url: https://aumet.com
- group: company
  title: ''
  type: About
  url: https://aumet.com/en/about-us/
- group: company
  title: ''
  type: Blog
  url: https://aumet.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://aumet.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://pulse.aumet.com/login/create-account
- group: start
  title: ''
  type: Login
  url: https://pulse.aumet.com/login
- group: operate
  title: ''
  type: Support
  url: https://aumet.com/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aumet.com/en/terms-conditions-en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aumet.com/en/privacy-policy-en/
- group: auth
  href: https://artifacts.apis.io/aumet/security/aumet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aumet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aumet/terms/aumet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aumet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aumet/privacy/aumet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aumet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aumet/eligibility/aumet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aumet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aumet/data-license/aumet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aumet-data-license.yml
created: '2026-07-17'
description: 'Aumet is a MENA-based healthtech company building an AI-first procurement and pharmacy operating system for healthcare. Its platform connects pharmaceutical manufacturers, distributors, and pharmacies through a B2B marketplace and a suite of pharmacy software: Pulse (point-of-sale, inventory, and smart reordering for individual pharmacies), Chain (multi-branch pharmacy management), and Enterprise (solutions for government health systems and hospitals). The platform adds AI-powered demand forecasting, procurement automation, price transparency, and analytics, and reports serving 12,000+ pharmacies and 1,000+ suppliers across Jordan, Egypt, and Saudi Arabia with over $1B in gross merchandise value and millions of transactions annually. Aumet is backed by 500 Global and Techstars.'
image: https://aumet.com/wp-content/uploads/2026/04/Aumet-White-Logo.png
layout: provider
modified: '2026-07-18'
name: Aumet
nav: Providers
network: true
overview: 'Aumet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Pharmaceuticals, and Procurement.


  Aumet''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aumet/aumet-2026-07-25T201732.png
security:
- kind: domain-security
  name: Aumet Domain Security
  slug: aumet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aumet
tags:
- Company
- Healthcare
- Pharmacy
- Pharmaceuticals
- Procurement
- Marketplace
- Supply Chain
- Health Tech
- ERP
- MENA
website: https://aumet.com
---
