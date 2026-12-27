---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Opendatasoft Agentic Access
  operation_count: 16
  slug: opendatasoft-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: 'OData 3.0 and 4.0 compliant REST API for querying Opendatasoft datasets using standard OData query parameters including filtering, sorting, pagination, field selection, and full-text search. Supports '
  name: Opendatasoft OData API
  slug: opendatasoft-odata-api
- description: 'Legacy REST API (v1) for searching datasets and records on Opendatasoft portals. Supports dataset search, dataset lookup, records search, records lookup, analysis, download, geo clustering, real-time '
  name: Opendatasoft Explore API v1 (Deprecated)
  slug: opendatasoft-explore-api-v1-deprecated
- baseURL: https://{domain}/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 0
  description: API to enumerate datasets
  name: Opendatasoft Catalog API
  slug: opendatasoft-catalog-api
- baseURL: https://{domain}/api/explore/v2.1
  baseurl_source: declared
  description: API to work on records
  name: Opendatasoft Dataset API
  slug: opendatasoft-dataset-api
artifact_total: 30
collections:
- collection_type: open
  name: Explore Catalog API
  slug: open-opendatasoft-catalog-api
- collection_type: open
  name: Explore Catalog Dataset API
  slug: open-opendatasoft-dataset-api
common:
- group: agent
  href: https://artifacts.apis.io/opendatasoft/agentic-access/opendatasoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opendatasoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opendatasoft/security/opendatasoft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opendatasoft-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opendatasoft/security/opendatasoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendatasoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opendatasoft/authentication/opendatasoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opendatasoft-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.huwise.com/en/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.opendatasoft.com/
- group: other
  title: ''
  type: Developer
  url: https://help.opendatasoft.com/
- group: operate
  title: ''
  type: Community
  url: https://community.huwise.com/p/help
- group: build
  title: ''
  type: GitHub
  url: https://github.com/opendatasoft
- group: company
  title: ''
  type: Blog
  url: https://www.huwise.com/en/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huwise.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huwise.com/en/terms-of-use/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/workspace/opendatasoft
- group: auth
  title: ''
  type: Authentication
  url: https://help.opendatasoft.com/apis/ods-explore-v2/#section/Authentication
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/opendatasoft/refs/heads/main/plans/opendatasoft-explore-api.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/opendatasoft/refs/heads/main/rate-limits/opendatasoft-explore-api.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/opendatasoft/refs/heads/main/finops/opendatasoft.yml
- group: other
  href: https://artifacts.apis.io/opendatasoft/privacy/opendatasoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opendatasoft-privacy-policy.yml
created: '2026-06-13'
description: Open data platform with REST APIs for accessing public datasets from 1,000+ cities and organizations, providing standard OData and JSON query interfaces. Now operating as Huwise, the platform powers 3,000+ data marketplaces and provides catalog, records, analysis, and export APIs across public portals worldwide.
examples:
- key_count: 2
  name: Catalog Datasets Search
  slug: catalog-datasets-search
- key_count: 3
  name: Dataset Export Csv
  slug: dataset-export-csv
- key_count: 2
  name: Dataset Facets
  slug: dataset-facets
- key_count: 2
  name: Dataset Records Query
  slug: dataset-records-query
finops:
- has_sources: false
  method: generated
  name: Opendatasoft
  primary_unit: ''
  service_category: ''
  slug: opendatasoft
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendatasoft.png
json_schemas:
- name: Attachment
  property_count: 2
  slug: attachment
- name: Dataset
  property_count: 9
  slug: dataset
- name: Datasets
  property_count: 3
  slug: datasets
- name: Enum Format Datasets
  property_count: 0
  slug: enum-format-datasets
- name: Facet Enumeration
  property_count: 2
  slug: facet_enumeration
- name: Facet Value Enumeration
  property_count: 4
  slug: facet_value_enumeration
- name: Links
  property_count: 2
  slug: links
- name: Record
  property_count: 4
  slug: record
- name: Records
  property_count: 3
  slug: records
jsonld:
- class_count: 4
  name: Opendatasoft Context
  property_count: 46
  slug: opendatasoft-context
layout: provider
modified: '2026-06-13'
name: Opendatasoft
nav: Providers
network: true
overview: 'Opendatasoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Dataset API, and 2 more. Tagged areas include Open Data, Datasets, Public Data, OData, and REST.


  The Opendatasoft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opendatasoft''s developer surface includes authentication, GitHub presence, engineering blog, and 15 more developer resources.'
plans:
- name: Opendatasoft Explore Api
  plan_count: 3
  slug: opendatasoft-explore-api
- name: Opendatasoft Odata Api
  plan_count: 3
  slug: opendatasoft-odata-api
random_paper: 8
rate_limits:
- limit_count: 4
  name: Opendatasoft Explore Api
  slug: opendatasoft-explore-api
- limit_count: 3
  name: Opendatasoft Odata Api
  slug: opendatasoft-odata-api
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Opendatasoft — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: opendatasoft-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 69.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/opendatasoft/opendatasoft-2026-06-20T190954.png
security:
- kind: authentication
  name: Opendatasoft Authentication
  slug: opendatasoft-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Opendatasoft Domain Security
  slug: opendatasoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opendatasoft Vulnerability Disclosure
  slug: opendatasoft-vulnerability-disclosure
  summary_line: no policy recorded
slug: opendatasoft
tags:
- Open Data
- Datasets
- Public Data
- OData
- REST
- Government
- Cities
- Data Catalog
website: https://www.huwise.com/en/
---
