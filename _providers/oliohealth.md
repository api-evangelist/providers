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
- description: API information not publicly documented; no machine‑readable specification found.
  name: Oliohealth API
  slug: oliohealth-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/oliohealth/hosts/oliohealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oliohealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/oliohealth/vendors/oliohealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oliohealth-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.olio.health/
- group: auth
  href: https://artifacts.apis.io/oliohealth/security/oliohealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oliohealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://olio.health
coverage:
  checked: '2026-12-17'
  detail: Docs are publicly reachable but no OpenAPI/AsyncAPI/GraphQL spec could be found despite probing known paths.
  evidence:
  - status: 404
    url: https://api.olio.health/openapi.json
  - status: 200
    url: https://www.olio.health/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Oliohealth provides a care coordination software platform that connects skilled nursing facilities, payers, and providers to manage transitions of care, reduce readmissions, and improve post‑acute outcomes. The solution enables seamless communication, real‑time data sharing, and workflow automation across the continuum of care, helping healthcare organizations deliver better patient experiences and operational efficiency.
image: https://framerusercontent.com/assets/3s6c7UEwlAM2cTiqgbmC0T4VcA.jpg
layout: provider
modified: '2026-12-17'
name: Oliohealth
nav: Providers
network: true
overview: Oliohealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Care Coordination, Software, and SNF.
random_paper: 25
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 6.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oliohealth Domain Security
  slug: oliohealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oliohealth
tags:
- Company
- Healthcare
- Care Coordination
- Software
- SNF
website: https://olio.health
---
