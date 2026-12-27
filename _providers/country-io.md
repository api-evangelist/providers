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
    operation_distinctiveness: na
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Country.io Agentic Access
  operation_count: 6
  slug: country-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: Capital cities by ISO2 code.
  name: Country.io Capitals API
  slug: country-io-capitals-api
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: Continent codes by ISO2 country code.
  name: Country.io Continents API
  slug: country-io-continents-api
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: Currency codes by ISO2 country code.
  name: Country.io Currency API
  slug: country-io-currency-api
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: ISO 3166-1 alpha-3 codes by ISO2 country code.
  name: Country.io ISO3 API
  slug: country-io-iso3-api
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: Country names by ISO2 code.
  name: Country.io Names API
  slug: country-io-names-api
- baseURL: https://country.io
  baseurl_source: spec
  conformant_ops: 0
  description: International dialing codes by ISO2 country code.
  name: Country.io Phone API
  slug: country-io-phone-api
artifact_total: 19
collections:
- collection_type: open
  name: Country.io Data Capitals API
  slug: open-country-io-capitals-api
- collection_type: open
  name: Country.io Data Capitals Continents API
  slug: open-country-io-continents-api
- collection_type: open
  name: Country.io Data Capitals Currency API
  slug: open-country-io-currency-api
- collection_type: open
  name: Country.io Data API
  slug: open-country-io-data
- collection_type: open
  name: Country.io Data Capitals ISO3 API
  slug: open-country-io-iso3-api
- collection_type: open
  name: Country.io Data Capitals Names API
  slug: open-country-io-names-api
- collection_type: open
  name: Country.io Data Capitals Phone API
  slug: open-country-io-phone-api
common:
- group: commercial
  href: https://artifacts.apis.io/country-io/plans/country-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/country-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/country-io/rate-limits/country-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/country-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/country-io/finops/country-io-finops.yml
  title: ''
  type: FinOps
  url: finops/country-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/country-io/agentic-access/country-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/country-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/country-io/security/country-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/country-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://country.io/
- group: other
  title: ''
  type: Data
  url: https://country.io/data/
- group: other
  title: ''
  type: Countries
  url: https://country.io/countries/
- group: other
  title: ''
  type: Rankings
  url: https://country.io/rankings/
- group: operate
  title: ''
  type: Contact
  url: https://country.io/contact/
- group: design
  href: https://artifacts.apis.io/country-io/vocabulary/country-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/country-io-vocabulary.yml
created: '2025-02-21'
description: 'Country.io is a small open data project that publishes a set of static JSON files mapping ISO 3166-1 alpha-2 country codes to common reference data: country names, capital cities, ISO 3166-1 alpha-3 codes, continent codes, international telephone dialing prefixes, and ISO 4217 currency codes. The files are commonly consumed as a lightweight country-data dataset for forms, country pickers, and analytics enrichment.'
finops:
- has_sources: false
  method: generated
  name: Country.io Finops
  primary_unit: request
  service_category: API
  slug: country-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/country-io.png
layout: provider
modified: '2026-05-19'
name: Country.io
nav: Providers
network: true
overview: 'Country.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Capitals API, Continents API, Currency API, and 3 more. Tagged areas include Capital, Continents, Countries, Currency, and Currency Codes.


  The Country.io catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Country.io Plans Pricing
  plan_count: 3
  slug: country-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Country.io Rate Limits
  slug: country-io-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Country.io — data rules
  rule_count: 7
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 1
  slug: country-io-data-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 13.3
      score: 4.6
      weight: 0.15
    base: 25.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 25.0
    contract_quality: 49.3
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/country-io/country-io-2026-06-20T175104.png
security:
- kind: domain-security
  name: Country.io Domain Security
  slug: country-io-domain-security
  summary_line: TLSv1.3
slug: country-io
tags:
- Capital
- Continents
- Countries
- Currency
- Currency Codes
- Dialing Codes
- Geography
- ISO 3166
- JSON
- Open Data
- Phone Codes
- Reference Data
website: https://country.io/
---
