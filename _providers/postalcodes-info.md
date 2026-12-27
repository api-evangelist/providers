---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PostalCodes.info Agentic Access
  operation_count: 5
  slug: postalcodes-info-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://postalcodes.info
  baseurl_source: spec
  description: Country-level CSV, XLSX and JSON exports.
  name: PostalCodes.info Downloads API
  slug: postalcodes-info-downloads-api
- baseURL: https://postalcodes.info
  baseurl_source: spec
  description: Canonical HTML pages for manual review and citation.
  name: PostalCodes.info Lookup Pages API
  slug: postalcodes-info-lookup-pages-api
- baseURL: https://postalcodes.info
  baseurl_source: spec
  description: Interactive postal-code and locality lookup.
  name: PostalCodes.info Search API
  slug: postalcodes-info-search-api
artifact_total: 26
collections:
- collection_type: open
  name: PostalCodes.info Postal Code Reference Downloads API
  slug: open-postalcodes-info-downloads-api
- collection_type: open
  name: PostalCodes.info Postal Code Reference Downloads Lookup Pages API
  slug: open-postalcodes-info-lookup-pages-api
- collection_type: open
  name: PostalCodes.info Postal Code Reference Downloads Search API
  slug: open-postalcodes-info-search-api
- collection_type: open
  name: PostalCodes.info Postal Code Reference API
  slug: open-postalcodes-info
common:
- group: commercial
  href: https://artifacts.apis.io/postalcodes-info/plans/postalcodes-info-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postalcodes-info-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postalcodes-info/rate-limits/postalcodes-info-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postalcodes-info-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postalcodes-info/finops/postalcodes-info-finops.yml
  title: ''
  type: FinOps
  url: finops/postalcodes-info-finops.yml
- group: agent
  href: https://artifacts.apis.io/postalcodes-info/agentic-access/postalcodes-info-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postalcodes-info-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/postalcodes-info/security/postalcodes-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postalcodes-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postalcodes.info/
- group: docs
  title: ''
  type: Documentation
  url: https://postalcodes.info/api
- group: docs
  title: ''
  type: Dataset Documentation
  url: https://postalcodes.info/datasets
- group: docs
  title: ''
  type: OpenAPI
  url: https://postalcodes.info/openapi.json
- group: commercial
  title: ''
  type: License
  url: https://postalcodes.info/licensing
- group: commercial
  title: ''
  type: License
  url: https://opendatacommons.org/licenses/odbl/1-0/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postalcodes.info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postalcodes.info/privacy
- group: operate
  title: ''
  type: Contact
  url: https://postalcodes.info/contact
- group: other
  title: ''
  type: DataSources
  url: https://postalcodes.info/data-sources
- group: other
  title: ''
  type: UpdatePolicy
  url: https://postalcodes.info/update-policy
- group: other
  title: ''
  type: APIsJSON
  url: https://raw.githubusercontent.com/PabloCirre/postalcodes-info-open-data/main/apis.json
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PabloCirre/postalcodes-info-open-data
- group: other
  title: ''
  type: Citation
  url: https://zenodo.org/records/19493709
- group: other
  title: ''
  type: MethodologyNote
  url: https://zenodo.org/records/19930578
- group: other
  title: ''
  type: CoverageBenchmark
  url: https://zenodo.org/records/19930688
- group: commercial
  href: https://artifacts.apis.io/postalcodes-info/terms/postalcodes-info-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postalcodes-info-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postalcodes-info/privacy/postalcodes-info-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postalcodes-info-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postalcodes-info/eligibility/postalcodes-info-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postalcodes-info-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postalcodes-info/ai-preferences/postalcodes-info-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postalcodes-info-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postalcodes-info/data-license/postalcodes-info-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postalcodes-info-data-license.yml
created: '2026-05-16'
description: Postal-code lookup, search, country exports, and address validation worldwide. PostalCodes.info publishes a same-origin reference API and bulk CSV / JSON / XLSX downloads for 123+ countries, anchored on GeoNames and national open-data feeds, released under the Open Database License (ODbL) 1.0.
examples:
- key_count: 6
  name: PostalCodes.info Create Download Token Example
  slug: postalcodes-info-create-download-token-example
- key_count: 7
  name: PostalCodes.info Download Country Dataset Example
  slug: postalcodes-info-download-country-dataset-example
- key_count: 6
  name: PostalCodes.info Get Country Lookup Page Example
  slug: postalcodes-info-get-country-lookup-page-example
- key_count: 2
  name: PostalCodes.info Postal Record Example
  slug: postalcodes-info-postal-record-example
- key_count: 5
  name: PostalCodes.info Preview Country Records Example
  slug: postalcodes-info-preview-country-records-example
- key_count: 5
  name: PostalCodes.info Search Postal Codes Example
  slug: postalcodes-info-search-postal-codes-example
- key_count: 2
  name: PostalCodes.info Search Suggestion Example
  slug: postalcodes-info-search-suggestion-example
finops:
- has_sources: false
  method: generated
  name: PostalCodes.info Finops
  primary_unit: ''
  service_category: ''
  slug: postalcodes-info-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postalcodes-info.png
json_schemas:
- name: Error
  property_count: 1
  slug: postalcodes-info-error
- name: PostalRecord
  property_count: 8
  slug: postalcodes-info-postal-record
- name: SearchSuggestion
  property_count: 4
  slug: postalcodes-info-search-suggestion
json_structures:
- name: PostalCodes.info Postal Record Structure
  property_count: 0
  slug: postalcodes-info-postal-record-structure
jsonld:
- class_count: 11
  name: Postalcodes Info Context
  property_count: 8
  slug: postalcodes-info-context
layout: provider
modified: '2026-05-19'
name: PostalCodes.info
nav: Providers
network: true
overview: 'PostalCodes.info publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Downloads API, Lookup Pages API, and Search API. Tagged areas include Postal Codes, Geocoding, Open Data, Address Validation, and Logistics.


  The PostalCodes.info catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PostalCodes.info''s developer surface includes documentation, GitHub presence, and 24 more developer resources.'
plans:
- name: PostalCodes.info Plans Pricing
  plan_count: 1
  slug: postalcodes-info-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: PostalCodes.info Rate Limits
  slug: postalcodes-info-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PostalCodes.info — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: postalcodes-info-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: PostalCodes.info API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: postalcodes-info-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 73.8
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/postalcodes-info/postalcodes-info-2026-06-20T191947.png
security:
- kind: domain-security
  name: PostalCodes.info Domain Security
  slug: postalcodes-info-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postalcodes-info
tags:
- Postal Codes
- Geocoding
- Open Data
- Address Validation
- Logistics
website: https://postalcodes.info/
---
