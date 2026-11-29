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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Amazon Supply Chain Agentic Access
  operation_count: 32
  slug: amazon-supply-chain-agentic-access
  summary_line: 32 operations · 17 acting
api_count: 8
apis:
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Bill of Materials API from Amazon Supply Chain — 2 operation(s) for bill of materials.
  name: Amazon Supply Chain Bill of Materials API
  slug: amazon-supply-chain-bill-of-materials-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Data Integration Events API from Amazon Supply Chain — 1 operation(s) for data integration events.
  name: Amazon Supply Chain Data Integration Events API
  slug: amazon-supply-chain-data-integration-events-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Data Integration Flows API from Amazon Supply Chain — 2 operation(s) for data integration flows.
  name: Amazon Supply Chain Data Integration Flows API
  slug: amazon-supply-chain-data-integration-flows-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Instances API from Amazon Supply Chain — 2 operation(s) for instances.
  name: Amazon Supply Chain Instances API
  slug: amazon-supply-chain-instances-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Supply Chain — 1 operation(s) for tags.
  name: Amazon Supply Chain Tags API
  slug: amazon-supply-chain-tags-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Datalake API from Amazon Supply Chain — 3 operation(s) for datalake.
  name: Amazon Supply Chain Datalake API
  slug: amazon-supply-chain-datalake-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Supply Chain Namespaces API from Amazon Supply Chain — 1 operation(s) for supply chain namespaces.
  name: Amazon Supply Chain Supply Chain Namespaces API
  slug: amazon-supply-chain-namespaces-api
- baseURL: https://scn.amazonaws.com
  baseurl_source: declared
  description: The Supply Chain Operations API from Amazon Supply Chain — 2 operation(s) for supply chain operations.
  name: Amazon Supply Chain Supply Chain Operations API
  slug: amazon-supply-chain-operations-api
artifact_total: 103
collections:
- collection_type: postman
  name: AWS Supply Chain Bill of Materials API
  slug: postman-amazon-supply-chain-bill-of-materials-api
- collection_type: postman
  name: AWS Supply Chain Bill of Materials Data Integration Events API
  slug: postman-amazon-supply-chain-data-integration-events-api
- collection_type: postman
  name: AWS Supply Chain Bill of Materials Data Integration Flows API
  slug: postman-amazon-supply-chain-data-integration-flows-api
- collection_type: postman
  name: AWS Supply Chain Bill of Materials Data Lake API
  slug: postman-amazon-supply-chain-data-lake-api
- collection_type: postman
  name: AWS Supply Chain Bill of Materials Instances API
  slug: postman-amazon-supply-chain-instances-api
- collection_type: postman
  name: AWS Supply Chain Bill of Materials Tags API
  slug: postman-amazon-supply-chain-tags-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials API
  slug: open-amazon-supply-chain-bill-of-materials-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials Data Integration Events API
  slug: open-amazon-supply-chain-data-integration-events-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials Data Integration Flows API
  slug: open-amazon-supply-chain-data-integration-flows-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials Data Lake API
  slug: open-amazon-supply-chain-data-lake-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials Instances API
  slug: open-amazon-supply-chain-instances-api
- collection_type: open
  name: AWS Supply Chain Bill of Materials Tags API
  slug: open-amazon-supply-chain-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/rules/amazon-supply-chain-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-supply-chain-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/rules/amazon-supply-chain-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-supply-chain-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/rules/amazon-supply-chain-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-supply-chain-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/json-ld/amazon-supply-chain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-supply-chain-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/vocabulary/amazon-supply-chain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-supply-chain-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/data-model/amazon-supply-chain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-supply-chain-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/errors/amazon-supply-chain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-supply-chain-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/conformance/amazon-supply-chain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-supply-chain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-supply-chain/llms/amazon-supply-chain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-supply-chain-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-supply-chain/well-known/amazon-supply-chain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-supply-chain-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-supply-chain/well-known/amazon-supply-chain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-supply-chain-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-supply-chain/hosts/amazon-supply-chain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-supply-chain-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-supply-chain/vendors/amazon-supply-chain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-supply-chain-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-supply-chain/packages/amazon-supply-chain-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-supply-chain-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-supply-chain/packages/amazon-supply-chain-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-supply-chain-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/products/connect/decisions/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-supply-chain/plans/amazon-supply-chain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-supply-chain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-supply-chain/rate-limits/amazon-supply-chain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-supply-chain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-supply-chain/finops/amazon-supply-chain-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-supply-chain-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/products/connect/decisions/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-supply-chain/overview
- group: agent
  href: https://artifacts.apis.io/amazon-supply-chain/agentic-access/amazon-supply-chain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-supply-chain-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-supply-chain/security/amazon-supply-chain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-supply-chain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-supply-chain/security/amazon-supply-chain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-supply-chain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-supply-chain/security/amazon-supply-chain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-supply-chain-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-supply-chain/authentication/amazon-supply-chain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-supply-chain-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/aws-supply-chain/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/scn/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/rules/amazon-supply-chain-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-supply-chain-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-supply-chain/vocabulary/amazon-supply-chain-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-supply-chain-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-supply-chain/terms/amazon-supply-chain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-supply-chain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-supply-chain/privacy/amazon-supply-chain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-supply-chain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-supply-chain/eligibility/amazon-supply-chain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-supply-chain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-supply-chain/ai-preferences/amazon-supply-chain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-supply-chain-ai-preferences.yml
created: '2026-03-16'
description: AWS Supply Chain is a cloud-based application that works with your existing enterprise resource planning (ERP) and supply chain management systems to help you manage supply chain risks. It provides ML-powered insights and recommended actions to help mitigate supply chain disruptions.
examples:
- key_count: 5
  name: Amazon Supply Chain Bill Of Materials Import Job Example
  slug: amazon-supply-chain-bill-of-materials-import-job-example
- key_count: 6
  name: Amazon Supply Chain Data Integration Event Example
  slug: amazon-supply-chain-data-integration-event-example
- key_count: 7
  name: Amazon Supply Chain Data Integration Flow Example
  slug: amazon-supply-chain-data-integration-flow-example
- key_count: 8
  name: Amazon Supply Chain Data Lake Dataset Example
  slug: amazon-supply-chain-data-lake-dataset-example
- key_count: 5
  name: Amazon Supply Chain Data Lake Namespace Example
  slug: amazon-supply-chain-data-lake-namespace-example
- key_count: 8
  name: Amazon Supply Chain Instance Example
  slug: amazon-supply-chain-instance-example
features:
- description: Machine learning models provide risk visibility and recommended actions for supply chain disruptions.
  name: ML-Powered Insights
- description: Connects with existing ERP and supply chain management systems via data integration flows.
  name: ERP Integration
- description: Centralized data lake for supply chain data with namespace and dataset management.
  name: Data Lake
- description: Import bill of materials data from S3 for inventory and component tracking.
  name: Bill of Materials Import
- description: Event-driven data ingestion for real-time supply chain data updates.
  name: Data Integration Events
- description: Create and manage multiple supply chain instances for different business units.
  name: Multi-instance
finops:
- has_sources: false
  method: generated
  name: Amazon Supply Chain Finops
  primary_unit: request
  service_category: API
  slug: amazon-supply-chain-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-supply-chain.png
json_schemas:
- name: BillOfMaterialsImportJob
  property_count: 5
  slug: amazon-supply-chain-bill-of-materials-import-job
- name: CreateBillOfMaterialsImportJobRequest
  property_count: 3
  slug: amazon-supply-chain-create-bill-of-materials-import-job-request
- name: CreateBillOfMaterialsImportJobResponse
  property_count: 1
  slug: amazon-supply-chain-create-bill-of-materials-import-job-response
- name: CreateDataIntegrationFlowRequest
  property_count: 6
  slug: amazon-supply-chain-create-data-integration-flow-request
- name: CreateDataIntegrationFlowResponse
  property_count: 2
  slug: amazon-supply-chain-create-data-integration-flow-response
- name: CreateDataLakeDatasetRequest
  property_count: 7
  slug: amazon-supply-chain-create-data-lake-dataset-request
- name: CreateDataLakeNamespaceRequest
  property_count: 4
  slug: amazon-supply-chain-create-data-lake-namespace-request
- name: CreateInstanceRequest
  property_count: 6
  slug: amazon-supply-chain-create-instance-request
- name: DataIntegrationEvent
  property_count: 6
  slug: amazon-supply-chain-data-integration-event
- name: DataIntegrationFlow
  property_count: 7
  slug: amazon-supply-chain-data-integration-flow
- name: DataLakeDataset
  property_count: 8
  slug: amazon-supply-chain-data-lake-dataset
- name: DataLakeNamespace
  property_count: 5
  slug: amazon-supply-chain-data-lake-namespace
- name: DeleteDataIntegrationFlowRequest
  property_count: 2
  slug: amazon-supply-chain-delete-data-integration-flow-request
- name: DeleteDataLakeDatasetRequest
  property_count: 3
  slug: amazon-supply-chain-delete-data-lake-dataset-request
- name: DeleteDataLakeNamespaceRequest
  property_count: 2
  slug: amazon-supply-chain-delete-data-lake-namespace-request
- name: DeleteInstanceRequest
  property_count: 1
  slug: amazon-supply-chain-delete-instance-request
- name: GetBillOfMaterialsImportJobRequest
  property_count: 2
  slug: amazon-supply-chain-get-bill-of-materials-import-job-request
- name: GetBillOfMaterialsImportJobResponse
  property_count: 1
  slug: amazon-supply-chain-get-bill-of-materials-import-job-response
- name: GetDataIntegrationEventRequest
  property_count: 2
  slug: amazon-supply-chain-get-data-integration-event-request
- name: GetDataIntegrationEventResponse
  property_count: 1
  slug: amazon-supply-chain-get-data-integration-event-response
- name: GetDataIntegrationFlowExecutionRequest
  property_count: 3
  slug: amazon-supply-chain-get-data-integration-flow-execution-request
- name: GetDataIntegrationFlowExecutionResponse
  property_count: 1
  slug: amazon-supply-chain-get-data-integration-flow-execution-response
- name: GetDataLakeDatasetRequest
  property_count: 3
  slug: amazon-supply-chain-get-data-lake-dataset-request
- name: GetDataLakeNamespaceRequest
  property_count: 2
  slug: amazon-supply-chain-get-data-lake-namespace-request
- name: GetInstanceRequest
  property_count: 1
  slug: amazon-supply-chain-get-instance-request
- name: Instance
  property_count: 8
  slug: amazon-supply-chain-instance
- name: ListDataIntegrationEventsRequest
  property_count: 4
  slug: amazon-supply-chain-list-data-integration-events-request
- name: ListDataIntegrationEventsResponse
  property_count: 2
  slug: amazon-supply-chain-list-data-integration-events-response
- name: ListDataIntegrationFlowExecutionsRequest
  property_count: 4
  slug: amazon-supply-chain-list-data-integration-flow-executions-request
- name: ListDataIntegrationFlowExecutionsResponse
  property_count: 2
  slug: amazon-supply-chain-list-data-integration-flow-executions-response
- name: ListDataIntegrationFlowsRequest
  property_count: 3
  slug: amazon-supply-chain-list-data-integration-flows-request
- name: ListDataIntegrationFlowsResponse
  property_count: 2
  slug: amazon-supply-chain-list-data-integration-flows-response
- name: ListDataLakeDatasetsRequest
  property_count: 4
  slug: amazon-supply-chain-list-data-lake-datasets-request
- name: ListDataLakeNamespacesRequest
  property_count: 3
  slug: amazon-supply-chain-list-data-lake-namespaces-request
- name: ListDataLakeNamespacesResponse
  property_count: 2
  slug: amazon-supply-chain-list-data-lake-namespaces-response
- name: ListInstancesRequest
  property_count: 4
  slug: amazon-supply-chain-list-instances-request
- name: ListInstancesResponse
  property_count: 2
  slug: amazon-supply-chain-list-instances-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-supply-chain-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-supply-chain-list-tags-for-resource-response
- name: SendDataIntegrationEventRequest
  property_count: 7
  slug: amazon-supply-chain-send-data-integration-event-request
- name: SendDataIntegrationEventResponse
  property_count: 1
  slug: amazon-supply-chain-send-data-integration-event-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-supply-chain-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-supply-chain-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-supply-chain-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-supply-chain-untag-resource-response
- name: UpdateDataIntegrationFlowRequest
  property_count: 5
  slug: amazon-supply-chain-update-data-integration-flow-request
- name: UpdateDataLakeDatasetRequest
  property_count: 4
  slug: amazon-supply-chain-update-data-lake-dataset-request
- name: UpdateDataLakeNamespaceRequest
  property_count: 3
  slug: amazon-supply-chain-update-data-lake-namespace-request
- name: UpdateInstanceRequest
  property_count: 3
  slug: amazon-supply-chain-update-instance-request
json_structures:
- name: Amazon Supply Chain Bill Of Materials Import Job Structure
  property_count: 5
  slug: amazon-supply-chain-bill-of-materials-import-job-structure
- name: Amazon Supply Chain Data Integration Event Structure
  property_count: 6
  slug: amazon-supply-chain-data-integration-event-structure
- name: Amazon Supply Chain Data Integration Flow Structure
  property_count: 7
  slug: amazon-supply-chain-data-integration-flow-structure
- name: Amazon Supply Chain Data Lake Dataset Structure
  property_count: 8
  slug: amazon-supply-chain-data-lake-dataset-structure
- name: Amazon Supply Chain Data Lake Namespace Structure
  property_count: 5
  slug: amazon-supply-chain-data-lake-namespace-structure
- name: Amazon Supply Chain Instance Structure
  property_count: 8
  slug: amazon-supply-chain-instance-structure
jsonld:
- class_count: 8
  name: Amazon Supply Chain Context
  property_count: 23
  slug: amazon-supply-chain-context
layout: provider
modified: '2026-09-16'
name: Amazon Supply Chain
nav: Providers
network: true
overview: 'Amazon Supply Chain is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Bill of Materials API, Data Integration Events API, Data Integration Flows API, and 5 more. Tagged areas include Amazon Web Services, ERP Integration, Logistics, Machine Learning, and Supply Chain.


  The Amazon Supply Chain catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Supply Chain''s developer surface includes pricing, getting-started guide, authentication, documentation, support, developer console, signup flow, and 40 more developer resources.'
plans:
- name: Amazon Supply Chain Plans Pricing
  plan_count: 3
  slug: amazon-supply-chain-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Amazon Supply Chain Rate Limits
  slug: amazon-supply-chain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Supply Chain — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-supply-chain-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Supply Chain API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: amazon-supply-chain-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Supply Chain API Rules
  rule_count: 24
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 10
  slug: amazon-supply-chain-spectral-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 82.3
    developer_ergonomics: 51.2
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-supply-chain/amazon-supply-chain-2026-06-20T171834.png
security:
- kind: authentication
  name: Amazon Supply Chain Authentication
  slug: amazon-supply-chain-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Supply Chain Domain Security
  slug: amazon-supply-chain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Supply Chain Vulnerability Disclosure
  slug: amazon-supply-chain-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Supply Chain Trust Center
  slug: amazon-supply-chain-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-supply-chain
tags:
- Amazon Web Services
- ERP Integration
- Logistics
- Machine Learning
- Supply Chain
use_cases:
- description: Identify and mitigate supply chain disruptions with ML-powered risk insights.
  name: Supply Chain Risk Management
- description: Unified view of inventory across suppliers, warehouses, and distribution centers.
  name: Inventory Visibility
- description: Integrate ERP data with AWS Supply Chain for unified supply chain visibility.
  name: ERP Data Integration
- description: Use ML models to forecast demand and optimize inventory levels.
  name: Demand Forecasting
website: https://aws.amazon.com/products/connect/decisions/
---
