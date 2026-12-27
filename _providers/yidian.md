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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/yidian/security/yidian-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yidian-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/yidian/hosts/yidian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yidian-hosts.yml
- group: build
  href: https://artifacts.apis.io/yidian/packages/yidian-packages.yml
  title: ''
  type: SDKs
  url: packages/yidian-packages.yml
- group: build
  href: https://artifacts.apis.io/yidian/packages/yidian-packages.yml
  title: ''
  type: Packages
  url: packages/yidian-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yidianzixun.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yidianzixun
- group: auth
  href: https://artifacts.apis.io/yidian/security/yidian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yidian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yidian/security/yidian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yidian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yidianzixun.com
coverage:
  checked: '2026-12-15'
  detail: The provider's API reference is only available as a PDF document, which is not machine‑readable for automated contract extraction.
  evidence:
  - status: 200
    url: https://static.yidianzixun.com/modules/docs/yidian_ypxxfw.pdf
  reason: pdf-only-docs
  state: unreadable
created: '2026-12-14'
description: Yidian (北京一点网聚科技有限公司) operates a leading Chinese news aggregation platform, providing personalized news feeds powered by AI-driven recommendation. Users can subscribe to topics, receive real‑time updates, and access a wide range of content including technology, entertainment, health, and lifestyle. The service offers a mobile app and web portal, supporting content discovery, search, and user‑generated feedback channels.
layout: provider
modified: '2026-12-14'
name: 北京一点网聚科技有限公司
nav: Providers
network: true
overview: '北京一点网聚科技有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Aggregation, Artificial Intelligence, Mobile, and China.


  北京一点网聚科技有限公司''s developer surface includes documentation and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 北京一点网聚科技有限公司 Domain Security
  slug: yidian-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: 北京一点网聚科技有限公司 Vulnerability Disclosure
  slug: yidian-vulnerability-disclosure
  summary_line: no policy recorded
slug: yidian
tags:
- News
- Aggregation
- Artificial Intelligence
- Mobile
- China
- Company
website: https://yidianzixun.com
---
