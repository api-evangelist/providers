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
  url: https://www.onepay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.onepay.com
- group: operate
  title: ''
  type: Support
  url: https://www.onepay.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.onepay.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onepay.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onepay.com/privacy
- group: agent
  href: https://artifacts.apis.io/onepay/llms/onepay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onepay-llms.txt
- group: auth
  href: https://artifacts.apis.io/onepay/security/onepay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onepay-domain-security.yml
- group: other
  href: https://artifacts.apis.io/onepay/privacy/onepay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onepay-privacy-policy.yml
created: '2026-07-17'
description: OnePay is a Walmart-backed financial technology company that delivers mobile banking and money services through a single consumer app, with banking provided by Coastal Community Bank or Lead Bank (Members FDIC). The app bundles everyday checking and high-yield savings, a Credit Builder loan and credit score monitoring, the OnePay CashRewards Mastercard credit card, buy-now-pay-later (OnePay Later, powered by Klarna/WebBank), a digital wallet, commission-free stock and ETF investing (cleared by DriveWealth), crypto buying (powered by Zero Hash), free tax filing, global transfers (powered by MoneyGram), and cash back tied to Walmart. Originally launched as ONE (One Finance), OnePay is backed by Ribbit Capital and Walmart. It operates a gated developer/partner surface at developer.onepay.com (currently access-controlled) rather than a public API program.
image: https://images.ctfassets.net/e3a511gf6wvh/0ULSOJzwUX4jcd2a0YF7W/3795aa7f6aa92e00e7c91370a94a4ec5/Image.png?w=1200&fm=jpg&q=80
layout: provider
modified: '2026-07-20'
name: OnePay
nav: Providers
network: true
overview: 'OnePay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Mobile Banking, Payments, and Consumer Finance.


  OnePay''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/onepay/onepay-2026-08-07T190337.png
security:
- kind: domain-security
  name: OnePay Domain Security
  slug: onepay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onepay
tags:
- Company
- Fintech
- Mobile Banking
- Payments
- Consumer Finance
- Credit
- Investing
- Cryptocurrency
- Walmart
website: https://www.onepay.com
---
