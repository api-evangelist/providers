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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Nanoramic does not publish a public API; the website provides product information only.
  name: Nanoramic API
  slug: nanoramic-api-2
- description: Nanoramic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Nanoramic API
  slug: nanoramic-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/nanoramic/rules/nanoramic-rules.yml
  title: ''
  type: Spectral
  url: rules/nanoramic-rules.yml
- group: design
  href: https://artifacts.apis.io/nanoramic/vocabulary/nanoramic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanoramic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nanoramic/conformance/nanoramic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanoramic-conformance.yml
- group: other
  href: https://artifacts.apis.io/nanoramic/hosts/nanoramic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanoramic-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanoramic/vendors/nanoramic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanoramic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nanoramic/security/nanoramic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanoramic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanoramic.com/
coverage:
  checked: '2026-12-16'
  detail: Nanoramic provides product information but no public developer API or documentation.
  evidence:
  - status: 200
    url: https://nanoramic.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Nanoramic Labs is an advanced materials company spun out of MIT, focused on developing nanocarbon‑based battery binders and additives under the Neocarbonix® brand. Their NXSP technology replaces conventional fluorinated polymer binders, enabling higher energy density, power, cycle life, and cost‑effective, PFAS‑free lithium‑ion battery production. Operating from Woburn, Massachusetts, Nanoramic supplies scalable, secure material solutions for EVs, consumer devices, power tools, drones, and stationary storage, emphasizing geopolitical resilience and NDAA compliance.
layout: provider
modified: '2026-12-16'
name: Nanoramic
nav: Providers
network: true
overview: 'Nanoramic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Batteries, Materials, and MIT.


  The Nanoramic catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Nanoramic API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: nanoramic-rules
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 13.2
      score: 5.1
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nanoramic Domain Security
  slug: nanoramic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nanoramic
tags:
- Company
- Energy
- Batteries
- Materials
- MIT
website: https://nanoramic.com/
---
