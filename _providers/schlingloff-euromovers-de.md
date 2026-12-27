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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/schlingloff-euromovers-de/llms/schlingloff-euromovers-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schlingloff-euromovers-de-llms.txt
- group: other
  href: https://artifacts.apis.io/schlingloff-euromovers-de/a2a/schlingloff-euromovers-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/schlingloff-euromovers-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/schlingloff-euromovers-de/well-known/schlingloff-euromovers-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schlingloff-euromovers-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/schlingloff-euromovers-de/hosts/schlingloff-euromovers-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schlingloff-euromovers-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/schlingloff-euromovers-de/vendors/schlingloff-euromovers-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schlingloff-euromovers-de-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schlingloff-euromovers.de/datenschutz/
- group: start
  title: ''
  type: Login
  url: https://dashboard.schlingloff-euromovers.de/login
- group: auth
  href: https://artifacts.apis.io/schlingloff-euromovers-de/security/schlingloff-euromovers-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schlingloff-euromovers-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schlingloff-euromovers.de/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.schlingloff-euromovers.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Wagner International GmbH, operating under the brand Schlingloff Euromovers, is a German moving and relocation services company based in Eltville. Established in 1907, they provide domestic and international moves, corporate relocations, specialized transport such as piano and safe moving, and storage solutions. Their services cover Germany, Switzerland, Lithuania, and worldwide, with partnerships in global logistics networks. They emphasize transparent pricing, insurance, and high-quality packing materials.
layout: provider
modified: '2026-11-23'
name: Wagner International GmbH
nav: Providers
network: true
overview: Wagner International GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Moving, Relocation, Logistics, Germany, and International.
random_paper: 9
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wagner International GmbH Domain Security
  slug: schlingloff-euromovers-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: schlingloff-euromovers-de
tags:
- Moving
- Relocation
- Logistics
- Germany
- International
website: https://schlingloff-euromovers.de/
---
