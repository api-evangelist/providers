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
  name: United States Fire Administration Agentic Access
  operation_count: 4
  slug: united-states-fire-administration-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 1
  description: OpenFEMA dataset metadata
  name: United States Fire Administration Datasets API
  slug: united-states-fire-administration-datasets-api
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 0
  description: FEMA disaster declaration data
  name: United States Fire Administration Disaster Declarations API
  slug: united-states-fire-administration-disaster-declarations-api
artifact_total: 18
collections:
- collection_type: open
  name: OpenFEMA Fire Data API
  slug: open-openfema-fire-data
- collection_type: open
  name: OpenFEMA Fire Data Datasets API
  slug: open-united-states-fire-administration-datasets-api
- collection_type: open
  name: OpenFEMA Fire Data Datasets Disaster Declarations API
  slug: open-united-states-fire-administration-disaster-declarations-api
common:
- group: commercial
  href: https://artifacts.apis.io/united-states-fire-administration/plans/united-states-fire-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-fire-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-states-fire-administration/rate-limits/united-states-fire-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-fire-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-fire-administration/finops/united-states-fire-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-fire-administration-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fema.gov/about/news-multimedia/blog
- group: other
  href: https://artifacts.apis.io/united-states-fire-administration/capabilities/united-states-fire-administration-capability-edges.yml
  title: United States Fire Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/united-states-fire-administration-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/united-states-fire-administration/agentic-access/united-states-fire-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-fire-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-states-fire-administration/security/united-states-fire-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-fire-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usfire
created: '2024-12-03'
description: The United States Fire Administration (USFA) is a government agency under the Federal Emergency Management Agency (FEMA) that is responsible for providing leadership and support to fire departments across the country. The USFA works to improve fire prevention and safety by disseminating training and education programs, conducting research on fire-related issues, and developing national fire prevention initiatives. USFA manages the National Fire Incident Reporting System (NFIRS) and the National Fire Academy (NFA). Fire incident data is accessible through the OpenFEMA API platform at www.fema.gov/api/open.
examples:
- key_count: 3
  name: Openfema Get Disaster Declarations Example
  slug: openfema-get-disaster-declarations-example
- key_count: 3
  name: Openfema List Datasets Example
  slug: openfema-list-datasets-example
finops:
- has_sources: false
  method: generated
  name: United States Fire Administration Finops
  primary_unit: request
  service_category: API
  slug: united-states-fire-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-fire-administration.png
json_schemas:
- name: FEMA Disaster Declaration
  property_count: 12
  slug: usfa-disaster-declaration
- name: NFIRS Fire Incident
  property_count: 25
  slug: usfa-nfirs-incident
json_structures:
- name: Usfa Disaster Declaration Structure
  property_count: 0
  slug: usfa-disaster-declaration-structure
jsonld:
- class_count: 3
  name: United States Fire Administration Context
  property_count: 13
  slug: united-states-fire-administration-context
layout: provider
modified: '2026-10-06'
name: United States Fire Administration
nav: Providers
network: true
overview: 'United States Fire Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Datasets API and Disaster Declarations API. Tagged areas include Federal Government, Fire Safety, Emergency Management, Public Safety, and FEMA.


  The United States Fire Administration catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United States Fire Administration''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: United States Fire Administration Plans Pricing
  plan_count: 3
  slug: united-states-fire-administration-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: United States Fire Administration Rate Limits
  slug: united-states-fire-administration-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: United States Fire Administration — openfema fire data rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: openfema-fire-data-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States Fire Administration — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-fire-administration-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 55.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/united-states-fire-administration/united-states-fire-administration-2026-06-20T200055.png
security:
- kind: domain-security
  name: United States Fire Administration Domain Security
  slug: united-states-fire-administration-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: united-states-fire-administration
tags:
- Federal Government
- Fire Safety
- Emergency Management
- Public Safety
- FEMA
---
