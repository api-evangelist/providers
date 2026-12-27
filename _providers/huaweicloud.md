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
- group: agent
  href: https://artifacts.apis.io/huaweicloud/llms/huaweicloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huaweicloud-llms.txt
- group: other
  href: https://artifacts.apis.io/huaweicloud/hosts/huaweicloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huaweicloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/huaweicloud/vendors/huaweicloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huaweicloud-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: http://www.huaweicloud.com/news/1512571718813.html
- group: auth
  href: https://artifacts.apis.io/huaweicloud/security/huaweicloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huaweicloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huaweicloud.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.huaweicloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.huaweicloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.huaweicloud.com/intl/en-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.huaweicloud.com/intl/zh-cn/
- group: operate
  title: ''
  type: Support
  url: https://support.huaweicloud.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.huaweicloud.com/pricing/index.html
- group: start
  title: ''
  type: SignUp
  url: https://reg.huaweicloud.com/registerui/public/custom/register.html?locale=zh-cn&service=https%3A%2F%2Fdeveloper.huaweicloud.com%2F
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/huaweicloud/workspace
coverage:
  checked: '2026-10-03'
  detail: Developer portal returns HTML for OpenAPI endpoints, no machine-readable spec found.
  evidence:
  - status: 200
    url: https://developer.huaweicloud.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Huawei Cloud, the public cloud arm of Huawei Technologies, offers a comprehensive suite of cloud services including compute, storage, networking, AI, and big data solutions. It serves enterprises worldwide with flexible pricing, high performance, and strong security compliance, positioning itself as a major global IaaS and PaaS provider.
layout: provider
modified: '2026-10-03'
name: Huawei Cloud
nav: Providers
network: true
overview: 'Huawei Cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Infrastructure-as-a-Service, Platform-as-a-Service, and Artificial Intelligence.


  Huawei Cloud''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, and 8 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 18.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huaweicloud/huaweicloud-2026-10-11T105450.png
security:
- kind: domain-security
  name: Huawei Cloud Domain Security
  slug: huaweicloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: huaweicloud
tags:
- Company
- Cloud
- Infrastructure-as-a-Service
- Platform-as-a-Service
- Artificial Intelligence
website: https://www.huaweicloud.com
---
