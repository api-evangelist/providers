---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/7-chord/plans/7-chord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7-chord-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.7-chord.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.7-chord.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.7-chord.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://www.7-chord.com/subscribe
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.7-chord.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.7-chord.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@7-chord.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/7-chord/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/7chordbd
- group: auth
  href: https://artifacts.apis.io/7-chord/security/7-chord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7-chord-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/7-chord/terms/7-chord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/7-chord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/7-chord/privacy/7-chord-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7-chord-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/7-chord/eligibility/7-chord-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/7-chord-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/7-chord/data-license/7-chord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/7-chord-data-license.yml
created: '2026-07-17'
description: 7 Chord is a New York-based financial technology company providing AI-driven, real-time pricing and analytics for fixed income (corporate bond) markets. Its flagship engine, BondDroid, ingests 100 million-plus data points per day - firm and indicative quotes, post-trade prints, and macro and country risk factors - and distills them into risk-neutral bid, ask, and mid prices, yields, and option-adjusted spreads, including for thinly traded bonds. Founded in 2017, 7 Chord delivers BondDroid pricing in streaming, delayed, and historical bulk formats, and can run behind a client's firewall so proprietary data never leaves their environment. Its pricing powers platforms including Broadridge's LTX, TS Imagine, and PortfolioBI, and is distributed through partners such as Bonds.com and Dewey Data.
image: https://www.7-chord.com/static/media/logoOpt.85b87e25.png
layout: provider
modified: '2026-10-06'
name: 7 Chord
nav: Providers
network: true
overview: '7 Chord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fixed Income, Bond Pricing, and Artificial Intelligence.


  7 Chord''s developer surface includes engineering blog, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: 7 Chord Plans Pricing
  plan_count: 3
  slug: 7-chord-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.06
      facet: regulatory
      mean: 20.6
      score: 6.9
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7-chord/7-chord-2026-07-25T181227.png
security:
- kind: domain-security
  name: 7 Chord Domain Security
  slug: 7-chord-domain-security
  summary_line: DNSSEC · DMARC
slug: 7-chord
tags:
- Company
- Financial Services
- Fixed Income
- Bond Pricing
- Artificial Intelligence
- Market Data
- Fintech
- Credit Trading
- Analytics
website: https://www.7-chord.com/
---
