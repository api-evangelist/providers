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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Interfibra Agentic Access
  operation_count: 5
  slug: interfibra-it-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://interfibra.it
  baseurl_source: declared
  description: The Agenti API from Interfibra — 5 operation(s) for agenti.
  name: Interfibra Agenti API
  slug: interfibra-it-agenti-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/interfibra-it/capabilities/interfibra-it-capability-edges.yml
  title: Interfibra Business Capability Map
  type: CapabilityMap
  url: capabilities/interfibra-it-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/interfibra-it/agentic-access/interfibra-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/interfibra-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/interfibra-it/rules/interfibra-it-rules.yml
  title: ''
  type: Spectral
  url: rules/interfibra-it-rules.yml
- group: design
  href: https://artifacts.apis.io/interfibra-it/json-ld/interfibra-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/interfibra-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/interfibra-it/vocabulary/interfibra-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interfibra-it-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/interfibra-it/data-model/interfibra-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interfibra-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/interfibra-it/errors/interfibra-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interfibra-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interfibra-it/conformance/interfibra-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interfibra-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/interfibra-it/well-known/interfibra-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interfibra-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/interfibra-it/hosts/interfibra-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interfibra-it-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interfibra.it/privacy
- group: auth
  href: https://artifacts.apis.io/interfibra-it/security/interfibra-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interfibra-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interfibra.it/
created: '2026-11-12'
description: Interfibra is an Italian telecommunications provider offering fiber optic and Fixed Wireless Access (FWA) services to private customers, businesses, and public administrations across Italy. Founded in 2014 by the family behind TeleMolise, it combines extensive regional coverage with transparent pricing, no hidden fees, and a commitment to high-speed connectivity up to 10 Gbps.
json_schemas:
- name: BuonoOpenFiberElenco
  property_count: 20
  slug: interfibra-it-buono-open-fiber-elenco
- name: Esito
  property_count: 25
  slug: interfibra-it-esito
- name: Link
  property_count: 9
  slug: interfibra-it-link
- name: Offerta
  property_count: 33
  slug: interfibra-it-offerta
jsonld:
- class_count: 10
  name: Interfibra It Context
  property_count: 107
  slug: interfibra-it-context
layout: provider
modified: '2026-11-12'
name: Interfibra
nav: Providers
network: true
overview: 'Interfibra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agenti API. Tagged areas include Telecommunications, Italy, Fiber, FWA, and ISP.


  The Interfibra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Interfibra API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: interfibra-it-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.4
      score: 10.0
      weight: 0.15
    base: 30.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/interfibra-it/interfibra-it-2026-12-08T220937.png
security:
- kind: domain-security
  name: Interfibra Domain Security
  slug: interfibra-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interfibra-it
tags:
- Telecommunications
- Italy
- Fiber
- FWA
- ISP
website: https://interfibra.it/
---
