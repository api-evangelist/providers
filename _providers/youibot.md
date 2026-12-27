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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/youibot/llms/youibot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youibot-llms.txt
- group: agent
  href: https://artifacts.apis.io/youibot/well-known/youibot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youibot-well-known.yml
- group: other
  href: https://artifacts.apis.io/youibot/hosts/youibot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/youibot-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YouiBot
- group: auth
  href: https://artifacts.apis.io/youibot/security/youibot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youibot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youibot.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://youibot.com
  - status: 403
    url: https://equityzen.com/company/youibot
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Youibot (优艾智合) is a leading Chinese industrial robotics and embodied intelligence company. It develops high‑generalization industrial embodied intelligence models and multi‑modal mobile operation robots for sectors such as semiconductors, energy‑chemical, electronics, and new energy. The firm provides robotic solutions for industrial logistics, inspection, and maintenance, aiming to enable intelligent transformation of global manufacturing.
image: https://www.youibot.com/media/tlofbavh/logo.svg
layout: provider
modified: '2026-12-25'
name: Youibot
nav: Providers
network: true
overview: Youibot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Industrial, and Automation.
random_paper: 19
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Youibot Domain Security
  slug: youibot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: youibot
tags:
- Company
- Robotics
- Artificial Intelligence
- Industrial
- Automation
website: https://youibot.com
---
