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
- group: build
  href: https://artifacts.apis.io/iboxpay/packages/iboxpay-packages.yml
  title: ''
  type: SDKs
  url: packages/iboxpay-packages.yml
- group: build
  href: https://artifacts.apis.io/iboxpay/packages/iboxpay-packages.yml
  title: ''
  type: Packages
  url: packages/iboxpay-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iboxpay
- group: other
  href: https://artifacts.apis.io/iboxpay/hosts/iboxpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iboxpay-hosts.yml
- group: auth
  href: https://artifacts.apis.io/iboxpay/security/iboxpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iboxpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iboxpay.com
coverage:
  checked: '2026-12-23'
  detail: Homepage homepage (https://www.iboxpay.com) loads a JavaScript‑rendered site without machine‑readable spec links.
  evidence:
  - status: 200
    url: https://www.iboxpay.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: 盒子科技（Iboxpay）是一家专注于为线下小微商户提供智能支付与AI运营解决方案的科技公司。通过自研的AI硬件与支付系统，帮助门店实现收银、营销、数据分析等全链路数字化，提升运营效率并降低人力成本。公司成立于2011年，总部位于深圳，并在上海、成都、济南等地设有分支机构，已服务超过200万创业者。
layout: provider
modified: '2026-12-03'
name: 盒子科技
nav: Providers
network: true
overview: 盒子科技 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Commerce, Artificial Intelligence, and China.
random_paper: 4
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.75
      facet: regulatory
      mean: 19.5
      score: 1.2
      weight: 0.15
    base: 5.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 4.8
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
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iboxpay/iboxpay-2026-12-08T215743.png
security:
- kind: domain-security
  name: 盒子科技 Domain Security
  slug: iboxpay-domain-security
  summary_line: DMARC
slug: iboxpay
tags:
- Payments
- Fintech
- Commerce
- Artificial Intelligence
- China
website: https://www.iboxpay.com
---
