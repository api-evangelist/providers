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
  url: https://growxcd.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growxcd.com/privacy-and-policy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growxcd.com/assets/Pdf/Terms-and-Conditions.pdf
- group: operate
  title: ''
  type: Support
  url: https://growxcd.com/contact
- group: auth
  href: https://artifacts.apis.io/growxcd/security/growxcd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growxcd-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/growxcd/terms/growxcd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/growxcd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/growxcd/eligibility/growxcd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/growxcd-eligibility.yml
created: '2026-07-17'
description: GrowXCD (GrowXCD Finance Private Limited) is an RBI-registered Non-Banking Financial Company (NBFC) headquartered in Chennai, India, focused on accelerating business growth for the small businesses and self-employed customers that form the backbone of India's economy. Its lending products include Grow Shubam small-ticket mortgage loans, Loan Against Property (LAP) secured lending, and unsecured loans up to Rs 25 lakh with tenures of 12 to 60 months, delivered through a minimal-documentation digital process with swift approvals and repayment via eMandate or NACH auto-debit. GrowXCD is a portfolio company of Prosus Ventures. It publishes a consumer website and statutory policy documents but does not currently expose a public developer portal, API, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/growxcd.png
layout: provider
modified: '2026-07-19'
name: GrowXCD
nav: Providers
network: true
overview: 'GrowXCD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, NBFC, and Financial Services.


  GrowXCD''s developer surface includes support and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growxcd/growxcd-2026-07-25T220402.png
security:
- kind: domain-security
  name: GrowXCD Domain Security
  slug: growxcd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: growxcd
tags:
- Company
- Fintech
- Lending
- NBFC
- Financial Services
- India
- Loans
- Mortgage
website: https://growxcd.com
---
