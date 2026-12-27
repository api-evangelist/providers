---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Amazon Resource Explorer Agentic Access
  operation_count: 32
  slug: amazon-resource-explorer-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 6
apis:
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Index API from Amazon Resource Explorer — 4 operation(s) for index.
  name: Amazon Resource Explorer Index API
  phrasing_intents:
  - id: GetIndex
    intent: Get the Resource Explorer index in a region
    question: Is Resource Explorer turned on in this region, and when was its index created?
  - id: CreateIndex
    intent: Turn on Resource Explorer in a region
    question: How do I turn on Resource Explorer in a region so it starts discovering resources?
  - id: DeleteIndex
    intent: Delete a Resource Explorer index
    question: How do I turn off Resource Explorer in a region by deleting its index?
  - id: ListIndexes
    intent: List Resource Explorer indexes across regions
    question: Which regions have Resource Explorer indexes collecting resource data?
  phrasing_ops: 4
  slug: amazon-resource-explorer-index-api
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Resources API from Amazon Resource Explorer — 1 operation(s) for resources.
  name: Amazon Resource Explorer Resources API
  phrasing_intents:
  - id: ListSupportedResourceTypes
    intent: List resource types Resource Explorer supports
    question: Which AWS resource types does Resource Explorer support?
  phrasing_ops: 1
  slug: amazon-resource-explorer-resources-api
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Search API from Amazon Resource Explorer — 1 operation(s) for search.
  name: Amazon Resource Explorer Search API
  phrasing_intents:
  - id: Search
    intent: Search resources across views
    question: How do I find resources matching a keyword across my views?
  phrasing_ops: 1
  slug: amazon-resource-explorer-search-api
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Resource Explorer — 3 operation(s) for tags.
  name: Amazon Resource Explorer Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Resource Explorer resource
    question: What tags are attached to a Resource Explorer view or index?
  - id: TagResource
    intent: Tag a Resource Explorer resource
    question: How do I add tags to a Resource Explorer view or index?
  - id: UntagResource
    intent: Remove tags from a Resource Explorer resource
    question: How do I remove tags from a Resource Explorer view or index?
  phrasing_ops: 3
  slug: amazon-resource-explorer-tags-api
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Views API from Amazon Resource Explorer — 5 operation(s) for views.
  name: Amazon Resource Explorer Views API
  phrasing_intents:
  - id: BatchGetView
    intent: Get several views at once
    question: How do I fetch details for a batch of views by their ARNs?
  - id: CreateView
    intent: Create a search view
    question: How do I create a view that filters resources for searching?
  - id: GetView
    intent: Get a view's details
    question: What filters and scope does a particular view have?
  - id: DeleteView
    intent: Delete a view
    question: How do I delete a view I no longer use?
  - id: ListViews
    intent: List views in the region
    question: Which views exist in my current region?
  phrasing_ops: 5
  slug: amazon-resource-explorer-views-api
- baseURL: https://resource-explorer-2.amazonaws.com
  baseurl_source: declared
  description: The Resource Explorer Operations API from Amazon Resource Explorer — 18 operation(s) for resource explorer operations.
  name: Amazon Resource Explorer Resource Explorer Operations API
  phrasing_intents:
  - id: CreateResourceExplorerSetup
    intent: Set up Resource Explorer across Regions
    question: How do I set up Resource Explorer indexes and views in several Regions at once?
  - id: DeleteResourceExplorerSetup
    intent: Delete Resource Explorer setup
    question: How do I remove Resource Explorer indexes and views from some Regions?
  - id: DisassociateDefaultView
    intent: Remove the default view in a Region
    question: What happens to searches in a Region if it has no default view?
  - id: GetAccountLevelServiceConfiguration
    intent: Check Resource Explorer access and role
    question: Is my account's Resource Explorer service access enabled?
  - id: GetDefaultView
    intent: Get the default view in a Region
    question: Which view is the default in the Region I'm calling Resource Explorer from?
  - id: GetManagedView
    intent: Get a managed view's details
    question: What are the properties of a managed Resource Explorer view?
  - id: GetResourceExplorerSetup
    intent: Get the progress of a Resource Explorer setup task
    question: How do I check whether my Resource Explorer configuration was created or deleted across Regions?
  - id: GetServiceIndex
    intent: Get the index in the current Region
    question: Which Resource Explorer index exists in the Region I'm calling from?
  phrasing_ops: 18
  slug: amazon-resource-explorer-operations-api
artifact_total: 77
collections:
- collection_type: postman
  name: Amazon Resource Explorer Index API
  slug: postman-amazon-resource-explorer-index-api
- collection_type: postman
  name: Amazon Resource Explorer Index Resources API
  slug: postman-amazon-resource-explorer-resources-api
- collection_type: postman
  name: Amazon Resource Explorer Index Search API
  slug: postman-amazon-resource-explorer-search-api
- collection_type: postman
  name: Amazon Resource Explorer Index Tags API
  slug: postman-amazon-resource-explorer-tags-api
- collection_type: postman
  name: Amazon Resource Explorer Index Views API
  slug: postman-amazon-resource-explorer-views-api
- collection_type: open
  name: Amazon Resource Explorer Index API
  slug: open-amazon-resource-explorer-index-api
- collection_type: open
  name: Amazon Resource Explorer Index Resources API
  slug: open-amazon-resource-explorer-resources-api
- collection_type: open
  name: Amazon Resource Explorer Index Search API
  slug: open-amazon-resource-explorer-search-api
- collection_type: open
  name: Amazon Resource Explorer Index Tags API
  slug: open-amazon-resource-explorer-tags-api
- collection_type: open
  name: Amazon Resource Explorer Index Views API
  slug: open-amazon-resource-explorer-views-api
- collection_type: open
  name: Amazon Resource Explorer API
  slug: open-amazon-resource-explorer
common:
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/capabilities/amazon-resource-explorer-capability-edges.yml
  title: Amazon Resource Explorer Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-resource-explorer-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/rules/amazon-resource-explorer-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-resource-explorer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/rules/amazon-resource-explorer-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-resource-explorer-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/rules/amazon-resource-explorer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-resource-explorer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/vocabulary/amazon-resource-explorer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-resource-explorer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/data-model/amazon-resource-explorer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-resource-explorer-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/cli/amazon-resource-explorer-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-resource-explorer-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-resource-explorer/changelog/amazon-resource-explorer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-resource-explorer-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/conventions/amazon-resource-explorer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-resource-explorer-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/conventions/amazon-resource-explorer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-resource-explorer-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/lifecycle/amazon-resource-explorer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-resource-explorer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/errors/amazon-resource-explorer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-resource-explorer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/conformance/amazon-resource-explorer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-resource-explorer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-resource-explorer/llms/amazon-resource-explorer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-resource-explorer-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-resource-explorer/well-known/amazon-resource-explorer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-resource-explorer-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-resource-explorer/well-known/amazon-resource-explorer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-resource-explorer-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/hosts/amazon-resource-explorer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-resource-explorer-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/vendors/amazon-resource-explorer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-resource-explorer-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/packages/amazon-resource-explorer-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-resource-explorer-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/packages/amazon-resource-explorer-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-resource-explorer-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-resource-explorer/plans/amazon-resource-explorer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-resource-explorer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-resource-explorer/rate-limits/amazon-resource-explorer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-resource-explorer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-resource-explorer/finops/amazon-resource-explorer-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-resource-explorer-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/resourceexplorer/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-resource-explorer/overview
- group: agent
  href: https://artifacts.apis.io/amazon-resource-explorer/agentic-access/amazon-resource-explorer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-resource-explorer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resource-explorer/security/amazon-resource-explorer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-resource-explorer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resource-explorer/security/amazon-resource-explorer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-resource-explorer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resource-explorer/security/amazon-resource-explorer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-resource-explorer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resource-explorer/authentication/amazon-resource-explorer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-resource-explorer-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/resourceexplorer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/resource-explorer/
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
  type: Portal
  url: https://console.aws.amazon.com/resource-explorer/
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
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/resource-explorer/latest/apireference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/resource-explorer/latest/userguide/getting-started.html
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-openapi-index-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-openapi-index-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-openapi-resource-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-openapi-resource-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-openapi-search-request-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-openapi-search-request-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-openapi-search-response-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-openapi-search-response-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-ld/amazon-resource-explorer-openapi-view-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resource-explorer-openapi-view-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/json-schema/amazon-resource-explorer-openapi-index-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-resource-explorer-openapi-index-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/json-schema/amazon-resource-explorer-openapi-resource-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-resource-explorer-openapi-resource-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/json-schema/amazon-resource-explorer-openapi-search-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-resource-explorer-openapi-search-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/json-schema/amazon-resource-explorer-openapi-search-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-resource-explorer-openapi-search-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/json-schema/amazon-resource-explorer-openapi-view-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-resource-explorer-openapi-view-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-structure/amazon-resource-explorer-openapi-index-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-resource-explorer-openapi-index-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-structure/amazon-resource-explorer-openapi-resource-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-resource-explorer-openapi-resource-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-structure/amazon-resource-explorer-openapi-search-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-resource-explorer-openapi-search-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-structure/amazon-resource-explorer-openapi-search-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-resource-explorer-openapi-search-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/json-structure/amazon-resource-explorer-openapi-view-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-resource-explorer-openapi-view-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/examples/amazon-resource-explorer-openapi-index-example.json
  title: ''
  type: Examples
  url: examples/amazon-resource-explorer-openapi-index-example.json
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/examples/amazon-resource-explorer-openapi-resource-example.json
  title: ''
  type: Examples
  url: examples/amazon-resource-explorer-openapi-resource-example.json
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/examples/amazon-resource-explorer-openapi-search-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-resource-explorer-openapi-search-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/examples/amazon-resource-explorer-openapi-search-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-resource-explorer-openapi-search-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-resource-explorer/examples/amazon-resource-explorer-openapi-view-example.json
  title: ''
  type: Examples
  url: examples/amazon-resource-explorer-openapi-view-example.json
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/rules/amazon-resource-explorer-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-resource-explorer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-resource-explorer/vocabulary/amazon-resource-explorer-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-resource-explorer-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/openapi/_superseded/amazon-resource-explorer-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-resource-explorer-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-resource-explorer/terms/amazon-resource-explorer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-resource-explorer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/privacy/amazon-resource-explorer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-resource-explorer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/compliance/amazon-resource-explorer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-resource-explorer-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-resource-explorer/eligibility/amazon-resource-explorer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-resource-explorer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-resource-explorer/ai-preferences/amazon-resource-explorer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-resource-explorer-ai-preferences.yml
created: '2026-03-16'
description: AWS Resource Explorer is a resource search and discovery service. With Resource Explorer, you can explore your resources across AWS Regions using an internet search-like experience. It provides a unified view of your AWS resources and helps you understand your resource inventory.
examples:
- key_count: 3
  name: Amazon Resource Explorer Openapi Index Example
  slug: amazon-resource-explorer-openapi-index-example
- key_count: 6
  name: Amazon Resource Explorer Openapi Resource Example
  slug: amazon-resource-explorer-openapi-resource-example
- key_count: 4
  name: Amazon Resource Explorer Openapi Search Request Example
  slug: amazon-resource-explorer-openapi-search-request-example
- key_count: 4
  name: Amazon Resource Explorer Openapi Search Response Example
  slug: amazon-resource-explorer-openapi-search-response-example
- key_count: 3
  name: Amazon Resource Explorer Openapi View Example
  slug: amazon-resource-explorer-openapi-view-example
finops:
- has_sources: true
  method: derived
  name: Amazon Resource Explorer Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-resource-explorer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-resource-explorer.png
json_schemas:
- name: BatchGetViewInput
  property_count: 1
  slug: amazon-resource-explorer-batch-get-view-input
- name: BatchGetViewOutput
  property_count: 2
  slug: amazon-resource-explorer-batch-get-view-output
- name: CreateIndexInput
  property_count: 2
  slug: amazon-resource-explorer-create-index-input
- name: CreateIndexOutput
  property_count: 3
  slug: amazon-resource-explorer-create-index-output
- name: CreateResourceExplorerSetupInput
  property_count: 3
  slug: amazon-resource-explorer-create-resource-explorer-setup-input
- name: CreateViewInput
  property_count: 6
  slug: amazon-resource-explorer-create-view-input
- name: DeleteIndexOutput
  property_count: 3
  slug: amazon-resource-explorer-delete-index-output
- name: GetIndexOutput
  property_count: 8
  slug: amazon-resource-explorer-get-index-output
- name: GetViewOutput
  property_count: 2
  slug: amazon-resource-explorer-get-view-output
- name: ListIndexesForMembersInput
  property_count: 3
  slug: amazon-resource-explorer-list-indexes-for-members-input
- name: ListIndexesInput
  property_count: 4
  slug: amazon-resource-explorer-list-indexes-input
- name: ListIndexesOutput
  property_count: 2
  slug: amazon-resource-explorer-list-indexes-output
- name: ListManagedViewsInput
  property_count: 3
  slug: amazon-resource-explorer-list-managed-views-input
- name: ListResourcesInput
  property_count: 4
  slug: amazon-resource-explorer-list-resources-input
- name: ListStreamingAccessForServicesInput
  property_count: 2
  slug: amazon-resource-explorer-list-streaming-access-for-services-input
- name: ListStreamingAccessForServicesOutput
  property_count: 2
  slug: amazon-resource-explorer-list-streaming-access-for-services-output
- name: ListSupportedResourceTypesInput
  property_count: 2
  slug: amazon-resource-explorer-list-supported-resource-types-input
- name: ListSupportedResourceTypesOutput
  property_count: 2
  slug: amazon-resource-explorer-list-supported-resource-types-output
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-resource-explorer-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-resource-explorer-list-tags-for-resource-output
- name: ListViewsInput
  property_count: 2
  slug: amazon-resource-explorer-list-views-input
- name: ListViewsOutput
  property_count: 2
  slug: amazon-resource-explorer-list-views-output
- name: Index
  property_count: 3
  slug: amazon-resource-explorer-openapi-index
- name: Resource
  property_count: 6
  slug: amazon-resource-explorer-openapi-resource
- name: SearchRequest
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-request
- name: SearchResponse
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-response
- name: View
  property_count: 3
  slug: amazon-resource-explorer-openapi-view
- name: SearchInput
  property_count: 4
  slug: amazon-resource-explorer-search-input
- name: SearchOutput
  property_count: 4
  slug: amazon-resource-explorer-search-output
- name: TagResourceInput
  property_count: 2
  slug: amazon-resource-explorer-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-resource-explorer-tag-resource-output
- name: UntagResourceInput
  property_count: 2
  slug: amazon-resource-explorer-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-resource-explorer-untag-resource-output
json_structures:
- name: Amazon Resource Explorer Openapi Index Structure
  property_count: 3
  slug: amazon-resource-explorer-openapi-index-structure
- name: Amazon Resource Explorer Openapi Resource Structure
  property_count: 6
  slug: amazon-resource-explorer-openapi-resource-structure
- name: Amazon Resource Explorer Openapi Search Request Structure
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-request-structure
- name: Amazon Resource Explorer Openapi Search Response Structure
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-response-structure
- name: Amazon Resource Explorer Openapi View Structure
  property_count: 3
  slug: amazon-resource-explorer-openapi-view-structure
jsonld:
- class_count: 81
  name: Amazon Resource Explorer Context
  property_count: 68
  slug: amazon-resource-explorer-context
- class_count: 1
  name: Amazon Resource Explorer Openapi Index Context
  property_count: 3
  slug: amazon-resource-explorer-openapi-index-context
- class_count: 1
  name: Amazon Resource Explorer Openapi Resource Context
  property_count: 6
  slug: amazon-resource-explorer-openapi-resource-context
- class_count: 1
  name: Amazon Resource Explorer Openapi Search Request Context
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-request-context
- class_count: 1
  name: Amazon Resource Explorer Openapi Search Response Context
  property_count: 4
  slug: amazon-resource-explorer-openapi-search-response-context
- class_count: 1
  name: Amazon Resource Explorer Openapi View Context
  property_count: 3
  slug: amazon-resource-explorer-openapi-view-context
layout: provider
modified: '2026-09-16'
name: Amazon Resource Explorer
nav: Providers
network: true
overview: 'Amazon Resource Explorer is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Index API, Resources API, Search API, and 3 more. Tagged areas include Amazon Web Services, Discovery, Inventory, and Resource Management.


  The Amazon Resource Explorer catalog on APIs.io includes 6 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Resource Explorer''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, documentation, support, and 70 more developer resources.'
plans:
- name: Amazon Resource Explorer Plans Pricing
  plan_count: 1
  slug: amazon-resource-explorer-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Amazon Resource Explorer Rate Limits
  slug: amazon-resource-explorer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Resource Explorer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-resource-explorer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Resource Explorer API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-resource-explorer-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Resource Explorer API Rules
  rule_count: 25
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 16
  slug: amazon-resource-explorer-spectral-rules
score:
  band: exemplar
  composite: 77.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.16
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.0
    catalog_earned_first_party: 20.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 77.9
    discoverability: 82.1
    operational_transparency: 71.4
  previous_composite: 77.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-resource-explorer/amazon-resource-explorer-2026-06-20T171809.png
security:
- kind: authentication
  name: Amazon Resource Explorer Authentication
  slug: amazon-resource-explorer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Resource Explorer Domain Security
  slug: amazon-resource-explorer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Resource Explorer Vulnerability Disclosure
  slug: amazon-resource-explorer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Resource Explorer Trust Center
  slug: amazon-resource-explorer-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-resource-explorer
tags:
- Amazon Web Services
- Discovery
- Inventory
- Resource Management
website: https://aws.amazon.com/resourceexplorer/
---
