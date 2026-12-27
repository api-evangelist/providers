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
  band: agent-aware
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mockaroo Agentic Access
  operation_count: 11
  slug: mockaroo-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.mockaroo.com
  baseurl_source: declared
  description: Manage named CSV datasets used as lookup sources.
  name: Mockaroo Datasets API
  phrasing_intents:
  - id: uploadDataset
    intent: Upload a CSV dataset
    question: How do I upload a CSV file so it can be used as a lookup source?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I remove a dataset I uploaded?
  phrasing_ops: 2
  slug: mockaroo-datasets-api
- baseURL: https://api.mockaroo.com
  baseurl_source: declared
  description: Manage long-running background generation jobs.
  name: Mockaroo Downloads API
  phrasing_intents:
  - id: getDownload
    intent: Check a background data generation job
    question: Has my large mock data job finished yet?
  - id: cancelDownload
    intent: Cancel a background data generation job
    question: Can I cancel a large mock data job that's still running?
  phrasing_ops: 2
  slug: mockaroo-downloads-api
- baseURL: https://api.mockaroo.com
  baseurl_source: declared
  description: Generate mock data records on demand in multiple formats.
  name: Mockaroo Generate API
  phrasing_intents:
  - id: generateJson
    intent: Generate mock records as JSON
    question: How do I generate fake customer data as JSON?
  - id: generateCsv
    intent: Generate mock records as CSV
    question: How do I export generated data as a CSV file?
  - id: generateTxt
    intent: Generate mock records as tab-separated text
    question: How do I get generated data as tab-separated text?
  - id: generateCustom
    intent: Generate mock records with a custom delimiter
    question: How do I generate data using my own field delimiter?
  - id: generateSql
    intent: Generate SQL INSERT statements for mock data
    question: How do I generate SQL insert statements from a mock schema?
  - id: generateXml
    intent: Generate mock records as XML
    question: How do I export generated data as an XML document?
  phrasing_ops: 6
  slug: mockaroo-generate-api
- baseURL: https://api.mockaroo.com
  baseurl_source: declared
  description: Discover available built-in field types.
  name: Mockaroo Types API
  phrasing_intents:
  - id: listTypes
    intent: List the built-in field types
    question: What field types does Mockaroo support for generating mock data?
  phrasing_ops: 1
  slug: mockaroo-types-api
artifact_total: 75
collections:
- collection_type: postman
  name: Mockaroo Datasets API
  slug: postman-mockaroo-datasets-api
- collection_type: postman
  name: Mockaroo Datasets Downloads API
  slug: postman-mockaroo-downloads-api
- collection_type: postman
  name: Mockaroo Datasets Generate API
  slug: postman-mockaroo-generate-api
- collection_type: postman
  name: Mockaroo Datasets Types API
  slug: postman-mockaroo-types-api
- collection_type: open
  name: Mockaroo Datasets API
  slug: open-mockaroo-datasets-api
- collection_type: open
  name: Mockaroo Datasets Downloads API
  slug: open-mockaroo-downloads-api
- collection_type: open
  name: Mockaroo Datasets Generate API
  slug: open-mockaroo-generate-api
- collection_type: open
  name: Mockaroo Datasets Types API
  slug: open-mockaroo-types-api
- collection_type: open
  name: Mockaroo API
  slug: open-mockaroo
common:
- group: other
  href: https://artifacts.apis.io/mockaroo/capabilities/mockaroo-capability-edges.yml
  title: Mockaroo Business Capability Map
  type: CapabilityMap
  url: capabilities/mockaroo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mockaroo/mockaroo-node/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mockaroo/mockaroo-node/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/mockaroo/mockaroo-node/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mockaroo/overview
- group: agent
  href: https://artifacts.apis.io/mockaroo/agentic-access/mockaroo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mockaroo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mockaroo/security/mockaroo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mockaroo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mockaroo/authentication/mockaroo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mockaroo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mockaroo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mockaroo.com/docs
- group: start
  title: ''
  type: Signup
  url: https://www.mockaroo.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.mockaroo.com/users/sign_in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mockaroo.com/pricing
- group: commercial
  href: https://artifacts.apis.io/mockaroo/plans/mockaroo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mockaroo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mockaroo/rate-limits/mockaroo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mockaroo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mockaroo/finops/mockaroo-finops.yml
  title: ''
  type: FinOps
  url: finops/mockaroo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mockaroo.com/blog
- group: other
  title: ''
  type: X
  url: https://x.com/mockaroodev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mockaroo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mockaroo.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.mockaroo.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mockaroo
- group: build
  title: mockaroo-node
  type: GitHubRepository
  url: https://github.com/mockaroo/mockaroo-node
- group: build
  title: mockaroo-enterprise
  type: GitHubRepository
  url: https://github.com/mockaroo/mockaroo-enterprise
- group: build
  title: mockaroo-node (Official Node.js client)
  type: SDKs
  url: https://github.com/mockaroo/mockaroo-node
- group: build
  title: NMockaroo (C#)
  type: SDKs
  url: https://github.com/amogram/NMockaroo
- group: build
  title: Mockaroo.NET (C#)
  type: SDKs
  url: https://github.com/Ackara/Mockaroo.NET
- group: build
  title: mockaroo-python (Python)
  type: SDKs
  url: https://github.com/Scarvy/mockaroo-python
- group: build
  title: mockaRoo (R)
  type: SDKs
  url: https://github.com/lockedata/mockaRoo
- group: build
  title: mockaroo.api (Java)
  type: SDKs
  url: https://github.com/djhvscf/mockaroo.api
- group: build
  title: mockaroo-connector (MuleSoft)
  type: SDKs
  url: https://github.com/djuang1/mockaroo-connector
- group: design
  href: https://artifacts.apis.io/mockaroo/rules/mockaroo-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mockaroo-rules.yml
- group: design
  href: https://artifacts.apis.io/mockaroo/vocabulary/mockaroo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mockaroo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mockaroo/json-ld/mockaroo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mockaroo-context.jsonld
created: '2026-06-13'
description: Mockaroo is a realistic mock data generator and API mocking service used by developers and QA teams to produce JSON, CSV, TXT, custom-delimited, SQL, and XML test data. The platform combines a schema designer, 150+ built-in field types (Name, Internet, Address, Business, Date, Currency, Geographic, Phone, Health, Technology, and more), named datasets used as lookup sources, hosted mock APIs, formulas, projects, AI-assisted field generation, de-identification, and a REST API for programmatic generation. Mockaroo ships in four tiers (Free, Silver, Gold, Enterprise), with the Enterprise tier available as a Docker image for self-hosted, unlimited generation.
examples:
- key_count: 2
  name: Mockaroo Cancel Download Example
  slug: mockaroo-cancel-download-example
- key_count: 4
  name: Mockaroo Dataset Example
  slug: mockaroo-dataset-example
- key_count: 2
  name: Mockaroo Delete Dataset Example
  slug: mockaroo-delete-dataset-example
- key_count: 5
  name: Mockaroo Download Example
  slug: mockaroo-download-example
- key_count: 4
  name: Mockaroo Field Type Example
  slug: mockaroo-field-type-example
- key_count: 2
  name: Mockaroo Generate Csv Example
  slug: mockaroo-generate-csv-example
- key_count: 2
  name: Mockaroo Generate Custom Example
  slug: mockaroo-generate-custom-example
- key_count: 2
  name: Mockaroo Generate Json Example
  slug: mockaroo-generate-json-example
- key_count: 2
  name: Mockaroo Generate Sql Example
  slug: mockaroo-generate-sql-example
- key_count: 2
  name: Mockaroo Generate Txt Example
  slug: mockaroo-generate-txt-example
- key_count: 2
  name: Mockaroo Generate Xml Example
  slug: mockaroo-generate-xml-example
- key_count: 2
  name: Mockaroo Get Download Example
  slug: mockaroo-get-download-example
- key_count: 2
  name: Mockaroo List Types Example
  slug: mockaroo-list-types-example
- key_count: 2
  name: Mockaroo Upload Dataset Example
  slug: mockaroo-upload-dataset-example
features:
- description: Generate realistic test records using more than 150 built-in field types spanning names, addresses, business, internet, dates, currency, geography, phone, health, and technology categories.
  name: Realistic Mock Data Generation
- description: Export generated data as JSON, CSV, tab-separated TXT, custom delimiter, SQL INSERT statements, or XML.
  name: Multiple Output Formats
- description: Design, save, and reuse schemas in the web UI, then call them by name from the REST API.
  name: Schema Designer
- description: Upload CSV or plain-text datasets and use them as lookup sources in schemas via the Dataset Column field type.
  name: Datasets As Lookup Sources
- description: Host mock REST endpoints that return generated records on demand, including configurable error conditions.
  name: Mock APIs
- description: Submit large generation requests asynchronously and poll /api/downloads/{id} for status, progress, and the final download URL.
  name: Background Generation
- description: Transform generated values with reusable Mockaroo formula expressions and custom functions.
  name: Formulas And Custom Functions
- description: Generate field definitions and custom types using AI assistance in the schema editor.
  name: AI Field Generation
- description: Anonymize sensitive datasets via Mockaroo's de-identification tooling.
  name: De-identification
- description: Run Mockaroo as a self-hosted Docker container inside a private cloud or datacenter for unlimited, organization-wide generation.
  name: Enterprise Docker Deployment
finops:
- has_sources: true
  method: derived
  name: Mockaroo Finops
  primary_unit: subscription
  service_category: ''
  slug: mockaroo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mockaroo.png
integrations:
- description: Official mockaroo-node Promise-based client for the Generate API.
  name: Node.js
- description: Community NMockaroo and Mockaroo.NET libraries.
  name: .NET / C#
- description: Community mockaroo-python wrapper.
  name: Python
- description: Community mockaRoo package for the Generate API.
  name: R
- description: Community mockaroo.api Java client.
  name: Java
- description: Community MuleSoft connector for invoking Mockaroo schemas.
  name: MuleSoft
- description: testdata sfdx plugin generates Salesforce test data via Mockaroo schemas.
  name: Salesforce CLI
- description: mockaroo2kafka scripts feed generated records into Kafka topics for streaming tests.
  name: Kafka
- description: Community mockaroo-mcp MCP server exposes Mockaroo's generate surface to LLM agents.
  name: MCP
- description: Mockaroo Enterprise is distributed as a Docker image for self-hosted deployment.
  name: Docker
json_schemas:
- name: Mockaroo Dataset
  property_count: 4
  slug: mockaroo-dataset
- name: Mockaroo Background Download
  property_count: 6
  slug: mockaroo-download
- name: Mockaroo Field Spec
  property_count: 4
  slug: mockaroo-field-spec
- name: Mockaroo Field Type
  property_count: 4
  slug: mockaroo-field-type
json_structures:
- name: Mockaroo Dataset Structure
  property_count: 4
  slug: mockaroo-dataset-structure
- name: Mockaroo Download Structure
  property_count: 6
  slug: mockaroo-download-structure
- name: Mockaroo Field Spec Structure
  property_count: 4
  slug: mockaroo-field-spec-structure
- name: Mockaroo Field Type Structure
  property_count: 4
  slug: mockaroo-field-type-structure
jsonld:
- class_count: 16
  name: Mockaroo Context
  property_count: 6
  slug: mockaroo-context
layout: provider
modified: '2026-06-13'
name: Mockaroo
nav: Providers
network: true
overview: 'Mockaroo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Datasets API, Downloads API, Generate API, and 1 more. Tagged areas include Test Data, Mock Data, API Mocking, Data Generation, and Developer Tools.


  The Mockaroo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mockaroo''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Mockaroo Plans Pricing
  plan_count: 4
  slug: mockaroo-plans-pricing
- name: Mockaroo Price Estimates
  plan_count: 0
  slug: mockaroo-price-estimates
random_paper: 19
rate_limits:
- limit_count: 9
  name: Mockaroo Rate Limits
  slug: mockaroo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mockaroo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mockaroo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Mockaroo API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 3
  slug: mockaroo-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -2.66
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 72.2
    developer_ergonomics: 50.0
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mockaroo/mockaroo-2026-06-20T185637.png
security:
- kind: authentication
  name: Mockaroo Authentication
  slug: mockaroo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mockaroo Domain Security
  slug: mockaroo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mockaroo
solutions:
- description: 1,000 records per file, 200 API requests per day.
  name: Free
- description: $60/year. 100,000 records per file, 1,000,000 records per day.
  name: Silver
- description: $500/year. 10,000,000 records per file, 10,000,000 records per day.
  name: Gold
- description: $7,500/year. Self-hosted Docker, unlimited generation, organization-wide access.
  name: Enterprise
tags:
- Test Data
- Mock Data
- API Mocking
- Data Generation
- Developer Tools
- QA Testing
- Realistic Data
- Schema
- Datasets
- Public APIs
use_cases:
- description: Power UI prototypes with realistic request/response data so design reviews surface real edge cases (long names, Unicode, blanks).
  name: UI Prototyping
- description: Generate millions of realistic records to populate staging databases for load and performance testing.
  name: Load And Performance Testing
- description: Produce repeatable, schema-driven test data for automated test suites and continuous integration pipelines.
  name: QA Test Data
- description: Stand up demo environments with believable customer data without touching production.
  name: Demo And Sales Environments
- description: Replace sensitive production data with statistically similar but synthetic records for safe sharing.
  name: Data Anonymization
- description: Front-end and integration teams hit Mockaroo-hosted mock APIs while back-end services are still under construction.
  name: API Mocking
website: https://www.mockaroo.com
---
