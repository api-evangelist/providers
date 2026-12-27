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
  href: https://artifacts.apis.io/chiron/hosts/chiron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chiron-hosts.yml
- group: other
  href: https://artifacts.apis.io/chiron/vendors/chiron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chiron-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chiron/security/chiron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chiron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectchiron.org
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://projectchiron.org
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Chiron provides an innovative math tutoring platform that emphasizes interactive learning without traditional lecturing. The service offers personalized problem solving, step-by-step guidance, and adaptive challenges to help students master concepts. It aims to keep thinking active and engaging, supporting learners of various ages through a modern, user‑friendly web interface.
image: https://projectchiron.org/chiron.png
layout: provider
modified: '2026-12-13'
name: Chiron
nav: Providers
network: true
overview: Chiron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Math, Tutoring, and Software-as-a-Service.
random_paper: 3
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 18.4
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chiron Domain Security
  slug: chiron-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chiron
tags:
- Company
- Education
- Math
- Tutoring
- Software-as-a-Service
- Platform
website: https://projectchiron.org
---
