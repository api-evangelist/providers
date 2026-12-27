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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CMS Open Payments Agentic Access
  operation_count: 8
  slug: open-payments-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://openpaymentsdata.cms.gov/api/1
  baseurl_source: declared
  description: Structured query over a dataset distribution.
  name: CMS Open Payments Datastore Query API
  slug: open-payments-datastore-query-api
- baseURL: https://openpaymentsdata.cms.gov/api/1
  baseurl_source: declared
  description: SQL query over a datastore resource.
  name: CMS Open Payments Datastore SQL API
  slug: open-payments-datastore-sql-api
- baseURL: https://openpaymentsdata.cms.gov/api/1
  baseurl_source: declared
  description: Bulk CSV or JSON download of query results.
  name: CMS Open Payments Download API
  slug: open-payments-download-api
- baseURL: https://openpaymentsdata.cms.gov/api/1
  baseurl_source: declared
  conformant_ops: 1
  description: DCAT-US dataset catalog and metadata.
  name: CMS Open Payments Metastore API
  slug: open-payments-metastore-api
- baseURL: https://openpaymentsdata.cms.gov/api/1
  baseurl_source: declared
  conformant_ops: 1
  description: Full-text and faceted dataset discovery.
  name: CMS Open Payments Search API
  slug: open-payments-search-api
artifact_total: 23
collections:
- collection_type: open
  name: CMS Open Payments Datastore Query API
  slug: open-open-payments-datastore-query-api
- collection_type: open
  name: CMS Open Payments Datastore Query Datastore SQL API
  slug: open-open-payments-datastore-sql-api
- collection_type: open
  name: CMS Open Payments Datastore Query Download API
  slug: open-open-payments-download-api
- collection_type: open
  name: CMS Open Payments Datastore Query Metastore API
  slug: open-open-payments-metastore-api
- collection_type: open
  name: CMS Open Payments Datastore Query Search API
  slug: open-open-payments-search-api
- collection_type: open
  name: CMS Open Payments API
  slug: open-open-payments
common:
- group: design
  href: https://artifacts.apis.io/open-payments/rules/open-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/open-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/open-payments/json-ld/open-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-payments/vocabulary/open-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-payments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-payments/data-model/open-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-payments/errors/open-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-payments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-payments/conformance/open-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-payments-conformance.yml
- group: other
  href: https://artifacts.apis.io/open-payments/hosts/open-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-payments-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-payments/vendors/open-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-payments-vendors.yml
- group: build
  href: https://artifacts.apis.io/open-payments/packages/open-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/open-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/open-payments/packages/open-payments-packages.yml
  title: ''
  type: Packages
  url: packages/open-payments-packages.yml
- group: agent
  href: https://artifacts.apis.io/open-payments/agentic-access/open-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-payments/security/open-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openpaymentsdata.cms.gov
- group: docs
  title: ''
  type: Documentation
  url: https://openpaymentsdata.cms.gov/about/api
- group: start
  title: ''
  type: SignUp
  url: https://www.cms.gov/priorities/key-initiatives/open-payments
- group: commercial
  href: https://artifacts.apis.io/open-payments/plans/open-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-payments/rate-limits/open-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-payments/finops/open-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/open-payments-finops.yml
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public API documentation.
  evidence:
  - status: 404
    url: https://openpaymentsdata.cms.gov/api/1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-11'
description: CMS Open Payments is the U.S. federal transparency program (run by the Centers for Medicare and Medicaid Services) that publishes payments and transfers of value made by drug and medical device manufacturers and group purchasing organizations to physicians, non-physician practitioners, and teaching hospitals. The public data site at openpaymentsdata.cms.gov exposes a free, open, no-authentication REST API (a DKAN-style data catalog under /api/1) that lets developers query general payments, research payments, and ownership and investment records by program year. The API offers a structured datastore query interface (filter, select, sort, paginate), a SQL query endpoint, CSV and JSON downloads, and a metastore catalog for dataset discovery and metadata. Reads are completely free and require no API key. Program Year 2025 alone contains roughly 17 million published records totaling about 14.67 billion dollars in payments.
finops:
- has_sources: true
  method: generated
  name: CMS Open Payments Finops
  primary_unit: ''
  service_category: Government Open Data
  slug: open-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-payments.png
json_schemas:
- name: Dataset
  property_count: 6
  slug: open-payments-dataset
- name: QueryResult
  property_count: 4
  slug: open-payments-query-result
- name: Query
  property_count: 5
  slug: open-payments-query
jsonld:
- class_count: 6
  name: Open Payments Context
  property_count: 23
  slug: open-payments-context
layout: provider
modified: '2026-07-11'
name: CMS Open Payments
nav: Providers
network: true
overview: 'CMS Open Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datastore Query API, Datastore SQL API, Download API, and 2 more. Tagged areas include Government Data, Healthcare, Open Data, Transparency, and Payments.


  The CMS Open Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CMS Open Payments'' developer surface includes documentation, signup flow, and 17 more developer resources.'
plans:
- name: CMS Open Payments Plans Pricing
  plan_count: 1
  slug: open-payments-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: CMS Open Payments Rate Limits
  slug: open-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CMS Open Payments API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: open-payments-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 13.3
      score: 7.4
      weight: 0.15
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 29.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-payments/open-payments-2026-08-07T190513.png
security:
- kind: authentication
  name: CMS Open Payments Authentication
  slug: open-payments-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: CMS Open Payments Domain Security
  slug: open-payments-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: open-payments-datastore-query
  slug: open-payments-datastore-query
  url: https://artifacts.apis.io/open-payments/skills/open-payments-datastore-query.md
slug: open-payments
tags:
- Government Data
- Healthcare
- Open Data
- Transparency
- Payments
- Clinical Data
- Physicians
- Open Government
- Public Sector
website: https://openpaymentsdata.cms.gov
---
