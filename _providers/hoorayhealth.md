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
  href: https://artifacts.apis.io/hoorayhealth/hosts/hoorayhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoorayhealth-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hoorayhealth/security/hoorayhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoorayhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoorayhealth.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 0
    url: https://api.hoorayhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hooray Health provides affordable health insurance plans for individuals, families, and employers, focusing on easy access, transparent pricing, and comprehensive coverage. The platform offers benefit plan options, member resources, and provider networks, aiming to close the affordability gap in healthcare for a wide range of employee demographics and small businesses.
image: https://hoorayhealth.com/wp-content/uploads/2021/04/at_a_glance.jpg
layout: provider
modified: '2026-12-03'
name: Hooray Health
nav: Providers
network: true
overview: Hooray Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Insurance, Benefits, Retail Clinics, Telehealth, and Employers.
random_paper: 8
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.63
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoorayhealth/hoorayhealth-2026-12-08T215022.png
security:
- kind: domain-security
  name: Hooray Health Domain Security
  slug: hoorayhealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hoorayhealth
tags:
- Health Insurance
- Benefits
- Retail Clinics
- Telehealth
- Employers
- Brokerage
- Individuals
- Providers
website: https://hoorayhealth.com
---
