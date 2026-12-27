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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dynamic-creatures/llms/dynamic-creatures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dynamic-creatures-llms.txt
- group: agent
  href: https://artifacts.apis.io/dynamic-creatures/well-known/dynamic-creatures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dynamic-creatures-well-known.yml
- group: other
  href: https://artifacts.apis.io/dynamic-creatures/hosts/dynamic-creatures-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dynamic-creatures-hosts.yml
- group: other
  href: https://artifacts.apis.io/dynamic-creatures/vendors/dynamic-creatures-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dynamic-creatures-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dynamiccreatures.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.dynamiccreatures.com/team
- group: auth
  href: https://artifacts.apis.io/dynamic-creatures/security/dynamic-creatures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynamic-creatures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.dynamiccreatures.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.dynamiccreatures.com/mcp
  - status: 200
    url: http://www.dynamiccreatures.com
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Dynamic Creatures is a technology company specializing in creating interactive, AI‑driven virtual creatures for entertainment, education, and research applications. Founded with backing from Kindred Ventures, the firm focuses on developing immersive experiences that blend real‑time animation, machine learning, and cloud services. Their platform enables developers to integrate dynamic, responsive characters into games, simulations, and learning tools, offering APIs for behavior control, visual customization, and analytics. Dynamic Creatures aims to push the boundaries of digital lifeforms, fostering engaging user interactions across multiple industries.
image: https://static.wixstatic.com/media/6b0b63_3376cb4677f64141ab723cc77b8aec00%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/6b0b63_3376cb4677f64141ab723cc77b8aec00%7Emv2.jpg
layout: provider
modified: '2026-12-15'
name: Dynamic Creatures
nav: Providers
network: true
overview: Dynamic Creatures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Virtual Creatures, Interactive Media, and Platform.
random_paper: 0
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dynamic Creatures Domain Security
  slug: dynamic-creatures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dynamic-creatures
tags:
- Company
- Artificial Intelligence
- Virtual Creatures
- Interactive Media
- Platform
website: http://www.dynamiccreatures.com
---
