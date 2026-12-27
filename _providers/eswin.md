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
- description: 北京奕斯伟科技集团有限公司是一家专注于集成电路领域的高科技企业，提供芯片方案、硅材料、生态链开发等产品与服务。
  name: 北京奕斯伟科技集团有限公司 API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eswin/hosts/eswin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eswin-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eswin/security/eswin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eswin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eswin.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.eswin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: 北京奕斯伟科技集团有限公司是一家专注于集成电路领域的高科技企业，提供芯片方案、硅材料、生态链开发等产品与服务。公司致力于基于RISC-V架构的创新芯片研发，采用无晶圆厂（fabless）模式，推动技术创新与产业升级。公司核心价值观包括以客户为中心、以技术为基石、以品质为生命、以成果为导向、以奋斗者为本、以自省促卓越，旨在成为受人尊敬的伟大企业。
layout: provider
modified: '2026-12-01'
name: 北京奕斯伟科技集团有限公司
nav: Providers
network: true
overview: 北京奕斯伟科技集团有限公司 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 30
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.47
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 北京奕斯伟科技集团有限公司 Domain Security
  slug: eswin-domain-security
  summary_line: TLSv1.2 · DMARC
slug: eswin
tags:
- Company
website: https://www.eswin.com
---
