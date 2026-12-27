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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/helixdi/hosts/helixdi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helixdi-hosts.yml
- group: other
  href: https://artifacts.apis.io/helixdi/vendors/helixdi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helixdi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.helixdi.com/news-insights/news/
- group: auth
  href: https://artifacts.apis.io/helixdi/security/helixdi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helixdi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helixdi.com
coverage:
  checked: '2026-12-13'
  detail: Helixdi website provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://helixdi.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Helix Digital Infrastructure (HelixDI) is a KKR‑backed company that finances, develops, and operates AI‑enabling infrastructure, including hyperscale data centers, power generation, transmission, fiber and connectivity. It serves hyperscalers by providing integrated compute, power and network solutions, backed by multi‑billion‑dollar capital and strategic partners such as NVIDIA and Vistra. HelixDI aims to meet the massive infrastructure demand of the AI era with long‑duration financing and a single coordination point for land, power, and connectivity.
image: https://www.helixdi.com/wp-content/themes/helix/dist/images/hdi-preview.jpg
layout: provider
modified: '2026-12-13'
name: Helix Digital Infrastructure
nav: Providers
network: true
overview: Helix Digital Infrastructure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Artificial Intelligence, Data Center, and Power.
random_paper: 23
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 13.2
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helix Digital Infrastructure Domain Security
  slug: helixdi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: helixdi
tags:
- Company
- Infrastructure
- Artificial Intelligence
- Data Center
- Power
website: https://helixdi.com
---
