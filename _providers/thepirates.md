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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/thepirates/llms/thepirates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thepirates-llms.txt
- group: other
  href: https://artifacts.apis.io/thepirates/hosts/thepirates-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thepirates-hosts.yml
- group: other
  href: https://artifacts.apis.io/thepirates/vendors/thepirates-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thepirates-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thepirates/security/thepirates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thepirates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thepirates.co.kr/
- group: other
  title: 인어교주해적단 (Seafood Market Prices Platform)
  type: Application
  url: https://tpirates.com/
- group: operate
  title: Contact
  type: Support
  url: https://thepirates.co.kr/18
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/%EC%9D%B8%EC%96%B4%EA%B5%90%EC%A3%BC%ED%95%B4%EC%A0%81%EB%8B%A8
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/pirates_fishlove
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/thepirates
created: '2026-12-23'
description: The Pirates (THE PIRATES, 더파이러츠, The Pirates Co., Ltd.) is a Seoul, South Korea seafood company founded in 2018. It runs 인어교주해적단 (tpirates.com), a consumer platform with same-day seafood prices from fish markets across Korea such as Noryangjin and Garak, along with in-season seafood information, market store reviews and ordering, and wholesale supply to restaurants. Its corporate site describes a global seafood trading business that connects buyers and suppliers of live, fresh and frozen marine products. The company publishes no public developer API or documentation.
image: https://cdn.imweb.me/upload/S20220214bf5f1c7f65f27/d36eff11b2ca5.png
layout: provider
modified: '2026-12-23'
name: The Pirates
nav: Providers
network: true
overview: 'The Pirates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Seafood, Marketplace, Food, and Wholesale.


  The Pirates'' developer surface includes support, YouTube channel, and 8 more developer resources.'
plans:
- name: The Pirates Plans Pricing
  plan_count: 0
  slug: thepirates-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: The Pirates Rate Limits
  slug: thepirates-rate-limits
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Pirates Domain Security
  slug: thepirates-domain-security
  summary_line: TLSv1.3
slug: thepirates
tags:
- Company
- Seafood
- Marketplace
- Food
- Wholesale
- E-Commerce
- South Korea
website: https://thepirates.co.kr/
---
