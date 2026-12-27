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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nymbl Science provides digital health programs focused on balance and bladder health.
  name: Nymbl Science API
  slug: nymbl-science-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nymblscience/well-known/nymblscience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nymblscience-well-known.yml
- group: other
  href: https://artifacts.apis.io/nymblscience/hosts/nymblscience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nymblscience-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NymblScience
- group: auth
  href: https://artifacts.apis.io/nymblscience/security/nymblscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nymblscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nymblscience.com
coverage:
  checked: '2026-12-17'
  detail: The website serves only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.nymblscience.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Nymbl Science provides digital health programs focused on balance and bladder health, offering scientifically‑backed training, education, and personalized plans to help individuals maintain independence and quality of life as they age. The platform is free for users and delivered through partnerships with health plans, delivering tools that empower users to track eligibility, monitor progress, and improve confidence in daily activities.
layout: provider
modified: '2026-12-17'
name: Nymblscience
nav: Providers
network: true
overview: Nymblscience is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Health, Balance Training, Bladder Health, and Health Plans.
random_paper: 36
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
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
  name: Nymblscience Domain Security
  slug: nymblscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nymblscience
tags:
- Digital Health
- Balance Training
- Bladder Health
- Health Plans
website: https://www.nymblscience.com
---
