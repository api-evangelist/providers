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
- group: agent
  href: https://artifacts.apis.io/oneheartesim-com/llms/oneheartesim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneheartesim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oneheartesim-com/hosts/oneheartesim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneheartesim-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneheartesim.com/Home/PrivacyPolicy
- group: start
  title: ''
  type: Login
  url: https://oneheartesim.com/Account/Login
- group: auth
  href: https://artifacts.apis.io/oneheartesim-com/security/oneheartesim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneheartesim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneheartesim.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://oneheartesim.com/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: ONE HEART eSIM provides travel‑focused eSIM solutions that let users purchase and activate mobile data plans for dozens of countries worldwide without swapping physical SIM cards. The service offers a mobile app for iOS and Android, supports AI‑assistant integration via MCP, and includes features such as emergency backup eSIMs, family‑sharing, real‑time usage monitoring, and easy top‑up. It targets international travelers seeking seamless connectivity across Asia, Europe, the Americas, and beyond.
image: https://www.oneheartesim.com/Images/og-cover.png
layout: provider
modified: '2026-11-19'
name: ONE HEART eSIM
nav: Providers
network: true
overview: ONE HEART eSIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include eSIM, Travel, Mobile Data, Artificial Intelligence, and MCP.
random_paper: 8
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ONE HEART eSIM Domain Security
  slug: oneheartesim-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: oneheartesim-com
tags:
- eSIM
- Travel
- Mobile Data
- Artificial Intelligence
- MCP
website: https://oneheartesim.com/
---
