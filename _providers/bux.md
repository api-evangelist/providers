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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://bux.com/feed/
- group: company
  title: ''
  type: Website
  url: https://bux.com/
- group: operate
  title: ''
  type: Support
  url: https://support.bux.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://bux.com/fees/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bux.com/documents/BUX-Client-Agreement-EN.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.bux.com/legal/20241216-BUX-By-ABN-Privacy-Notice-EN.docx.pdf
- group: auth
  title: ''
  type: Security
  url: https://bux.com/bux-security/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://hackerone.com/abn_amro_vdp
- group: auth
  href: https://artifacts.apis.io/bux/security/bux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bux-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bux/terms/bux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bux/privacy/bux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bux-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bux/eligibility/bux-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bux-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bux/data-license/bux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bux-data-license.yml
created: '2026-07-17'
description: BUX is a European neobroker and mobile-first investing app operated by BUX B.V., a subsidiary of ABN AMRO. It lets retail investors across Europe buy and sell individual stocks and ETFs commission-free starting from as little as EUR 10, build automated BUX Investment Plans (thematic and expert-built portfolios), and earn interest on uninvested cash across BUX Basic, Plus, and Prime account tiers. BUX is authorised and regulated by the Dutch Authority for the Financial Markets (AFM), with client financial instruments and money held in segregated custody via ABN AMRO Clearing and deposits protected up to EUR 100,000 under the Dutch Deposit Guarantee Scheme. BUX does not publish a public developer API or SDKs; this profile captures the company's identity, legal, and security posture for the API Evangelist network.
image: https://bux.com/wp-content/uploads/2026/03/BUX-2166_SimplifiedGraph_16x9-scaled.jpg
layout: provider
modified: '2026-10-06'
name: BUX
nav: Providers
network: true
overview: 'BUX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Neobroker, and Brokerage.


  BUX''s developer surface includes support, pricing, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 20.6
      score: 28.1
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bux/bux-2026-07-25T204125.png
security:
- kind: domain-security
  name: BUX Domain Security
  slug: bux-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BUX Vulnerability Disclosure
  slug: bux-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: bux
tags:
- Company
- Fintech
- Investing
- Neobroker
- Brokerage
- Stocks
- ETFs
- Europe
- Wealth Management
website: https://bux.com/
---
