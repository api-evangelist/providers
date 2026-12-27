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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/impact-tech/well-known/impact-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/impact-tech-security.txt
- group: agent
  href: https://artifacts.apis.io/impact-tech/well-known/impact-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impact-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/impact-tech/vendors/impact-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/impact-tech-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/impact-tech/plans/impact-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/impact-tech-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/impact-tech/llms/impact-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impact-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/impact-tech/hosts/impact-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/impact-tech-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.impact.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://impact.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.impact.com
- group: start
  title: ''
  type: SignUp
  url: https://app.impact.com/signup/none/create-new-mediapartner-account-flow.ihtml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impact.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://impact.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://impact.com/news/agency-growth/
- group: start
  title: ''
  type: GettingStarted
  url: https://impact.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://impact.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.impact.com/
- group: company
  title: ''
  type: Website
  url: https://impact.com
- group: auth
  href: https://artifacts.apis.io/impact-tech/security/impact-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/impact-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/impact-tech/security/impact-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impact-tech-domain-security.yml
coverage:
  checked: '2026-12-04'
  detail: Provider documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://impact.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Impact Tech is a private technology company that provides data-driven solutions for financial markets, focusing on liquidity, secondary market trading, and investor services. The firm offers a platform that aggregates private company stock information, enabling accredited investors to buy and sell shares in pre-IPO companies. Impact Tech’s services include market analytics, compliance tools, and a marketplace for secondary transactions, aiming to increase transparency and efficiency in private capital markets. The company operates globally, serving venture capital firms, institutional investors, and qualified individual investors seeking exposure to emerging growth companies.
image: https://cdn.sanity.io/images/p4xy53k3/production/c5b4d3e52d5e0ca9fee14bc66d7a72efed82eea4-1200x630.png
layout: provider
modified: '2026-12-04'
name: Impact Tech
nav: Providers
network: true
overview: 'Impact Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Liquidity, Secondary Market, and Investor Services.


  Impact Tech''s developer surface includes support, signup flow, pricing, getting-started guide, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Impact Tech Plans Pricing
  plan_count: 4
  slug: impact-tech-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impact-tech/impact-tech-2026-12-08T220208.png
security:
- kind: domain-security
  name: Impact Tech Domain Security
  slug: impact-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Impact Tech Vulnerability Disclosure
  slug: impact-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: impact-tech
tags:
- Company
- Fintech
- Liquidity
- Secondary Market
- Investor Services
website: https://impact.com
---
