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
  href: https://artifacts.apis.io/amalan/security/amalan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amalan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amalan.com
- group: company
  title: ''
  type: Blog
  url: https://blog.amalan.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://blog.amalan.com/biaya-layanan/
- group: operate
  title: ''
  type: Support
  url: https://amalan.com/id/faq
- group: start
  title: ''
  type: Login
  url: https://www.web.amalan.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amalan.com/id/ketentuan-layanan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amalan.com/id/kebijakan-privasi
- group: other
  href: https://artifacts.apis.io/amalan/eligibility/amalan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amalan-eligibility.yml
created: '2026-07-17'
description: Amalan (amalan International) is an Indonesian financial-services technology company headquartered in Jakarta and registered with Indonesia's Financial Services Authority (OJK). It helps distressed consumers and small-business owners restructure and refinance credit-card debt, personal loans (KTA), online loans (pinjol), and mortgages back toward creditworthiness. Its consumer platform provides a debt-relief negotiation program, amalanPROTECT protection against unethical debt collectors, Credit Score by amalan credit-score checks and history reports, and Credit Checkup loan-rejection consultation. Amalan is not a lender and does not take deposits or originate loans. It is backed by 500 Global. The company runs a consumer web app and marketing/blog site but publishes no public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amalan.png
layout: provider
modified: '2026-07-17'
name: Amalan
nav: Providers
network: true
overview: 'Amalan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Debt Management, and Lending.


  Amalan''s developer surface includes engineering blog, pricing, support, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 7.6
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amalan/amalan-2026-07-25T195915.png
security:
- kind: domain-security
  name: Amalan Domain Security
  slug: amalan-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: amalan
tags:
- Company
- Financial Services
- Fintech
- Debt Management
- Lending
- Credit Score
- Consumer
- Indonesia
website: https://amalan.com
---
