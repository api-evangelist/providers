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
  href: https://artifacts.apis.io/lingjingworld/hosts/lingjingworld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lingjingworld-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lingjingworld/security/lingjingworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingjingworld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://lingjingworld.com
coverage:
  checked: '2026-12-06'
  detail: All OpenAPI discovery URLs on api.lingjingworld.com returned HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: http://api.lingjingworld.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-05'
description: 山东灵境文化传媒有限公司是一家专注于元宇宙技术应用的创新企业，提供元宇宙文旅、教育、企业、VR直播及影视制作等多元化服务。公司融合虚拟现实、增强现实、混合现实及NFT数字藏品技术，为客户打造沉浸式交互体验，助力企业数字化转型和品牌传播。公司拥有6000万人民币的投资，技术团队348人，合作企业588家，成功案例2500余项，致力于推动元宇宙在文旅、教育、企业培训等领域的落地应用。
layout: provider
modified: '2026-12-05'
name: 山东灵境文化传媒有限公司
nav: Providers
network: true
overview: 山东灵境文化传媒有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Metaverse, Education, and Enterprise.
random_paper: 2
score:
  band: minimal
  composite: 0.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.81
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lingjingworld/lingjingworld-2026-12-08T224806.png
security:
- kind: domain-security
  name: 山东灵境文化传媒有限公司 Domain Security
  slug: lingjingworld-domain-security
  summary_line: no transport/DNS hardening detected
slug: lingjingworld
tags:
- Company
- Virtual Reality
- Metaverse
- Education
- Enterprise
- Media
website: http://lingjingworld.com
---
