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
  href: https://artifacts.apis.io/sampling-human/hosts/sampling-human-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sampling-human-hosts.yml
- group: other
  href: https://artifacts.apis.io/sampling-human/vendors/sampling-human-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sampling-human-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.samplinghuman.com/terms-conditions
- group: other
  title: ''
  type: Leadership
  url: https://www.samplinghuman.com/team
- group: auth
  href: https://artifacts.apis.io/sampling-human/security/sampling-human-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sampling-human-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.samplinghuman.com
coverage:
  checked: '2026-12-21'
  detail: The company website provides no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://www.samplinghuman.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Sampling Human develops scalable technologies for measuring clinical samples with cellular resolution, enabling high‑throughput, low‑touch workflows that generate structured cellular data from patient specimens. Their platform supports longevity, prenatal, and oncology applications, providing actionable health intelligence for diagnostic, research, and therapeutic development across the clinical spectrum.
image: https://cdn.prod.website-files.com/6a319e539ce93ddf2f34be24/6a3ed3085650e8706f5cdc37_Open%20Graph%20-%20DarkBlue.jpg
layout: provider
modified: '2026-12-21'
name: Sampling Human
nav: Providers
network: true
overview: Sampling Human is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Health, Artificial Intelligence, Clinical Data, and Cellular Biology.
random_paper: 1
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sampling Human Domain Security
  slug: sampling-human-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sampling-human
tags:
- Diagnostics
- Health
- Artificial Intelligence
- Clinical Data
- Cellular Biology
- Precision Health
website: https://www.samplinghuman.com
---
