---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trefle Agentic Access
  operation_count: 18
  slug: trefle-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Access geographic distribution zones and retrieve plants native or established in specific regions.
  name: Trefle Distributions API
  slug: trefle-distributions-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve botanical division class classification data.
  name: Trefle Division Classes API
  slug: trefle-division-classes-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve botanical division order classification data.
  name: Trefle Division Orders API
  slug: trefle-division-orders-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve botanical division classification data.
  name: Trefle Divisions API
  slug: trefle-divisions-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve plant family classification and taxonomy data.
  name: Trefle Families API
  slug: trefle-families-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve plant genus classification data.
  name: Trefle Genus API
  slug: trefle-genus-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve botanical kingdom classification data.
  name: Trefle Kingdoms API
  slug: trefle-kingdoms-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Search, list, and retrieve plant species by various attributes including common name, scientific name, slug, and taxonomic identifiers.
  name: Trefle Plants API
  slug: trefle-plants-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Access detailed species information including taxonomy, morphology, growth characteristics, soil requirements, and geographic distributions.
  name: Trefle Species API
  slug: trefle-species-api
- baseURL: https://trefle.io/api/v1
  baseurl_source: declared
  description: Retrieve botanical subkingdom classification data.
  name: Trefle Subkingdoms API
  slug: trefle-subkingdoms-api
artifact_total: 35
collections:
- collection_type: open
  name: Trefle Distributions API
  slug: open-trefle-distributions-api
- collection_type: open
  name: Trefle Distributions Division Classes API
  slug: open-trefle-division-classes-api
- collection_type: open
  name: Trefle Distributions Division Orders API
  slug: open-trefle-division-orders-api
- collection_type: open
  name: Trefle Distributions Divisions API
  slug: open-trefle-divisions-api
- collection_type: open
  name: Trefle Distributions Families API
  slug: open-trefle-families-api
- collection_type: open
  name: Trefle Distributions Genus API
  slug: open-trefle-genus-api
- collection_type: open
  name: Trefle Distributions Kingdoms API
  slug: open-trefle-kingdoms-api
- collection_type: open
  name: Trefle Distributions Plants API
  slug: open-trefle-plants-api
- collection_type: open
  name: Trefle Distributions Species API
  slug: open-trefle-species-api
- collection_type: open
  name: Trefle Distributions Subkingdoms API
  slug: open-trefle-subkingdoms-api
- collection_type: open
  name: Trefle API
  slug: open-trefle
common:
- group: commercial
  href: https://artifacts.apis.io/trefle/plans/trefle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trefle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trefle/rate-limits/trefle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trefle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trefle/finops/trefle-finops.yml
  title: ''
  type: FinOps
  url: finops/trefle-finops.yml
- group: agent
  href: https://artifacts.apis.io/trefle/agentic-access/trefle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trefle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trefle/security/trefle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trefle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trefle/authentication/trefle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trefle-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trefle-api
- group: company
  title: ''
  type: Website
  url: https://trefle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trefle.io/
- group: start
  title: ''
  type: Signup
  url: https://trefle.io/users/sign_in
- group: build
  title: ''
  type: GitHub
  url: https://github.com/treflehq
- group: design
  href: https://artifacts.apis.io/trefle/vocabulary/trefle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trefle-vocabulary.yml
created: '2025-02-24'
description: An open, freely accessible botanical data source and REST API for plant information covering over 400,000 plant species with taxonomy, morphology, growth requirements, and geographic distributions.
examples:
- key_count: 2
  name: Trefle Get Species Example
  slug: trefle-get-species-example
- key_count: 2
  name: Trefle Search Plants Example
  slug: trefle-search-plants-example
finops:
- has_sources: false
  method: generated
  name: Trefle Finops
  primary_unit: request
  service_category: API
  slug: trefle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trefle.png
json_schemas:
- name: Trefle Plant
  property_count: 12
  slug: trefle-plant
- name: Trefle Species
  property_count: 19
  slug: trefle-species
json_structures:
- name: Trefle Species Structure
  property_count: 0
  slug: trefle-species-structure
jsonld:
- class_count: 44
  name: Trefle Context
  property_count: 0
  slug: trefle-context
layout: provider
modified: '2026-05-19'
name: Trefle
nav: Providers
network: true
overview: 'Trefle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Distributions API, Division Classes API, Division Orders API, and 7 more. Tagged areas include Agriculture, Botany, Open Data, Plants, and Science.


  The Trefle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trefle''s developer surface includes authentication, documentation, signup flow, GitHub presence, and 8 more developer resources.'
plans:
- name: Trefle Plans Pricing
  plan_count: 3
  slug: trefle-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Trefle Rate Limits
  slug: trefle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trefle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: trefle-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Trefle API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: trefle-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 72.6
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/trefle/trefle-2026-06-20T195651.png
security:
- kind: authentication
  name: Trefle Authentication
  slug: trefle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trefle Domain Security
  slug: trefle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trefle
tags:
- Agriculture
- Botany
- Open Data
- Plants
- Science
website: https://trefle.io/
---
