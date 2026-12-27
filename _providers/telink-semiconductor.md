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
- description: Telink Semiconductor provides semiconductor chips for IoT applications.
  name: Telink Semiconductor API
  slug: telink-semiconductor-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/telink-semiconductor/hosts/telink-semiconductor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telink-semiconductor-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telink-semi.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.telink-semi.com/insights/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telink-semi
- group: company
  title: ''
  type: Blog
  url: https://www.telink-semi.com/insights/blog/
- group: auth
  href: https://artifacts.apis.io/telink-semiconductor/security/telink-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telink-semiconductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telink-semi.com
coverage:
  checked: '2026-12-24'
  detail: The Telink website provides product documentation but no machine‑readable API specification was found.
  evidence:
  - status: 404
    url: https://www.telink-semi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Telink Semiconductor designs and manufactures wireless communication chips and solutions for the Internet of Things (IoT). Based in China, Telink provides low-power, high-performance SoCs, modules, and development tools for smart home, wearable, and industrial applications. Their product portfolio includes the popular TLSR series of Bluetooth Low Energy chips, Zigbee, Thread, and proprietary RF solutions, supported by extensive documentation, SDKs, and a developer community.
layout: provider
modified: '2026-12-23'
name: Telink Semiconductor
nav: Providers
network: true
overview: 'Telink Semiconductor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, IoT, Wireless, Chips, and China.


  Telink Semiconductor''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telink Semiconductor Domain Security
  slug: telink-semiconductor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telink-semiconductor
tags:
- Semiconductors
- IoT
- Wireless
- Chips
- China
website: https://www.telink-semi.com
---
