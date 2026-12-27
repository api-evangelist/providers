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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.baubap.com/rss/
- group: company
  title: ''
  type: Website
  url: https://baubap.com
- group: operate
  title: ''
  type: Support
  url: https://soporte.baubap.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baubap.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baubap.com/politica-de-privacidad
- group: start
  title: ''
  type: SignUp
  url: https://play.google.com/store/apps/details?id=com.baubap
- group: agent
  href: https://artifacts.apis.io/baubap/llms/baubap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baubap-llms.txt
- group: auth
  href: https://artifacts.apis.io/baubap/security/baubap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baubap-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/baubap/terms/baubap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baubap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baubap/privacy/baubap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baubap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baubap/eligibility/baubap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baubap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/baubap/data-license/baubap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baubap-data-license.yml
created: '2026-07-17'
description: Baubap is a Mexican fintech offering instant personal microloans through an Android mobile app. Founded in 2018 in Mexico City by Roberto Salcedo and Luis Villarreal, it grants loans from $500 to roughly $9,000 MXN in minutes with no credit-bureau check and no income verification, using its own AI/ML-based alternative-scoring model to serve underbanked and no-credit-history borrowers. On-time repayment unlocks progressively larger amounts and helps users build a positive credit history. Baubap operates as a regulated SOFOM registered with CONDUSEF and supervised by CNBV, complying with Mexican data-protection and financial-security regulations. It has no public developer API; this profile captures the company's identity, its published /llms.txt, and its domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baubap.png
layout: provider
modified: '2026-10-06'
name: Baubap
nav: Providers
network: true
overview: 'Baubap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Microloans, and Consumer Finance.


  Baubap''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baubap/baubap-2026-07-25T202438.png
security:
- kind: domain-security
  name: Baubap Domain Security
  slug: baubap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baubap
tags:
- Company
- Fintech
- Lending
- Microloans
- Consumer Finance
- Financial Inclusion
- Mexico
- Mobile App
website: https://baubap.com
---
