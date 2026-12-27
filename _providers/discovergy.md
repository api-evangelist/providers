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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: inexogy Agentic Access
  operation_count: 26
  slug: discovergy-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Access API from inexogy — 1 operation(s) for access.
  name: inexogy Access API
  slug: discovergy-access-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Calendar API from inexogy — 2 operation(s) for calendar.
  name: inexogy Calendar API
  slug: discovergy-calendar-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Disaggregation API from inexogy — 3 operation(s) for disaggregation.
  name: inexogy Disaggregation API
  slug: discovergy-disaggregation-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The LoadProfile API from inexogy — 1 operation(s) for loadprofile.
  name: inexogy Load Profile API
  slug: discovergy-loadprofile-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Metadata API from inexogy — 5 operation(s) for metadata.
  name: inexogy Metadata API
  slug: discovergy-metadata-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The OAuth1 API from inexogy — 4 operation(s) for oauth1.
  name: inexogy O Auth1 API
  slug: discovergy-oauth1-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Readings API from inexogy — 3 operation(s) for readings.
  name: inexogy Readings API
  slug: discovergy-readings-api
- baseURL: https://api.inexogy.com/
  baseurl_source: declared
  description: The Virtual API from inexogy — 1 operation(s) for virtual.
  name: inexogy Virtual API
  slug: discovergy-virtual-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/discovergy/capabilities/discovergy-capability-edges.yml
  title: inexogy Business Capability Map
  type: CapabilityMap
  url: capabilities/discovergy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/discovergy/agentic-access/discovergy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/discovergy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/discovergy/rules/discovergy-rules.yml
  title: ''
  type: Spectral
  url: rules/discovergy-rules.yml
- group: design
  href: https://artifacts.apis.io/discovergy/json-ld/discovergy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/discovergy-context.jsonld
- group: design
  href: https://artifacts.apis.io/discovergy/vocabulary/discovergy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/discovergy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/discovergy/data-model/discovergy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/discovergy-data-model.yml
- group: design
  href: https://artifacts.apis.io/discovergy/errors/discovergy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/discovergy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/discovergy/conformance/discovergy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/discovergy-conformance.yml
- group: other
  href: https://artifacts.apis.io/discovergy/hosts/discovergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/discovergy-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inexogy.com/status/default
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.inexogy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.inexogy.com/blog/
- group: auth
  href: https://artifacts.apis.io/discovergy/security/discovergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discovergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inexogy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.inexogy.com/ueber-uns/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inexogy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inexogy.com/datenschutz/
created: '2026-11-16'
description: Inexogy is a German smart‑metering specialist offering interoperable gateway platforms and data services to enable real‑time energy consumption transparency. For over a decade it operates as a nationwide meter data provider, supporting utilities, energy suppliers, and installers with high‑resolution measurements, dynamic tariff integration and tenant‑energy solutions. The company emphasizes sustainable energy transition, renewable integration and customer‑centric digital services.
image: https://www.inexogy.com/wp-content/uploads/2025/03/Smart-Meter-Bestellen.jpg
json_schemas:
- name: Activity
  property_count: 7
  slug: discovergy-activity
- name: CalendarInterval
  property_count: 3
  slug: discovergy-calendar-interval
- name: Calendar
  property_count: 11
  slug: discovergy-calendar
- name: EnergyByDeviceMeasurement
  property_count: 9
  slug: discovergy-energy-by-device-measurement
- name: Measurement
  property_count: 2
  slug: discovergy-measurement
- name: Meter
  property_count: 19
  slug: discovergy-meter
jsonld:
- class_count: 9
  name: Discovergy Context
  property_count: 63
  slug: discovergy-context
layout: provider
modified: '2026-11-16'
name: inexogy
nav: Providers
network: true
overview: 'inexogy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access API, Calendar API, Disaggregation API, and 5 more. Tagged areas include Company, Smart Metering, Energy, Data Platform, and Germany.


  The inexogy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  inexogy''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: inexogy API Rules
  rule_count: 30
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 6
  slug: discovergy-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: inexogy Domain Security
  slug: discovergy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: discovergy
tags:
- Company
- Smart Metering
- Energy
- Data Platform
- Germany
website: https://www.inexogy.com/
---
