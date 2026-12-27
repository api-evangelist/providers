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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: api.data.gov Agentic Access
  operation_count: 25
  slug: api-data-gov-agentic-access
  summary_line: 25 operations · 1 acting
api_count: 2
apis:
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Dataset API from api.data.gov — 1 operation(s) for dataset.
  name: api.data.gov Dataset API
  slug: api-data-gov-dataset-api
- baseURL: https://harvest.data.gov
  baseurl_source: contract
  conformant_ops: 0
  description: The Harvest Jobs API from api.data.gov — 4 operation(s) for harvest jobs.
  name: api.data.gov Harvest Jobs API
  slug: api-data-gov-harvest-jobs-api
- baseURL: https://harvest.data.gov
  baseurl_source: contract
  conformant_ops: 1
  description: The Harvest Records API from api.data.gov — 7 operation(s) for harvest records.
  name: api.data.gov Harvest Records API
  slug: api-data-gov-harvest-records-api
- baseURL: https://harvest.data.gov
  baseurl_source: contract
  conformant_ops: 0
  description: The Harvest Sources API from api.data.gov — 1 operation(s) for harvest sources.
  name: api.data.gov Harvest Sources API
  slug: api-data-gov-harvest-sources-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Keywords API from api.data.gov — 1 operation(s) for keywords.
  name: api.data.gov Keywords API
  slug: api-data-gov-keywords-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  description: The Location API from api.data.gov — 1 operation(s) for location.
  name: api.data.gov Location API
  slug: api-data-gov-location-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Locations API from api.data.gov — 1 operation(s) for locations.
  name: api.data.gov Locations API
  slug: api-data-gov-locations-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Organizations API from api.data.gov — 4 operation(s) for organizations.
  name: api.data.gov Organizations API
  slug: api-data-gov-organizations-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Publishers API from api.data.gov — 1 operation(s) for publishers.
  name: api.data.gov Publishers API
  slug: api-data-gov-publishers-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from api.data.gov — 1 operation(s) for search.
  name: api.data.gov Search API
  slug: api-data-gov-search-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Stats API from api.data.gov — 1 operation(s) for stats.
  name: api.data.gov Stats API
  slug: api-data-gov-stats-api
- baseURL: https://harvest.data.gov
  baseurl_source: contract
  description: The Validate API from api.data.gov — 1 operation(s) for validate.
  name: api.data.gov Validate API
  slug: api-data-gov-validate-api
- baseURL: https://catalog.data.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Open Search API from api.data.gov — 1 operation(s) for open search.
  name: api.data.gov Open Search API
  slug: api-data-gov-open-search-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/api-data-gov/capabilities/api-data-gov-capability-edges.yml
  title: api.data.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/api-data-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/api-data-gov/agentic-access/api-data-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-data-gov-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/api-data-gov/rules/api-data-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/api-data-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/api-data-gov/json-ld/api-data-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api-data-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/api-data-gov/vocabulary/api-data-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-data-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/api-data-gov/data-model/api-data-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-data-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/api-data-gov/errors/api-data-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-data-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-data-gov/conformance/api-data-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-data-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/api-data-gov/hosts/api-data-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-data-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-data-gov/vendors/api-data-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-data-gov-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://api.data.gov/signup/
- group: start
  title: ''
  type: DeveloperPortal
  url: http://api.agency.gov
- group: auth
  href: https://artifacts.apis.io/api-data-gov/security/api-data-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-data-gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.data.gov
- group: docs
  title: ''
  type: Documentation
  url: https://api.data.gov/docs/developer-manual/
- group: docs
  title: ''
  type: APIReference
  url: https://api.data.gov/docs/developer-manual/
- group: operate
  title: ''
  type: Support
  url: https://api.data.gov/contact/
- group: operate
  title: ''
  type: RateLimits
  url: https://api.data.gov/docs/rate-limits/
- group: design
  title: ''
  type: Errors
  url: https://api.data.gov/docs/api-key/
created: '2026-10-13'
description: api.data.gov provides a free API management service for United States federal agencies, enabling them to share government data publicly in compliance with the Open Government Data Act. Hosted by GSA’s Technology Transformation Services, it aggregates over 450 APIs across 25 agencies, offering documentation, metrics, and support for developers and agency administrators. The platform aims to simplify data release, improve transparency, and foster innovation through accessible, well‑documented government datasets.
json_schemas:
- name: ErrorInfo
  property_count: 7
  slug: api-data-gov-error-info
- name: JobInfo
  property_count: 15
  slug: api-data-gov-job-info
- name: KeywordsResults
  property_count: 4
  slug: api-data-gov-keywords-results
- name: LocationDetail
  property_count: 2
  slug: api-data-gov-location-detail
- name: LocationsResults
  property_count: 3
  slug: api-data-gov-locations-results
- name: OpensearchHealth
  property_count: 1
  slug: api-data-gov-opensearch-health
- name: OrgInfo
  property_count: 10
  slug: api-data-gov-org-info
- name: OrganizationsResults
  property_count: 2
  slug: api-data-gov-organizations-results
- name: PublishersResults
  property_count: 2
  slug: api-data-gov-publishers-results
- name: RecordInfo
  property_count: 13
  slug: api-data-gov-record-info
- name: SearchResults
  property_count: 3
  slug: api-data-gov-search-results
- name: SourceInfo
  property_count: 11
  slug: api-data-gov-source-info
- name: StatsResult
  property_count: 3
  slug: api-data-gov-stats-result
- name: ValidatorInfo
  property_count: 4
  slug: api-data-gov-validator-info
jsonld:
- class_count: 28
  name: Api Data Gov Context
  property_count: 85
  slug: api-data-gov-context
layout: provider
modified: '2026-10-13'
name: api.data.gov
nav: Providers
network: true
overview: 'api.data.gov publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Dataset API, Harvest Jobs API, Harvest Records API, and 10 more. Tagged areas include Company, Government, Data, and Open Data.


  The api.data.gov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  api.data.gov''s developer surface includes signup flow, documentation, API reference, support, and 15 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 0
  name: api.data.gov Rate Limits
  slug: api-data-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: api.data.gov API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: api-data-gov-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 13.3
      score: 10.2
      weight: 0.15
    base: 32.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/api-data-gov/api-data-gov-2026-11-03T120925.png
security:
- kind: domain-security
  name: api.data.gov Domain Security
  slug: api-data-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: api-data-gov
tags:
- Company
- Government
- Data
- Open Data
website: https://api.data.gov
---
