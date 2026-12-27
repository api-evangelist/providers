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
- description: TerraClear provides AI‑augmented farming solutions with robotics and computer vision.
  name: TerraClear API
  slug: terraclear-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/terraclear/hosts/terraclear-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terraclear-hosts.yml
- group: other
  href: https://artifacts.apis.io/terraclear/vendors/terraclear-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terraclear-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terraclear.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TerraClear
- group: auth
  href: https://artifacts.apis.io/terraclear/security/terraclear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terraclear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terraclear.com/
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://www.terraclear.com/openapi.json
  - status: 0
    url: https://api.terraclear.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TerraClear provides AI-augmented farming solutions that combine robotics, computer vision, and edge computing to map fields, detect rocks and weeds, and generate actionable prescriptions for growers. Their platform delivers high‑resolution imagery, real‑time AI models, and autonomous scouting to improve productivity, reduce chemical use, and lower labor costs across diverse agricultural operations.
image: https://www.terraclear.com/wp-content/uploads/2025/11/sense-icon.svg
layout: provider
modified: '2026-12-23'
name: TerraClear
nav: Providers
network: true
overview: TerraClear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Artificial Intelligence, Robotics, Precision Agriculture, and AgTech.
random_paper: 21
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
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
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TerraClear Domain Security
  slug: terraclear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terraclear
tags:
- Agriculture
- Artificial Intelligence
- Robotics
- Precision Agriculture
- AgTech
website: https://www.terraclear.com/
---
