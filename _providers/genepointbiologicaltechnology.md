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
api_count: 1
apis:
- description: API documentation for Genepoint's automated sample storage solutions, as described on their product page.
  name: Automated Sample Storage API
  slug: automated-sample-storage-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Newsroom
  url: https://genepoint.cn/news/Badan-Riset-dan-Inovasi-Nasional.html
- group: other
  href: https://artifacts.apis.io/genepointbiologicaltechnology/hosts/genepointbiologicaltechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genepointbiologicaltechnology-hosts.yml
- group: auth
  href: https://artifacts.apis.io/genepointbiologicaltechnology/security/genepointbiologicaltechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genepointbiologicaltechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genepoint.cn
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genepoint.cn/privacy-policy.html
- group: company
  title: ''
  type: AboutUs
  url: https://genepoint.cn/about-genepoint/
- group: operate
  title: ''
  type: Contact
  url: https://genepoint.cn/service.html
coverage:
  checked: '2026-12-22'
  detail: Documentation docs at https://genepoint.cn/ is a JavaScript‑rendered site without a discoverable machine‑readable spec.
  evidence:
  - status: 200
    url: https://genepoint.cn/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: 基点生物致力于提供全面自主研发的自动化、智能化、全流程的生物资源低温保藏的创新解决方案。公司专注于自动化生物样本存储与管理，提供定制化的生物样本库解决方案，以满足科研和医疗机构的需求。我们提供从样本采集、处理、冷链存储到信息化管理的一站式服务，帮助提升科研效率和数据安全。
layout: provider
modified: '2026-12-02'
name: 基点生物
nav: Providers
network: true
overview: 基点生物 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Sample Storage, Automation, and Healthcare.
random_paper: 18
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genepointbiologicaltechnology/genepointbiologicaltechnology-2026-12-08T211614.png
security:
- kind: domain-security
  name: 基点生物 Domain Security
  slug: genepointbiologicaltechnology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genepointbiologicaltechnology
tags:
- Company
- Biotechnology
- Sample Storage
- Automation
- Healthcare
website: https://genepoint.cn
---
