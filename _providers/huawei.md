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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Huawei's developer portal provides API documentation and resources for Huawei services.
  name: Huawei Developer Portal
  slug: huawei-developer-portal
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/huawei/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/huawei/llms/huawei-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huawei-llms.txt
- group: other
  href: https://artifacts.apis.io/huawei/hosts/huawei-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huawei-hosts.yml
- group: other
  href: https://artifacts.apis.io/huawei/vendors/huawei-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huawei-vendors.yml
- group: build
  href: https://artifacts.apis.io/huawei/packages/huawei-packages.yml
  title: ''
  type: SDKs
  url: packages/huawei-packages.yml
- group: build
  href: https://artifacts.apis.io/huawei/packages/huawei-packages.yml
  title: ''
  type: Packages
  url: packages/huawei-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.huawei.com/en/trust-center
- group: operate
  title: ''
  type: Support
  url: https://consumer.huawei.com/en/support/
- group: auth
  title: ''
  type: Security
  url: https://e.huawei.com/en/products/security/usg6800g
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.huawei.com/en/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.huawei.com/en/news
- group: company
  title: ''
  type: Blog
  url: https://blog.huawei.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.huawei.com/consumer/cn/llms/docs-getting-started.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developer.huawei.com/
- group: start
  href: https://developer.huaweicloud.com/
  title: ''
  type: DeveloperPortal
  url: https://developer.huaweicloud.com/?utm_source=hdhome&amp;utm_adplace=AdPlace070853
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Huawei
- group: auth
  href: https://artifacts.apis.io/huawei/security/huawei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huawei-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huawei.com
coverage:
  checked: '2026-12-03'
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.huawei.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Huawei Technologies Co., Ltd. is a global provider of information and communications technology (ICT) infrastructure and smart devices. The company offers a wide range of products and services, including telecom network equipment, consumer smartphones, cloud computing, AI solutions, and enterprise digital transformation tools. Huawei focuses on building a fully connected, intelligent world, emphasizing innovation, sustainability, and security across its diverse portfolio.
image: https://www-file.huawei.com/dam/asset/view/1925d2d933444b1d9a2649e4998948cc.png
layout: provider
modified: '2026-12-03'
name: Huawei
nav: Providers
network: true
overview: 'Huawei is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Cloud, Artificial Intelligence, and Consumer Electronics.


  Huawei''s developer surface includes support, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 20.4
      score: 13.0
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huawei/huawei-2026-12-08T215319.png
security:
- kind: domain-security
  name: Huawei Domain Security
  slug: huawei-domain-security
  summary_line: TLSv1.2 · DMARC
slug: huawei
tags:
- Company
- Telecommunications
- Cloud
- Artificial Intelligence
- Consumer Electronics
website: https://www.huawei.com
---
