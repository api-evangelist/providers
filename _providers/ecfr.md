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
  - '{''url'': ''https://www.ecfr.gov'', ''status'': 302, ''note'': ''declared website redirects to https://unblock.federalregister.gov/ — a different registrable domain (ecfr.gov -> federalregister.gov), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: eCFR Agentic Access
  operation_count: 15
  slug: ecfr-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Access eCFR metadata through JSON
  name: eCFR Admin Service API
  slug: ecfr-admin-service-api
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Historical search of the eCFR
  name: eCFR Search Service API
  slug: ecfr-search-service-api
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Access CFR content and structure files through JSON and XML
  name: eCFR Versioner Service API
  slug: ecfr-versioner-service-api
artifact_total: 25
collections:
- collection_type: open
  name: eCFR API Documentation Admin Service API
  slug: open-ecfr-admin-service-api
- collection_type: open
  name: eCFR API Documentation Admin Service Search Service API
  slug: open-ecfr-search-service-api
- collection_type: open
  name: eCFR API Documentation Admin Service Versioner Service API
  slug: open-ecfr-versioner-service-api
common:
- group: other
  href: https://artifacts.apis.io/ecfr/capabilities/ecfr-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ecfr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecfr/agentic-access/ecfr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecfr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ecfr/security/ecfr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ecfr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ecfr/security/ecfr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecfr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecfr.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.ecfr.gov/developers/documentation/api/v1
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/usgpo
- group: company
  title: ''
  type: Blog
  url: https://www.federalregister.gov/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ecfr.gov/developers
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/plans/ecfr-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/rate-limits/ecfr-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/finops/ecfr-finops.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/openapi/ecfr-openapi.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/agency.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/cfr-title.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/search-result.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/content-version.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/correction.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-schema/cfr-ancestor.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/vocabulary/ecfr-vocabulary.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/json-ld/ecfr-context.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/examples/titles-response.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/examples/agencies-response.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/examples/search-results-response.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/examples/ancestry-response.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/ecfr/refs/heads/main/examples/versions-response.json
created: '2026-06-13'
description: Electronic Code of Federal Regulations REST API for accessing the official US Code of Federal Regulations, searching regulations, and retrieving regulatory version history.
examples:
- key_count: 1
  name: Agencies Response
  slug: agencies-response
- key_count: 1
  name: Ancestry Response
  slug: ancestry-response
- key_count: 2
  name: Search Results Response
  slug: search-results-response
- key_count: 2
  name: Titles Response
  slug: titles-response
- key_count: 2
  name: Versions Response
  slug: versions-response
finops:
- has_sources: false
  method: generated
  name: eCFR Finops
  primary_unit: ''
  service_category: ''
  slug: ecfr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecfr.png
json_schemas:
- name: AgenciesResponse
  property_count: 1
  slug: agencies-response
- name: Agency
  property_count: 7
  slug: agency
- name: CfrAncestor
  property_count: 6
  slug: cfr-ancestor
- name: CfrTitle
  property_count: 6
  slug: cfr-title
- name: ContentVersion
  property_count: 10
  slug: content-version
- name: EcfrCorrection
  property_count: 13
  slug: correction
- name: SearchResult
  property_count: 12
  slug: search-result
layout: provider
modified: '2026-06-13'
name: eCFR
nav: Providers
network: true
overview: 'eCFR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Admin Service API, Search Service API, and Versioner Service API. Tagged areas include Federal Regulations, Government, Legal, Compliance, and Open Data.


  The eCFR catalog on APIs.io includes 1 Spectral governance ruleset.


  eCFR''s developer surface includes documentation, engineering blog, pricing, code examples, and 22 more developer resources.'
plans:
- name: eCFR Plans Pricing
  plan_count: 1
  slug: ecfr-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: eCFR Rate Limits
  slug: ecfr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: eCFR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ecfr-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.3
      score: 16.7
      weight: 0.15
    base: 23.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 47.6
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ecfr/ecfr-2026-07-25T212731.png
security:
- kind: domain-security
  name: eCFR Domain Security
  slug: ecfr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: eCFR Vulnerability Disclosure
  slug: ecfr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ecfr
tags:
- Federal Regulations
- Government
- Legal
- Compliance
- Open Data
- United States
website: https://www.ecfr.gov
---
