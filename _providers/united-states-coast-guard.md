---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: United States Coast Guard Agentic Access
  operation_count: 8
  slug: united-states-coast-guard-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: The Vessel Information Verification Service (VIVS) is a NAVCEN web service that allows retrieval of a vessel's broadcasted AIS static data, including Maritime Mobile Service Identity (MMSI), call sign
  name: NAVCEN AIS Vessel Information Verification Service
  slug: navcen-ais-vessel-information
- baseURL: https://cgmix.uscg.mil
  baseurl_source: declared
  description: USCG approved equipment certification data
  name: United States Coast Guard Equipment API
  slug: united-states-coast-guard-equipment-api
- baseURL: https://cgmix.uscg.mil
  baseurl_source: declared
  description: Incident Investigation Report data
  name: United States Coast Guard Incident Reports API
  slug: united-states-coast-guard-incident-reports-api
- baseURL: https://cgmix.uscg.mil
  baseurl_source: declared
  description: Port State Information Exchange vessel safety data
  name: United States Coast Guard Port State Information API
  slug: united-states-coast-guard-port-state-information-api
- baseURL: https://cgmix.uscg.mil
  baseurl_source: declared
  description: National Vessel Documentation Center vessel records
  name: United States Coast Guard Vessel Documentation API
  slug: united-states-coast-guard-vessel-documentation-api
artifact_total: 25
collections:
- collection_type: open
  name: CGMIX Maritime Information Exchange API
  slug: open-cgmix-maritime-information-exchange
- collection_type: open
  name: CGMIX Maritime Information Exchange Equipment API
  slug: open-united-states-coast-guard-equipment-api
- collection_type: open
  name: CGMIX Maritime Information Exchange Equipment Incident Reports API
  slug: open-united-states-coast-guard-incident-reports-api
- collection_type: open
  name: CGMIX Maritime Information Exchange Equipment Port State Information API
  slug: open-united-states-coast-guard-port-state-information-api
- collection_type: open
  name: CGMIX Maritime Information Exchange Equipment Vessel Documentation API
  slug: open-united-states-coast-guard-vessel-documentation-api
common:
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/rules/united-states-coast-guard-rules.yml
  title: ''
  type: Spectral
  url: rules/united-states-coast-guard-rules.yml
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/rules/united-states-coast-guard-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/united-states-coast-guard-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/rules/cgmix-maritime-information-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/cgmix-maritime-information-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/json-ld/united-states-coast-guard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/united-states-coast-guard-context.jsonld
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/vocabulary/united-states-coast-guard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/united-states-coast-guard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/united-states-coast-guard/conformance/united-states-coast-guard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/united-states-coast-guard-conformance.yml
- group: other
  href: https://artifacts.apis.io/united-states-coast-guard/hosts/united-states-coast-guard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/united-states-coast-guard-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-coast-guard/plans/united-states-coast-guard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-coast-guard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-states-coast-guard/rate-limits/united-states-coast-guard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-coast-guard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-coast-guard/finops/united-states-coast-guard-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-coast-guard-finops.yml
- group: agent
  href: https://artifacts.apis.io/united-states-coast-guard/agentic-access/united-states-coast-guard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-coast-guard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-states-coast-guard/security/united-states-coast-guard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-coast-guard-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uscoastguard
- group: company
  title: ''
  type: Website
  url: https://navcen.uscg.gov
coverage:
  checked: '2026-12-21'
  detail: The provider's documentation pages return HTML error pages for attempted OpenAPI URLs, with no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://cgmix.uscg.mil/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-12-03'
description: The United States Coast Guard is a branch of the military responsible for enforcing maritime laws, protecting the nation's waterways and coastlines, and ensuring the safety and security of seafarers. They conduct search and rescue operations, respond to environmental disasters, combat illegal drug trafficking and immigration, and conduct security patrols to thwart terrorism threats. The USCG provides public APIs and data services through the CGMIX Maritime Information Exchange, the Navigation Center (NAVCEN), and the National Vessel Documentation Center (NVDC).
examples:
- key_count: 3
  name: Cgmix Get Equipment Details Example
  slug: cgmix-get-equipment-details-example
- key_count: 3
  name: Cgmix Get Vessel Cases Example
  slug: cgmix-get-vessel-cases-example
- key_count: 3
  name: Cgmix Get Vessel Summary Example
  slug: cgmix-get-vessel-summary-example
finops:
- has_sources: false
  method: generated
  name: United States Coast Guard Finops
  primary_unit: request
  service_category: API
  slug: united-states-coast-guard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-coast-guard.png
json_schemas:
- name: CGMIX Vessel Inspection Case
  property_count: 11
  slug: cgmix-vessel-case
- name: CGMIX Vessel
  property_count: 16
  slug: cgmix-vessel
json_structures:
- name: Cgmix Vessel Structure
  property_count: 0
  slug: cgmix-vessel-structure
jsonld:
- class_count: 5
  name: United States Coast Guard Context
  property_count: 19
  slug: united-states-coast-guard-context
layout: provider
modified: '2026-05-19'
name: United States Coast Guard
nav: Providers
network: true
overview: 'United States Coast Guard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Equipment API, Incident Reports API, Port State Information API, and 2 more. Tagged areas include Federal Government, Maritime Safety, Vessel Documentation, Emergency Response, and Law Enforcement.


  The United States Coast Guard catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.'
plans:
- name: United States Coast Guard Plans Pricing
  plan_count: 3
  slug: united-states-coast-guard-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: United States Coast Guard Rate Limits
  slug: united-states-coast-guard-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: United States Coast Guard — cgmix maritime information exchange rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: cgmix-maritime-information-exchange-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States Coast Guard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-coast-guard-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: United States Coast Guard API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: united-states-coast-guard-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 27.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/united-states-coast-guard/united-states-coast-guard-2026-06-20T200050.png
security:
- kind: domain-security
  name: United States Coast Guard Domain Security
  slug: united-states-coast-guard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: united-states-coast-guard
tags:
- Federal Government
- Maritime Safety
- Vessel Documentation
- Emergency Response
- Law Enforcement
website: https://navcen.uscg.gov
---
