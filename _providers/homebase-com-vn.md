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
- group: other
  href: https://artifacts.apis.io/homebase-com-vn/hosts/homebase-com-vn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homebase-com-vn-hosts.yml
- group: other
  href: https://artifacts.apis.io/homebase-com-vn/vendors/homebase-com-vn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homebase-com-vn-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homebase.com.vn/privacypolicy
- group: auth
  href: https://artifacts.apis.io/homebase-com-vn/security/homebase-com-vn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homebase-com-vn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homebase.com.vn/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://homebase.com.vn/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Homebase cung cấp các sản phẩm tài chính dễ tiếp cận giúp người dùng có thể đầu tư cũng như sở hữu bất động sản theo cách tốt nhất cho bản thân. Homebase là nền tảng tài chính tại Việt Nam, cung cấp giải pháp cho người mua nhà, chủ nhà và nhà đầu tư, hỗ trợ giao dịch bất động sản và các dịch vụ tài chính liên quan, nhằm mang lại trải nghiệm đầu tư an toàn và hiệu quả cho khách hàng.
image: https://homebase.com.vn/_ycode/assets/app55435/images/0JPiyXk9ANViD8futKxW1QV1wYSMxANDL2cydP5m-published.png
layout: provider
modified: '2026-12-17'
name: Homebase
nav: Providers
network: true
overview: Homebase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Real Estate, Investment, Vietnam, and Platform.
random_paper: 33
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Homebase Domain Security
  slug: homebase-com-vn-domain-security
  summary_line: TLSv1.3
slug: homebase-com-vn
tags:
- Finance
- Real Estate
- Investment
- Vietnam
- Platform
- Company
website: https://homebase.com.vn/
---
