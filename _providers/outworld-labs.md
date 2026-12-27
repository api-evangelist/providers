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
- group: other
  href: https://artifacts.apis.io/outworld-labs/hosts/outworld-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outworld-labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/outworld-labs/security/outworld-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outworld-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outworldlabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/outworld-labs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/outworldlabs
coverage:
  checked: '2026-12-23'
  detail: outworldlabs.com is a single research landing page (robot foundation models trained in simulation) linking only to X and a GitHub org of three benchmark-results repos; no docs, API host, contract, package or MCP surface exists.
  evidence:
  - status: 200
    url: https://outworldlabs.com
  - status: 404
    url: https://outworldlabs.com/sitemap.xml
  - status: 200
    url: https://github.com/outworld-labs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Outworld Labs builds robot foundation models trained entirely in simulation, developing a new physics engine together with infrastructure to generate simulated environments indistinguishable from reality, to close the sim-to-real gap for robot learning. Backed by Y Combinator; it publishes simulation asset and simulator benchmark comparisons on GitHub but no public API or developer program.
image: https://outworldlabs.com/og.png
layout: provider
modified: '2026-12-23'
name: Outworld Labs
nav: Providers
network: true
overview: Outworld Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Simulation, Physics Engines, and Foundation Models.
plans:
- name: Outworld Labs Plans Pricing
  plan_count: 0
  slug: outworld-labs-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.91
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outworld Labs Domain Security
  slug: outworld-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: outworld-labs
tags:
- Company
- Robotics
- Simulation
- Physics Engines
- Foundation Models
- Artificial Intelligence
website: https://outworldlabs.com
---
