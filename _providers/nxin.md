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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/nxin/hosts/nxin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nxin-hosts.yml
- group: build
  href: https://artifacts.apis.io/nxin/packages/nxin-packages.yml
  title: ''
  type: SDKs
  url: packages/nxin-packages.yml
- group: build
  href: https://artifacts.apis.io/nxin/packages/nxin-packages.yml
  title: ''
  type: Packages
  url: packages/nxin-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.nxin.com/
- group: auth
  href: https://artifacts.apis.io/nxin/security/nxin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nxin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nxin/security/nxin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nxin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nxin.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://nxin.com/mcp
  - status: 403
    url: https://gj.nxin.com/mcp
  - status: 200
    url: https://nxin.com
  - status: 200
    url: https://www.hiive.com/securities/nxin-stock
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: 北京农信互联科技集团有限公司（Nxin）是一家专注于农业互联网的高科技企业，致力于通过移动互联网、物联网、人工智能和大数据技术，为农牧企业提供数字化管理、智能化生产和一体化平台服务。公司构建了连接上下游的智慧农业云平台，实现企业经营管理在线化、智能化决策，提升运营效率，降低成本，并推动中国农业的数字化转型升级。公司总部位于北京朝阳区望京，已完成多轮融资，成为农业互联网领域的独角兽企业。
layout: provider
modified: '2026-12-17'
name: 北京农信互联科技集团有限公司
nav: Providers
network: true
overview: '北京农信互联科技集团有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, IoT, Artificial Intelligence, Cloud, and Enterprise.


  北京农信互联科技集团有限公司''s developer surface includes documentation and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    base: 8.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 北京农信互联科技集团有限公司 Domain Security
  slug: nxin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 北京农信互联科技集团有限公司 Vulnerability Disclosure
  slug: nxin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nxin
tags:
- Agriculture
- IoT
- Artificial Intelligence
- Cloud
- Enterprise
- Company
website: https://nxin.com
---
