---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://<keycloak
  baseurl_source: declared
  description: The Ataccama API API from Ataccama — 1 operation(s) for ataccama api.
  name: Ataccama Ataccama API
  phrasing_intents:
  - id: post
    intent: Send a request to the Ataccama API root
    question: What does the Ataccama API root accept?
  phrasing_ops: 1
  slug: ataccama-ataccama-api-api
- baseURL: https://<keycloak
  baseurl_source: declared
  description: The Catalog API from Ataccama — 13 operation(s) for catalog.
  name: Ataccama Catalog API
  phrasing_intents:
  - id: post_api_catalog_v1_attributes_term_assignments_batch_batchid
    intent: Assign terms to attributes in a batch
    question: How do I assign business terms to a batch of attributes in the catalog?
  - id: post_api_catalog_v1_attributes_term_assignments_denylist_batch_batchid
    intent: Add terms to the denylist for attributes
    question: How do I block certain terms from being assigned to attributes?
  - id: post_api_catalog_v1_catalog_items_filter
    intent: Filter catalog items
    question: Which catalog items match a given filter?
  - id: get_api_catalog_v1_documentation_flow_configurations
    intent: List documentation flow configurations
    question: What configurations exist for the documentation flow?
  - id: post_api_catalog_v1_documentation_flow_start
    intent: Start a documentation flow
    question: How do I kick off a documentation flow for a connection?
  - id: post_api_catalog_v1_entities_batch_batchid
    intent: Create entities in a batch
    question: How do I create multiple entities in one batch?
  - id: get_api_catalog_v1_metadata_model_entities
    intent: List metadata model entities
    question: What entities exist in the metadata model?
  - id: get_api_catalog_v1_metadata_model_entities_businessTerm
    intent: List business terms
    question: What business terms are defined in the metadata model?
  phrasing_ops: 16
  slug: ataccama-catalog-api
- baseURL: https://<keycloak
  baseurl_source: declared
  description: The Data Quality API from Ataccama — 10 operation(s) for data quality.
  name: Ataccama Data Quality API
  phrasing_intents:
  - id: post_api_data_quality_v1_catalog_items_catalogitemurn_dq_monitors
    intent: Attach a data quality monitor to a catalog item
    question: How do I attach a data quality monitor to a column in my data catalog?
  - id: patch_api_data_quality_v1_catalog_items_catalogitemurn_dq_monitors_dqmonitorurn
    intent: Update a data quality monitor on a catalog item
    question: How do I change the thresholds of a data quality monitor already attached to a catalog item?
  - id: post_api_data_quality_v1_catalog_items_catalogitemurn_dq_monitors_dqmonitorurn_i
    intent: Add a manual rule instance to a data quality monitor
    question: How do I add a manual rule instance to an existing data quality monitor?
  - id: post_api_data_quality_v1_dq_dashboards_dqdashboardurn_publish
    intent: Publish a data quality dashboard
    question: How do I publish a data quality dashboard so it can be viewed?
  - id: post_api_data_quality_v1_results_dq_evaluation_bulk
    intent: Run data quality evaluations in bulk
    question: How do I run data quality evaluations for many rules or monitors at once?
  - id: get_api_data_quality_v1_rules_ruleurn_publish
    intent: Publish a data quality rule (legacy GET)
    question: Is there a legacy GET call that publishes a data quality rule?
  - id: post_api_data_quality_v1_rules_ruleurn_publish
    intent: Publish a data quality rule
    question: How do I publish a data quality rule so it runs?
  - id: delete_api_data_quality_v1_rules_ruleurn
    intent: Delete a data quality rule
    question: How do I delete a data quality rule?
  phrasing_ops: 13
  slug: ataccama-data-quality-api
- baseURL: https://<keycloak
  baseurl_source: declared
  description: The Reference Data API from Ataccama — 1 operation(s) for reference data.
  name: Ataccama Reference Data API
  phrasing_intents:
  - id: get_api_reference_data_v1_tables
    intent: List reference data tables
    question: Which reference data tables are available for standard values?
  phrasing_ops: 1
  slug: ataccama-reference-data-api
- baseURL: https://<keycloak
  baseurl_source: declared
  description: The Rest API from Ataccama — 1 operation(s) for rest.
  name: Ataccama Rest API
  phrasing_intents:
  - id: post_api_rest_master_viewname_typename
    intent: Create a record and trigger approval
    question: How do I create a record through the REST API and kick off an approval workflow?
  phrasing_ops: 1
  slug: ataccama-rest-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/ataccama/plans/ataccama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ataccama-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.ataccama.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://support.ataccama.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ataccama.com/
- group: design
  href: https://artifacts.apis.io/ataccama/rules/ataccama-rules.yml
  title: ''
  type: Spectral
  url: rules/ataccama-rules.yml
- group: design
  href: https://artifacts.apis.io/ataccama/json-ld/ataccama-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ataccama-context.jsonld
- group: design
  href: https://artifacts.apis.io/ataccama/vocabulary/ataccama-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ataccama-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ataccama/data-model/ataccama-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ataccama-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ataccama/changelog/ataccama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ataccama-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ataccama/security/ataccama-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ataccama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ataccama/authentication/ataccama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ataccama-authentication.yml
- group: design
  href: https://artifacts.apis.io/ataccama/conformance/ataccama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ataccama-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ataccama/llms/ataccama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ataccama-llms.txt
- group: auth
  href: https://artifacts.apis.io/ataccama/well-known/ataccama-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ataccama-security.txt
- group: auth
  href: https://artifacts.apis.io/ataccama/well-known/ataccama-jobs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ataccama-jobs-security.txt
- group: agent
  href: https://artifacts.apis.io/ataccama/well-known/ataccama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ataccama-well-known.yml
- group: other
  href: https://artifacts.apis.io/ataccama/hosts/ataccama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ataccama-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ataccama.com/trust-center
- group: start
  title: ''
  type: SignUp
  url: https://www.ataccama.com/contact/sign-up-for-newsletter
- group: company
  title: ''
  type: Newsroom
  url: https://www.ataccama.com/category/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ataccama.com/one/latest/release-notes/ataccama-17.0.0-release-notes.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ataccama.com/one/latest/getting-started/get-started-with-data-quality.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ataccama.com/ataccama-one-agentic/latest/rest-api/rest-api-overview.html
- group: auth
  href: https://artifacts.apis.io/ataccama/security/ataccama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ataccama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ataccama/security/ataccama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ataccama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ataccama.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ataccama.com/resources?search=&cat%5B%5D=66
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ataccama.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ataccama.com/legal/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/ataccama/terms/ataccama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ataccama-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ataccama/privacy/ataccama-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ataccama-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ataccama/compliance/ataccama-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ataccama-compliance.yml
- group: other
  href: https://artifacts.apis.io/ataccama/eligibility/ataccama-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ataccama-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ataccama/data-license/ataccama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ataccama-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://cdn.ataccama.com/mcp
  - status: 403
    url: https://community.ataccama.com/mcp
  - status: 403
    url: https://forgeglobal.com/ataccama_stock/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Ataccama provides an agentic data trust platform that combines data quality, observability, lineage, governance and master data management. Their solutions help enterprises accelerate business initiatives with trusted, high‑quality data, supporting AI, analytics and compliance across industries such as finance, insurance and manufacturing. The platform includes modules for data quality, catalog, lineage, reference data, and data observability, delivering a unified data trust foundation.
finops:
- has_sources: true
  method: derived
  name: Ataccama Finops
  primary_unit: ''
  service_category: ''
  slug: ataccama-finops
  template: true
image: https://www.ataccama.com/wp-content/uploads/2025/02/OG-Image-Homepage.jpg?v=1786540450
json_schemas:
- name: GetApiCatalogV1MetadataModelEntitiesBusinesstermResponse
  property_count: 7
  slug: ataccama-get-api-catalog-v1-metadata-model-entities-businessterm-response
- name: GetApiCatalogV1MetadataModelEntitiesResponse
  property_count: 2
  slug: ataccama-get-api-catalog-v1-metadata-model-entities-response
- name: GetApiCatalogV1V1IdUrnResponse
  property_count: 10
  slug: ataccama-get-api-catalog-v1-v1-id-urn-response
- name: PatchApiDataQualityV1CatalogItemsCatalogitemurnDqMonitorsDqm
  property_count: 2
  slug: ataccama-patch-api-data-quality-v1-catalog-items-catalogitemurn-dq-monitors-dqm
- name: PatchApiDataQualityV1RulesRuleurnRequest
  property_count: 2
  slug: ataccama-patch-api-data-quality-v1-rules-ruleurn-request
- name: PostApiCatalogV1V1IdResponse
  property_count: 6
  slug: ataccama-post-api-catalog-v1-v1-id-response
- name: PostResponse
  property_count: 4
  slug: ataccama-post-response
jsonld:
- class_count: 34
  name: Ataccama Context
  property_count: 47
  slug: ataccama-context
layout: provider
modified: '2026-09-26'
name: Ataccama
nav: Providers
network: true
overview: 'Ataccama is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Ataccama API, Catalog API, Data Quality API, and 2 more. Tagged areas include Company, Data Quality, Data Governance, Artificial Intelligence, and Enterprise.


  The Ataccama catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ataccama''s developer surface includes support, documentation, changelog, authentication, signup flow, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: Ataccama Plans Pricing
  plan_count: 1
  slug: ataccama-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Ataccama API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: ataccama-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.69
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 28.6
    developer_ergonomics: 46.5
    discoverability: 91.1
    operational_transparency: 23.8
  previous_composite: 48.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ataccama/ataccama-2026-10-11T100642.png
security:
- kind: authentication
  name: Ataccama Authentication
  slug: ataccama-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ataccama Domain Security
  slug: ataccama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ataccama Vulnerability Disclosure
  slug: ataccama-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ataccama
tags:
- Company
- Data Quality
- Data Governance
- Artificial Intelligence
- Enterprise
- Platform
website: https://www.ataccama.com/
---
