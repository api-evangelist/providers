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
- description: API for Jane practice management platform
  name: Jane API
  slug: jane-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/jane/hosts/jane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jane-hosts.yml
- group: auth
  href: https://artifacts.apis.io/jane/security/jane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jane-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are HTML rendered with JavaScript and no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://jane.app/guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Jane provides an online practice management platform for health and wellness clinics, enabling practitioners to book appointments, manage charts, schedule sessions, handle billing, and receive payments. The SaaS solution streamlines administrative tasks, improves client communication, and supports telehealth services, aiming to simplify operations for independent therapists, coaches, and wellness professionals.
layout: provider
modified: '2026-11-29'
name: Jane
nav: Providers
network: true
overview: Jane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Software-as-a-Service, Practice Management, and Wellness.
random_paper: 14
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jane Domain Security
  slug: jane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jane
tags:
- Company
- Health Tech
- Software-as-a-Service
- Practice Management
- Wellness
---
