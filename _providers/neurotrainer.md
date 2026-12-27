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
- description: Developer portal for Neurotrainer API documentation and resources.
  name: Neurotrainer Developer Portal
  slug: neurotrainer-developer-portal
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/neurotrainer/well-known/neurotrainer-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neurotrainer-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/neurotrainer/well-known/neurotrainer-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neurotrainer-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/neurotrainer/well-known/neurotrainer-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neurotrainer-api-security.txt
- group: agent
  href: https://artifacts.apis.io/neurotrainer/well-known/neurotrainer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neurotrainer-well-known.yml
- group: other
  href: https://artifacts.apis.io/neurotrainer/hosts/neurotrainer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurotrainer-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.neurotrainer.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.neurotrainer.com/
- group: auth
  href: https://artifacts.apis.io/neurotrainer/security/neurotrainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurotrainer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neurotrainer.com/
coverage:
  checked: '2026-12-16'
  detail: API endpoints return 401 Unauthorized, indicating authentication is required and not publicly accessible.
  evidence:
  - status: 401
    url: https://api.neurotrainer.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-16'
description: NeuroTrainer provides VR-based brain training solutions for athletes, students, and teams. Their platform offers cognitive performance improvement through immersive virtual reality exercises, targeting focus, mental resilience, and agility. NeuroTrainer serves high schools, colleges, athletic departments, and government/DOD clients with tailored training programs and scientific research support.
image: https://neurotrainer.com/wp-content/uploads/2021/01/NT-Website-Featured-Image.jpg
layout: provider
modified: '2026-12-16'
name: NeuroTrainer
nav: Providers
network: true
overview: 'NeuroTrainer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Brain Training, Sports, and Education.


  NeuroTrainer''s developer surface includes documentation and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 18.4
      score: 8.3
      weight: 0.15
    base: 12.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeuroTrainer Domain Security
  slug: neurotrainer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neurotrainer
tags:
- Company
- Virtual Reality
- Brain Training
- Sports
- Education
website: https://neurotrainer.com/
---
