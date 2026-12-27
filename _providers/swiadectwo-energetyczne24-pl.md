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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Świadectwo Energetyczne 24 Agentic Access
  operation_count: 3
  slug: swiadectwo-energetyczne24-pl-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://swiadectwo-energetyczne24.pl
  baseurl_source: declared
  description: The Cities API from Świadectwo Energetyczne 24 — 1 operation(s) for cities.
  name: Świadectwo Energetyczne 24 Cities API
  slug: swiadectwo-energetyczne24-pl-cities-api
- baseURL: https://swiadectwo-energetyczne24.pl
  baseurl_source: declared
  description: The Faq API from Świadectwo Energetyczne 24 — 1 operation(s) for faq.
  name: Świadectwo Energetyczne 24 Faq API
  slug: swiadectwo-energetyczne24-pl-faq-api
- baseURL: https://swiadectwo-energetyczne24.pl
  baseurl_source: declared
  description: The Pricing API from Świadectwo Energetyczne 24 — 1 operation(s) for pricing.
  name: Świadectwo Energetyczne 24 Pricing API
  slug: swiadectwo-energetyczne24-pl-pricing-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/capabilities/swiadectwo-energetyczne24-pl-capability-edges.yml
  title: Świadectwo Energetyczne 24 Business Capability Map
  type: CapabilityMap
  url: capabilities/swiadectwo-energetyczne24-pl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/agentic-access/swiadectwo-energetyczne24-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swiadectwo-energetyczne24-pl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/rules/swiadectwo-energetyczne24-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/swiadectwo-energetyczne24-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/json-ld/swiadectwo-energetyczne24-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swiadectwo-energetyczne24-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/vocabulary/swiadectwo-energetyczne24-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swiadectwo-energetyczne24-pl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/data-model/swiadectwo-energetyczne24-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swiadectwo-energetyczne24-pl-data-model.yml
- group: design
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/conformance/swiadectwo-energetyczne24-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiadectwo-energetyczne24-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/llms/swiadectwo-energetyczne24-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiadectwo-energetyczne24-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/hosts/swiadectwo-energetyczne24-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiadectwo-energetyczne24-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/vendors/swiadectwo-energetyczne24-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiadectwo-energetyczne24-pl-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://swiadectwo-energetyczne24.pl/api/pricing
- group: auth
  href: https://artifacts.apis.io/swiadectwo-energetyczne24-pl/security/swiadectwo-energetyczne24-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiadectwo-energetyczne24-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiadectwo-energetyczne24.pl/
created: '2026-11-25'
description: Świadectwa charakterystyki energetycznej mieszkań, domów i lokali użytkowych. Zamówienie i obsługa online, sporządza audytor z wykazu osób uprawnionych MRiT, z wpisem do centralnego rejestru. Firma oferuje szybkie wydanie świadectw energetycznych w 24 godziny, z pełnym wpisem do CRChEB oraz podpisem audytora w cenie. Dostępna jest także kalkulacja cen i szczegółowe informacje o procesie.
image: https://swiadectwo-energetyczne24.pl/og/og-default.png
json_schemas:
- name: CitiesResponse
  property_count: 5
  slug: swiadectwo-energetyczne24-pl-cities-response
- name: FaqResponse
  property_count: 5
  slug: swiadectwo-energetyczne24-pl-faq-response
- name: PricingResponse
  property_count: 12
  slug: swiadectwo-energetyczne24-pl-pricing-response
jsonld:
- class_count: 7
  name: Swiadectwo Energetyczne24 Pl Context
  property_count: 29
  slug: swiadectwo-energetyczne24-pl-context
layout: provider
modified: '2026-11-25'
name: Świadectwo Energetyczne 24
nav: Providers
network: true
overview: 'Świadectwo Energetyczne 24 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cities API, Faq API, and Pricing API. Tagged areas include Company.


  The Świadectwo Energetyczne 24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Świadectwo Energetyczne 24''s developer surface includes pricing and 13 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Świadectwo Energetyczne 24 API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: swiadectwo-energetyczne24-pl-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 27.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Świadectwo Energetyczne 24 Domain Security
  slug: swiadectwo-energetyczne24-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swiadectwo-energetyczne24-pl
tags:
- Company
website: https://swiadectwo-energetyczne24.pl/
---
