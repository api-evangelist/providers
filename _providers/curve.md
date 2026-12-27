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
  url: https://www.curve.com
- group: operate
  title: Curve Help Centre
  type: Support
  url: https://help.curve.com/
- group: operate
  title: Curve Status
  type: StatusPage
  url: https://status.curve.com/
- group: company
  title: ''
  type: Blog
  url: https://www.curve.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.curve.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curve.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curve.com/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/curve/security/curve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curve-domain-security.yml
- group: other
  href: https://artifacts.apis.io/curve/privacy/curve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curve-privacy-policy.yml
created: '2026-07-17'
description: Curve is a London-based fintech, founded in 2015 by Shachar Bialick, that consolidates multiple debit and credit cards into a single smart card and mobile wallet. Its "over-the-top" banking platform lets customers spend from any linked Mastercard or Visa card, switch the funding source of a past purchase up to 120 days later with "Go Back in Time", avoid foreign-exchange fees, earn cashback, and pay in instalments with Curve Flex. Premium tiers (Curve Pay X / Pro / Pro+) add insurance, lounge access, and richer rewards. Curve is backed by Seedcamp and Speedinvest among others. Curve does not publish a public developer API — it acts as an open-banking consumer to aggregate customer account balances rather than exposing a provider API.
image: https://cdn.buttercms.com/OZb0mcqMQz6dq1j13OYV
layout: provider
modified: '2026-07-18'
name: Curve
nav: Providers
network: true
overview: 'Curve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Digital Wallet, and Cards.


  Curve''s developer surface includes support, engineering blog, pricing, and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/curve/curve-2026-07-25T210952.png
security:
- kind: domain-security
  name: Curve Domain Security
  slug: curve-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: curve
tags:
- Company
- Fintech
- Payments
- Digital Wallet
- Cards
- Open Banking
- Financial Services
website: https://www.curve.com
---
