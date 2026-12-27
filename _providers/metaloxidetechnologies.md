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
  href: https://artifacts.apis.io/metaloxidetechnologies/hosts/metaloxidetechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metaloxidetechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/metaloxidetechnologies/vendors/metaloxidetechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/metaloxidetechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/metaloxidetechnologies/security/metaloxidetechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metaloxidetechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metoxtech.com
coverage:
  checked: '2026-12-19'
  detail: website reachable but no machine-readable API specification found on any discovered host
  evidence:
  - status: 200
    url: https://www.metoxtech.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Metaloxidetechnologies (MetOx) manufactures high‑temperature superconducting (HTS) wire under the Xeus® brand. The wire is marketed for energy generation, high‑power delivery, grid expansion, and power‑intensive applications such as hyperscale data centers, AI workloads, and fusion energy. MetOx supplies the conductors to industry innovators, device makers, and developers seeking efficient, low‑loss power solutions.
image: http://static1.squarespace.com/static/5cb4aca9ebfc7f3a47763237/t/685ddf652153ea6b97c59ec4/1750982501779/+metoxtech-social-share.png?format=1500w
layout: provider
modified: '2026-12-15'
name: Metaloxidetechnologies
nav: Providers
network: true
overview: Metaloxidetechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include HTS wire, Superconductors, Energy generation, Power Delivery, and Data Center.
random_paper: 32
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 13.2
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metaloxidetechnologies Domain Security
  slug: metaloxidetechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metaloxidetechnologies
tags:
- HTS wire
- Superconductors
- Energy generation
- Power Delivery
- Data Center
- Artificial Intelligence
- Fusion Energy
website: https://metoxtech.com
---
