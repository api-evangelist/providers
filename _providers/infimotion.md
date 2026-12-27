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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/infimotion/llms/infimotion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infimotion-llms.txt
- group: agent
  href: https://artifacts.apis.io/infimotion/well-known/infimotion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infimotion-well-known.yml
- group: other
  href: https://artifacts.apis.io/infimotion/hosts/infimotion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infimotion-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infimotion.com/privacy_policy.html
- group: auth
  href: https://artifacts.apis.io/infimotion/security/infimotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infimotion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infimotion.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found at the API host.
  evidence:
  - status: 0
    url: https://api.infimotion.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Infimotion is a Chinese‑based provider of electric drive systems, power electronics, and intelligent logistics solutions for industrial and construction machinery. The company offers a portfolio that includes e‑motors, inverters, reducers, domain controller systems, battery management systems, and charging infrastructure. It serves OEMs and system integrators with R&D, prototyping, testing, and manufacturing capabilities, emphasizing sustainability and advanced technology development.
layout: provider
modified: '2026-12-04'
name: Infimotion
nav: Providers
network: true
overview: Infimotion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Drive, Power Electronics, Industrial Machinery, and Sustainability.
random_paper: 4
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infimotion/infimotion-2026-12-08T220527.png
security:
- kind: domain-security
  name: Infimotion Domain Security
  slug: infimotion-domain-security
  summary_line: TLSv1.3 · HSTS
slug: infimotion
tags:
- Company
- Electric Drive
- Power Electronics
- Industrial Machinery
- Sustainability
website: https://www.infimotion.com
---
