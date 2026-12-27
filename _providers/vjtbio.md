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
  href: https://artifacts.apis.io/vjtbio/hosts/vjtbio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vjtbio-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.vjtbio.com/news/
- group: auth
  href: https://artifacts.apis.io/vjtbio/security/vjtbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vjtbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vjtbio.com
coverage:
  checked: '2026-12-25'
  detail: The company provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.vjtbio.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 北京伟杰信生物科技有限公司是一家专注于动物创新药研发的高科技生物制药公司，致力于通过先进的哺乳动物细胞蛋白药物高效表达技术平台，开发动物繁殖、疫病防控及宠物疾病等领域的创新药物和生物制剂。公司拥有全球PCT专利布局，提供从药物设计、研发到中试生产、质量控制及注册申报的全链条产业化体系，旨在为全球动物健康提供安全、天然且高性价比的解决方案。
layout: provider
modified: '2026-12-24'
name: 北京伟杰信生物科技有限公司
nav: Providers
network: true
overview: 北京伟杰信生物科技有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Animal Health, Pharmaceuticals, Research and Development, and China.
random_paper: 14
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 3.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 北京伟杰信生物科技有限公司 Domain Security
  slug: vjtbio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vjtbio
tags:
- Biotechnology
- Animal Health
- Pharmaceuticals
- Research and Development
- China
website: https://www.vjtbio.com
---
