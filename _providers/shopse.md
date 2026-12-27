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
- group: other
  href: https://artifacts.apis.io/shopse/hosts/shopse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shopse-hosts.yml
- group: build
  href: https://artifacts.apis.io/shopse/integrations/shopse-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shopse-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/shopse/security/shopse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getshopse.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.getshopse.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getshopse.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://www.getshopse.com/press
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.getshopse.com/customer-faq
- group: operate
  title: ''
  type: Support
  url: https://www.getshopse.com/merchant-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getshopse.com/merchanttnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getshopse.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.getshopse.com/informationsecurity
- group: company
  title: ''
  type: Careers
  url: https://www.getshopse.com/career
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopse/
- group: other
  title: ''
  type: X
  url: https://x.com/ShopSeonX
coverage:
  checked: '2026-12-24'
  detail: ShopSe publishes no developer docs or API contract on getshopse.com (no /developers page; api.getshopse.com root is a 'Welcome to Shopse!' placeholder and its /graphql and /mcp return 401 to every request), while Razorpay's Optimizer guide has merchants enter 'ShopSe Production API Details', so the merchant API and its credentials go only to merchants ShopSe onboards.
  evidence:
  - status: 404
    url: https://www.getshopse.com/developers
  - status: 200
    url: https://api.getshopse.com/
  - status: 401
    url: https://api.getshopse.com/graphql
  - status: 200
    url: https://dashboard.getshopse.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-21'
description: ShopSe, operated by Newbazaar Technologies Private Limited (Mumbai, India), is an affordability and buy-now-pay-later (BNPL) checkout platform for merchants. It lets online and offline merchants offer No Cost EMI, credit card and debit card EMI, pre-approved EMI and loan options from multiple lenders and NBFCs at checkout to raise conversions. ShopSe does not publish public developer documentation or an API reference; merchants are onboarded through its partnerships team and a merchant dashboard.
image: https://framerusercontent.com/images/Z6NSZAM5o4Q0LpcMouGkI3Vs9Qs.svg
layout: provider
modified: '2026-12-24'
name: ShopSe
nav: Providers
network: true
overview: 'ShopSe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Buy Now Pay Later, EMI, and Payments.


  ShopSe''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShopSe Domain Security
  slug: shopse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shopse
tags:
- Company
- Fintech
- Buy Now Pay Later
- EMI
- Payments
- Lending
- Checkout
- India
website: https://www.getshopse.com/
---
