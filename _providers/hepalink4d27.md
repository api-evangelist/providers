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
- description: API reference not publicly available; site renders JS shell with no machine-readable spec.
  name: Hepalink API
  slug: hepalink-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hepalink4d27/hosts/hepalink4d27-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hepalink4d27-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hepalink4d27/security/hepalink4d27-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hepalink4d27-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hepalink.com
coverage:
  checked: '2026-12-23'
  detail: Front page renders a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.hepalink.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: 深圳市海普瑞药业集团股份有限公司（Hepalink）成立于1998年，总部位于中国深圳，是一家全球化的生物制药企业，拥有A+H双融资平台。公司业务覆盖肝素全产业链、生物大分子CDMO以及创新药物的投资、开发和商业化，服务全球患者，提供高质量安全有效的药物和健康服务。海普瑞在50多个国家和地区设有业务，致力于满足临床未满足需求，推动创新药物研发和生产。公司通过其研发、生产和商业化能力，构建了肝素业务闭环布局，并积极开展CDMO业务和创新药项目，以实现全球健康价值。
layout: provider
modified: '2026-12-03'
name: 深圳市海普瑞药业集团股份有限公司
nav: Providers
network: true
overview: 深圳市海普瑞药业集团股份有限公司 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, China, Biotechnology, Healthcare, and Pharmaceuticals.
random_paper: 21
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 0.0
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
  previous_composite: 1.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hepalink4d27/hepalink4d27-2026-12-08T214415.png
security:
- kind: domain-security
  name: 深圳市海普瑞药业集团股份有限公司 Domain Security
  slug: hepalink4d27-domain-security
  summary_line: DMARC
slug: hepalink4d27
tags:
- Biopharma
- China
- Biotechnology
- Healthcare
- Pharmaceuticals
website: https://www.hepalink.com
---
