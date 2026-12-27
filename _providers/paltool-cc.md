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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'PalTool API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PalTool API
  slug: paltool-cc-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/paltool-cc/capabilities/paltool-cc-capability-edges.yml
  title: PalTool Business Capability Map
  type: CapabilityMap
  url: capabilities/paltool-cc-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/paltool-cc/rules/paltool-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/paltool-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/paltool-cc/vocabulary/paltool-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paltool-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paltool-cc/conformance/paltool-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paltool-cc-conformance.yml
- group: other
  href: https://artifacts.apis.io/paltool-cc/hosts/paltool-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paltool-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/paltool-cc/vendors/paltool-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paltool-cc-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://paltool.cc/guides/top-10-early-game-pals/
- group: auth
  href: https://artifacts.apis.io/paltool-cc/security/paltool-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paltool-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paltool.cc/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found; only an MCP endpoint responded with 405 Method Not Allowed.
  evidence:
  - status: 405
    url: https://api.paltool.cc/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PalTool provides an ultimate Palworld breeding calculator and guide, offering step‑by‑step reverse breeding plans, up‑to‑date game data, and tools like HideChar, Arcana Flux, DTS Gen, and Taiji Balance. It is an unofficial fan‑run service not affiliated with Pocketpair, Inc., delivering accurate breeding recipes for over 300 Palworld creatures.
layout: provider
modified: '2026-11-20'
name: PalTool
nav: Providers
network: true
overview: 'PalTool is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Palworld, Gaming, Calculator, Breeding, and Unofficial.


  The PalTool catalog on APIs.io includes 1 Spectral governance ruleset.


  PalTool''s developer surface includes documentation and 8 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: PalTool API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: paltool-cc-rules
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PalTool Domain Security
  slug: paltool-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paltool-cc
tags:
- Palworld
- Gaming
- Calculator
- Breeding
- Unofficial
website: https://paltool.cc/
---
