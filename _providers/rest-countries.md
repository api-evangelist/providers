---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: REST Countries Agentic Access
  operation_count: 16
  slug: rest-countries-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  conformant_ops: 0
  description: Bulk retrieval of every country in the dataset.
  name: REST Countries All API
  slug: rest-countries-all-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by ISO 3166-1 alpha-2, alpha-3, numeric, or CIOC code.
  name: REST Countries Alpha API
  slug: rest-countries-alpha-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by capital city.
  name: REST Countries Capital API
  slug: rest-countries-capital-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by ISO 4217 currency code or currency name.
  name: REST Countries Currency API
  slug: rest-countries-currency-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by demonym (citizen designation).
  name: REST Countries Demonym API
  slug: rest-countries-demonym-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  conformant_ops: 0
  description: Lookup countries filtered by ISO 3166-1 independence status.
  name: REST Countries Independent API
  slug: rest-countries-independent-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by ISO 639 language code or language name.
  name: REST Countries Language API
  slug: rest-countries-language-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by common or official name.
  name: REST Countries Name API
  slug: rest-countries-name-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries within a UN geographic region.
  name: REST Countries Region API
  slug: rest-countries-region-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries within a UN geographic subregion.
  name: REST Countries Subregion API
  slug: rest-countries-subregion-api
- baseURL: https://restcountries.com/v3.1
  baseurl_source: declared
  description: Lookup countries by translated name.
  name: REST Countries Translation API
  slug: rest-countries-translation-api
- baseURL: https://api.restcountries.com/countries/v5
  baseurl_source: contract
  description: Country lookup and search endpoints
  name: REST Countries API
  slug: rest-countries-countries-api
- baseURL: https://api.restcountries.com
  baseurl_source: declared
  description: Aggregate searches across code and name field families.
  name: REST Countries Aggregates API
  slug: rest-countries-aggregates-api
- baseURL: https://api.restcountries.com
  baseurl_source: declared
  description: Currency conversion and exchange-rate endpoints.
  name: REST Countries Currencies API
  slug: rest-countries-currencies-api
- baseURL: https://api.restcountries.com
  baseurl_source: declared
  description: Email address analysis endpoints.
  name: REST Countries Email Intelligence API
  slug: rest-countries-email-intelligence-api
- baseURL: https://api.restcountries.com
  baseurl_source: declared
  description: IP geolocation endpoints.
  name: REST Countries IP API
  slug: rest-countries-ip-api
- baseURL: https://api.restcountries.com
  baseurl_source: declared
  description: User-agent parsing endpoints.
  name: REST Countries User Agent API
  slug: rest-countries-user-agent-api
artifact_total: 51
asyncapis:
- description: ''
  name: Rest Countries Webhooks
  slug: rest-countries-webhooks
collections:
- collection_type: open
  name: REST Countries All API
  slug: open-rest-countries-all-api
- collection_type: open
  name: REST Countries All Alpha API
  slug: open-rest-countries-alpha-api
- collection_type: open
  name: REST Countries All Capital API
  slug: open-rest-countries-capital-api
- collection_type: open
  name: REST Countries API
  slug: open-rest-countries-countries-api
- collection_type: open
  name: REST Countries All Currency API
  slug: open-rest-countries-currency-api
- collection_type: open
  name: REST Countries All Demonym API
  slug: open-rest-countries-demonym-api
- collection_type: open
  name: REST Countries All Independent API
  slug: open-rest-countries-independent-api
- collection_type: open
  name: REST Countries All Language API
  slug: open-rest-countries-language-api
- collection_type: open
  name: REST Countries All Name API
  slug: open-rest-countries-name-api
- collection_type: open
  name: REST Countries All Region API
  slug: open-rest-countries-region-api
- collection_type: open
  name: REST Countries All Subregion API
  slug: open-rest-countries-subregion-api
- collection_type: open
  name: REST Countries All Translation API
  slug: open-rest-countries-translation-api
- collection_type: open
  name: REST Countries
  slug: open-rest-countries
common:
- group: agent
  href: https://artifacts.apis.io/rest-countries/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/rest-countries/lifecycle/rest-countries-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rest-countries-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/lifecycle/rest-countries-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rest-countries-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/rules/rest-countries-rules.yml
  title: ''
  type: Spectral
  url: rules/rest-countries-rules.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/rules/rest-countries-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rest-countries-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/asyncapi/rest-countries-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rest-countries-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/data-model/rest-countries-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rest-countries-data-model.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/errors/rest-countries-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rest-countries-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/conformance/rest-countries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rest-countries-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rest-countries/llms/rest-countries-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rest-countries-llms.txt
- group: other
  href: https://artifacts.apis.io/rest-countries/hosts/rest-countries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rest-countries-hosts.yml
- group: build
  href: https://artifacts.apis.io/rest-countries/integrations/rest-countries-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rest-countries-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rest-countries/vendors/rest-countries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rest-countries-vendors.yml
- group: build
  href: https://artifacts.apis.io/rest-countries/packages/rest-countries-packages.yml
  title: ''
  type: SDKs
  url: packages/rest-countries-packages.yml
- group: build
  href: https://artifacts.apis.io/rest-countries/packages/rest-countries-packages.yml
  title: ''
  type: Packages
  url: packages/rest-countries-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restcountries.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://restcountries.com/support
- group: operate
  title: ''
  type: Roadmap
  url: https://restcountries.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://restcountries.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://restcountries.com/log-in
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mozilla.org/
- group: docs
  title: ''
  type: APIReference
  url: https://restcountries.com/changelog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/restcountries/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apilayer/restcountries/releases
- group: agent
  href: https://artifacts.apis.io/rest-countries/agentic-access/rest-countries-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rest-countries-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rest-countries/security/rest-countries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rest-countries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restcountries.com
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/restcountries
- group: other
  title: ''
  type: SourceRepository
  url: https://gitlab.com/restcountries/restcountries
- group: other
  title: ''
  type: Mirror
  url: https://github.com/restcountries/restcountries
- group: commercial
  title: ''
  type: License
  url: https://www.mozilla.org/en-US/MPL/2.0/
- group: design
  href: https://artifacts.apis.io/rest-countries/rules/rest-countries-rules.yml
  title: ''
  type: SpectralRules
  url: rules/rest-countries-rules.yml
- group: design
  href: https://artifacts.apis.io/rest-countries/vocabulary/rest-countries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rest-countries-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/rest-countries/authentication/rest-countries-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rest-countries-authentication.yml
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apilayer/restcountries
- group: commercial
  title: ''
  type: Pricing
  url: https://restcountries.com/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://status.restcountries.com
- group: commercial
  href: https://artifacts.apis.io/rest-countries/plans/rest-countries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rest-countries-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rest-countries/rate-limits/rest-countries-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rest-countries-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rest-countries/finops/rest-countries-finops.yml
  title: ''
  type: FinOps
  url: finops/rest-countries-finops.yml
created: '2026-05-28'
description: REST Countries is a free, open-source RESTful API that returns rich country reference data — ISO 3166-1 codes (cca2, cca3, ccn3, cioc), common/official and native names, translations, capitals, regions and subregions, continents, currencies, languages, calling codes, top-level domains, timezones, geographic coordinates, borders, area, population, demonyms, flags and coats of arms, postal code formats, Gini index, FIFA code, independence and UN membership status, driving side, and start of week. The canonical hosted instance runs at restcountries.com (v3.1) and the source is community-maintained at github.com/apilayer/restcountries (mirror of gitlab.com/restcountries/restcountries), licensed under MPL-2.0. The hosted API is unauthenticated and free; for production use the project encourages self-hosting from source.
examples:
- key_count: 1
  name: Error 401 Unauthorized
  slug: error-401-unauthorized
- key_count: 1
  name: List All Countries Response
  slug: list-all-countries-response
- key_count: 1
  name: Lookup By Alpha2 Code Response
  slug: lookup-by-alpha2-code-response
- key_count: 35
  name: REST Countries Country Example
  slug: rest-countries-country-example
- key_count: 1
  name: Search By Name Response
  slug: search-by-name-response
finops:
- has_sources: false
  method: generated
  name: REST Countries Finops
  primary_unit: ''
  service_category: ''
  slug: rest-countries-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json-icons/rest-countries.png
json_schemas:
- name: CountriesListResponse
  property_count: 1
  slug: countries-list-response
- name: Country
  property_count: 29
  slug: country
- name: ErrorResponse
  property_count: 1
  slug: error-response
- name: Country
  property_count: 35
  slug: rest-countries-country
json_structures:
- name: REST Countries Country Structure
  property_count: 35
  slug: rest-countries-country-structure
jsonld:
- class_count: 0
  name: Rest Countries Api Context
  property_count: 0
  slug: rest-countries-api
- class_count: 49
  name: Rest Countries Context
  property_count: 0
  slug: rest-countries-context
layout: provider
modified: '2026-09-16'
name: REST Countries
nav: Providers
network: true
overview: 'REST Countries publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including All API, Alpha API, Capital API, and 14 more. Tagged areas include Countries, Geocoding, Geography, ISO 3166, and Open Source.


  The REST Countries catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  REST Countries'' developer surface includes support, documentation, API reference, authentication, pricing, and 35 more developer resources.'
plans:
- name: REST Countries Plans Pricing
  plan_count: 2
  slug: rest-countries-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: REST Countries Rate Limits
  slug: rest-countries-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: REST Countries — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rest-countries-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: REST Countries API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: rest-countries-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 57.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.72
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.4
    catalog_earned_first_party: 8.0
    catalog_gap: 44.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 74.5
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 29.4
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rest-countries/rest-countries-2026-06-20T193018.png
security:
- kind: authentication
  name: REST Countries Authentication
  slug: rest-countries-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: REST Countries Domain Security
  slug: rest-countries-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rest-countries
tags:
- Countries
- Geocoding
- Geography
- ISO 3166
- Open Source
- Public APIs
- Reference Data
- Currency
- Language
- Capital
- Regions
- Subregions
- Translation
website: https://restcountries.com
---
