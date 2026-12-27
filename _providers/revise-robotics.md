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
  href: https://artifacts.apis.io/revise-robotics/hosts/revise-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revise-robotics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/revise-robotics/security/revise-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revise-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reviserobotics.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revise-robotics/
coverage:
  checked: '2026-12-23'
  detail: reviserobotics.com is a JavaScript-rendered marketing page offering only Book a Demo and a contact form, app.reviserobotics.com serves the Revise Tracker customer web app shell, and no docs host, llms.txt, OpenAPI/GraphQL/MCP contract or developer program exists on any of its hosts.
  evidence:
  - status: 200
    url: https://www.reviserobotics.com/
  - status: 200
    url: https://app.reviserobotics.com/
  - status: 404
    url: https://www.reviserobotics.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Revise Robotics is a New York City company (Y Combinator Winter 2025, founded 2024) automating the refurbishment of consumer electronics. Its first product is an AI-enabled robotic system that integrates with e-waste recycling facilities to test laptops, wipe their drives, photograph them and list them on online marketplaces for resale, regardless of model, manufacturer or operating system, alongside Revise Tracker, a web app for laptop refurbishment tracking and workflow management. The company publishes no public API, developer documentation or machine-readable contract.
image: https://www.reviserobotics.com/social-preview.png
layout: provider
modified: '2026-12-23'
name: Revise Robotics
nav: Providers
network: true
overview: Revise Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Electronics Refurbishment, and E-Waste.
random_paper: 8
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revise Robotics Domain Security
  slug: revise-robotics-domain-security
  summary_line: TLSv1.3
slug: revise-robotics
tags:
- Company
- Robotics
- Artificial Intelligence
- Electronics Refurbishment
- E-Waste
- Climate Tech
- RPA
website: https://www.reviserobotics.com/
---
