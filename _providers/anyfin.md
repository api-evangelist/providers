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
- group: auth
  href: https://artifacts.apis.io/anyfin/security/anyfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyfin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.anyfin.com
- group: company
  title: ''
  type: Blog
  url: https://anyfin.com/sv_SE/blog/all
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anyfin.com/sv_SE/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.anyf.in/legal/se/general_terms_app_web
- group: operate
  title: ''
  type: Support
  url: https://anyfin.com/sv_SE/faq
- group: other
  href: https://artifacts.apis.io/anyfin/privacy/anyfin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anyfin-privacy-policy.yml
created: '2026-07-17'
description: Anyfin is a Swedish consumer-fintech company that helps people lower the cost of their existing debt. Through its mobile app, customers photograph or import a current loan, credit card, or installment plan and Anyfin offers to refinance and consolidate it at a lower interest rate into a single monthly payment. Products span personal loans, credit-card and installment refinancing, car loans, debt consolidation, credit-score checking (via UC) and optional payment-protection insurance (via AXA). Founded in 2018 and backed by Accel, EQT Ventures and Northzone, Anyfin operates primarily in the Swedish market. It exposes no public developer API or developer portal; its api.anyf.in backend serves the consumer app only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anyfin.png
layout: provider
modified: '2026-07-17'
name: Anyfin
nav: Providers
network: true
overview: 'Anyfin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Lending, and Consumer Credit.


  Anyfin''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/anyfin/anyfin-2026-07-25T200505.png
security:
- kind: domain-security
  name: Anyfin Domain Security
  slug: anyfin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anyfin
tags:
- Company
- Consumer
- Fintech
- Lending
- Consumer Credit
- Loan Refinancing
- Debt Consolidation
- Personal Finance
- Sweden
website: http://www.anyfin.com
---
