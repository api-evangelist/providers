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
  href: https://artifacts.apis.io/galaxyspace/hosts/galaxyspace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/galaxyspace-hosts.yml
- group: auth
  href: https://artifacts.apis.io/galaxyspace/security/galaxyspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galaxyspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yinhehangtian.cn
coverage:
  checked: '2026-12-22'
  detail: Root and www hosts return 404 or no OpenAPI files, and no documentation pages provide a spec
  evidence:
  - status: error
    url: https://api.yinhehangtian.cn/openapi.json
  - status: '404'
    url: https://www.yinhehangtian.cn/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: 银河航天是我国领先的卫星互联网解决方案提供商和卫星制造商，是我国商业航天领域的重要企业，致力于提供高可靠性的卫星通信服务和创新的空间技术解决方案，覆盖全球用户并推动数字经济的发展。
layout: provider
modified: '2026-12-02'
name: 银河航天
nav: Providers
network: true
overview: 银河航天 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 10
score:
  band: minimal
  composite: 0.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 2.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 26.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/galaxyspace/galaxyspace-2026-12-08T211308.png
security:
- kind: domain-security
  name: 银河航天 Domain Security
  slug: galaxyspace-domain-security
  summary_line: DNSSEC
slug: galaxyspace
tags:
- Company
website: https://yinhehangtian.cn
---
