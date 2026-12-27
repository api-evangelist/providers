---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/iboxchain/plans/iboxchain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iboxchain-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/iboxchain/errors/iboxchain-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/iboxchain-decline-codes.yml
- group: other
  href: https://artifacts.apis.io/iboxchain/hosts/iboxchain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iboxchain-hosts.yml
- group: build
  href: https://artifacts.apis.io/iboxchain/integrations/iboxchain-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/iboxchain-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/iboxchain/security/iboxchain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iboxchain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iboxchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iboxchain.com/
- group: company
  title: ''
  type: About
  url: https://www.iboxchain.com/about/introduce
- group: company
  title: ''
  type: News
  url: https://www.iboxchain.com/about/corporate
- group: start
  title: ''
  type: SignUp
  url: https://www.iboxchain.com/apply
- group: start
  title: ''
  type: Login
  url: https://haoda.iboxpay.com/
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.iboxchain.com/addus/index
created: '2026-12-16'
description: iBoxChain (深圳盒子信息科技有限公司, Shenzhen iBOXCHAIN Information Technology Co., Ltd., also known as 盒子科技 / iBoxPay) is a Shenzhen-based payments and digital commerce company founded in 2011. It began as one of China's early mobile card reader (mPOS) providers with its 钱盒 card reader certified through China UnionPay, and now offers merchants interconnected digital commerce services, including merchant acquiring, the Haoda (好哒) merchant service platform and AI-driven merchant tools (iBOXAI, iBoxWork), plus an agent/channel partner program. Backed by Atomico. No public developer API documentation was found on its website.
image: https://www.iboxchain.com/public/images/new/index/iboxchain-logo-66065f0ead.png
layout: provider
modified: '2026-12-16'
name: iBoxChain
nav: Providers
network: true
overview: 'iBoxChain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile Payments, mPOS, and Merchant Services.


  iBoxChain''s developer surface includes documentation, product news, signup flow, and 9 more developer resources.'
plans:
- name: iBoxChain Plans Pricing
  plan_count: 4
  slug: iboxchain-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: iBoxChain Rate Limits
  slug: iboxchain-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: iBoxChain Domain Security
  slug: iboxchain-domain-security
  summary_line: TLSv1.2
slug: iboxchain
tags:
- Company
- Payments
- Mobile Payments
- mPOS
- Merchant Services
- Fintech
- China
website: https://www.iboxchain.com/
---
