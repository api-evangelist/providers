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
  href: https://artifacts.apis.io/baton-systems/security/baton-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baton-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.batonsystems.com
- group: company
  title: ''
  type: Blog
  url: https://batonsystems.com/insights/blog-posts/
- group: company
  title: ''
  type: BlogRSS
  url: https://batonsystems.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://batonsystems.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://batonsystems.com/privacy-policy-terms/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://batonsystems.com/privacy-policy-terms/#privacy
- group: commercial
  href: https://artifacts.apis.io/baton-systems/terms/baton-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baton-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baton-systems/privacy/baton-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baton-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baton-systems/eligibility/baton-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baton-systems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/baton-systems/data-license/baton-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baton-systems-data-license.yml
created: '2026-07-17'
description: Baton Systems is a post-trade settlement and payments technology provider founded in 2016, headquartered in Silicon Valley with offices in London, New York, and Chennai. Its CORE platform (Core-FX, Core-Payments, Core-Liquidity, and Core-Collateral) uses distributed ledger technology (DLT) and payment-versus-payment (PvP) settlement to orchestrate real-time FX settlement, intraday liquidity management, collateral optimization, and post-trade payment control for global banks and financial institutions. Baton operates a live FX PvP settlement service and processes roughly USD 30 billion daily for seven of the nine largest Western global systemically important banks, having settled trillions in aggregate value. Data flows integrate over APIs and standard financial formats including ISO 20022, SWIFT MT, FIXML, and XML.
image: https://batonsystems.com/wp-content/uploads/2025/10/Baton_Master-Logo-01-scaled.png
layout: provider
modified: '2026-07-18'
name: Baton Systems
nav: Providers
network: true
overview: 'Baton Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Post-Trade, Settlement, and Payments.


  Baton Systems'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baton-systems/baton-systems-2026-07-25T202436.png
security:
- kind: domain-security
  name: Baton Systems Domain Security
  slug: baton-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: baton-systems
tags:
- Company
- Fintech
- Post-Trade
- Settlement
- Payments
- Foreign Exchange
- Liquidity
- Collateral
- DLT
- Banking
website: https://www.batonsystems.com
---
