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
- group: build
  href: https://artifacts.apis.io/yenmo/integrations/yenmo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/yenmo-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/yenmo/plans/yenmo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yenmo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/yenmo/llms/yenmo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yenmo-llms.txt
- group: other
  href: https://artifacts.apis.io/yenmo/hosts/yenmo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yenmo-hosts.yml
- group: other
  href: https://artifacts.apis.io/yenmo/vendors/yenmo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yenmo-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: auth
  href: https://artifacts.apis.io/yenmo/security/yenmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yenmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yenmo.in/
- group: company
  title: ''
  type: About
  url: https://yenmo.in/about
- group: company
  title: ''
  type: Blog
  url: https://yenmo.in/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://yenmo.in/charges
- group: auth
  title: ''
  type: Compliance
  url: https://yenmo.in/compliance
- group: company
  title: ''
  type: PartnerProgram
  url: https://partner.yenmo.in/
- group: operate
  title: ''
  type: Support
  url: mailto:support@yenmo.in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yenmo.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yenmo.in/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/YenmoIn
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/in/app/yenmo-mutual-funds-loans/id6477531049
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=in.yenmo
created: '2026-12-24'
description: Yenmo (Yenmo Technologies Private Limited, Bengaluru, India; Y Combinator-backed) is a digital lending platform that lets Indian investors borrow against their mutual funds and shares without selling them. It offers a loan against mutual funds (LAMF) as a 3-year credit line with interest-only repayment, no annual fee and no foreclosure charges, fetching and pledging eligible holdings digitally and lending through RBI-regulated partners such as Bajaj Finance and DSP Finance. Yenmo is also an AMFI-registered mutual fund distributor and runs a partner program for distributors.
image: https://yenmo.in/opengraph-image.png
layout: provider
modified: '2026-12-24'
name: Yenmo
nav: Providers
network: true
overview: 'Yenmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Loan Against Mutual Funds, and Mutual Funds.


  Yenmo''s developer surface includes documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Yenmo Plans Pricing
  plan_count: 1
  slug: yenmo-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yenmo Domain Security
  slug: yenmo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yenmo
tags:
- Company
- Fintech
- Lending
- Loan Against Mutual Funds
- Mutual Funds
- Securities-Backed Lending
- India
- Y Combinator
website: https://yenmo.in/
---
