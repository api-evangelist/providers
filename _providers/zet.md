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
  href: https://artifacts.apis.io/zet/security/zet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zetapp.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zetapp.in/privacy-policy
- group: other
  href: https://artifacts.apis.io/zet/privacy/zet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zet-privacy-policy.yml
created: '2026-07-17'
description: Zet is a Bengaluru, India fintech that helps unserved and underserved Indians enter the formal credit system. Its core product is a fixed-deposit-backed (FD-backed) secured credit card starting at very low deposits, requiring no income proof or prior credit history, alongside credit-score monitoring and improvement tools, UPI payments, cashback rewards, a ZET Plus subscription tier, and a ZET Fixit credit-report error-resolution service. Backed by General Catalyst and Sequoia Capital, Zet operates as a consumer mobile app (iOS and Android) and, as of this enrichment pass, exposes no public developer platform, API, OpenAPI, or documented developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zet.png
layout: provider
modified: '2026-07-21'
name: Zet
nav: Providers
network: true
overview: Zet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit, Credit Cards, and Payments.
random_paper: 19
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 4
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
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zet/zet-2026-09-02T171700.png
security:
- kind: domain-security
  name: Zet Domain Security
  slug: zet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zet
tags:
- Company
- Fintech
- Credit
- Credit Cards
- Payments
- Financial Services
- Consumer
- India
website: https://www.zetapp.in/
---
