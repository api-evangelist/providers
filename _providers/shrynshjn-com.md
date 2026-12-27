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
  href: https://artifacts.apis.io/shrynshjn-com/llms/shrynshjn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shrynshjn-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shrynshjn-com/hosts/shrynshjn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shrynshjn-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shrynshjn.com/pooja-tracker/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shrynshjn.com/ssh-connect/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shrynshjn
- group: auth
  href: https://artifacts.apis.io/shrynshjn-com/security/shrynshjn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shrynshjn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shrynshjn.com/
coverage:
  checked: '2026-11-24'
  detail: The provider's site https://shrynshjn.com/ offers no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://shrynshjn.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Aliste Technologies, founded by Shreyansh Jain, focuses on automation and energy management systems. The company builds devices, platforms, and apps to provide visibility and control over energy usage, aiming to solve the global energy crisis through virtual power plants, demand response, and peer‑to‑peer energy trading. Its mission is to leave the world in better shape than found, offering solutions like MQTT Connect, SSH Connect, and various mobile health and finance tools.
image: https://shrynshjn.com/assets/hero.jpg
layout: provider
modified: '2026-11-24'
name: Aliste Technologies
nav: Providers
network: true
overview: Aliste Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Automation, IoT, Mobile, and Health.
random_paper: 3
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aliste Technologies Domain Security
  slug: shrynshjn-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shrynshjn-com
tags:
- Energy
- Automation
- IoT
- Mobile
- Health
website: https://shrynshjn.com/
---
