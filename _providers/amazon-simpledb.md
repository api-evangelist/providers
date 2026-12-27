---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Amazon SimpleDB Agentic Access
  operation_count: 20
  slug: amazon-simpledb-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://sdb.amazonaws.com
  baseurl_source: declared
  description: The Amazon SimpleDB API from Amazon SimpleDB — 10 operation(s) for amazon simpledb.
  name: Amazon SimpleDB Amazon SimpleDB API
  phrasing_intents:
  - id: GET_BatchDeleteAttributes
    intent: Delete attributes from items over URL
    question: Can I delete several attributes from items by specifying them in a query string?
  - id: POST_BatchDeleteAttributes
    intent: Delete attributes from items in a POST body
    question: Can I send a POST body to delete attributes from many items in one call?
  - id: GET_BatchPutAttributes
    intent: Write attributes to items over URL
    question: Can I write a batch of attributes to items by listing them in a query string?
  - id: POST_BatchPutAttributes
    intent: Write attributes to items in a POST body
    question: Can I store new attributes on several items in a single POST body?
  - id: GET_CreateDomain
    intent: Create a SimpleDB domain
    question: How do I create a new SimpleDB domain?
  - id: POST_CreateDomain
    intent: Create a SimpleDB domain
    question: What do I need to do to add a new domain in SimpleDB via a POST body?
  - id: GET_DeleteAttributes
    intent: Delete attributes from an item
    question: How do I delete an attribute from an item?
  - id: POST_DeleteAttributes
    intent: Delete attributes from an item
    question: How do I remove attributes from a single item in a domain?
  phrasing_ops: 20
  slug: amazon-simpledb-amazon-simpledb-api
artifact_total: 157
collections:
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes API'
  slug: postman-amazon-simpledb-action-batchdeleteattributes-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=BatchPutAttributes API'
  slug: postman-amazon-simpledb-action-batchputattributes-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=CreateDomain API'
  slug: postman-amazon-simpledb-action-createdomain-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DeleteAttributes API'
  slug: postman-amazon-simpledb-action-deleteattributes-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DeleteDomain API'
  slug: postman-amazon-simpledb-action-deletedomain-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DomainMetadata API'
  slug: postman-amazon-simpledb-action-domainmetadata-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=GetAttributes API'
  slug: postman-amazon-simpledb-action-getattributes-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=ListDomains API'
  slug: postman-amazon-simpledb-action-listdomains-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=PutAttributes API'
  slug: postman-amazon-simpledb-action-putattributes-api
- collection_type: postman
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=Select API'
  slug: postman-amazon-simpledb-action-select-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes API'
  slug: open-amazon-simpledb-action-batchdeleteattributes-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=BatchPutAttributes API'
  slug: open-amazon-simpledb-action-batchputattributes-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=CreateDomain API'
  slug: open-amazon-simpledb-action-createdomain-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DeleteAttributes API'
  slug: open-amazon-simpledb-action-deleteattributes-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DeleteDomain API'
  slug: open-amazon-simpledb-action-deletedomain-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=DomainMetadata API'
  slug: open-amazon-simpledb-action-domainmetadata-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=GetAttributes API'
  slug: open-amazon-simpledb-action-getattributes-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=ListDomains API'
  slug: open-amazon-simpledb-action-listdomains-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=PutAttributes API'
  slug: open-amazon-simpledb-action-putattributes-api
- collection_type: open
  name: 'Amazon SimpleDB #Action=BatchDeleteAttributes #Action=BatchDeleteAttributes #Action=Select API'
  slug: open-amazon-simpledb-action-select-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/rules/amazon-simpledb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-simpledb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/rules/amazon-simpledb-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-simpledb-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/rules/amazon-simpledb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-simpledb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/json-ld/amazon-simpledb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-simpledb-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/vocabulary/amazon-simpledb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-simpledb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/data-model/amazon-simpledb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-simpledb-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/conventions/amazon-simpledb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-simpledb-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/lifecycle/amazon-simpledb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-simpledb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/errors/amazon-simpledb-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-simpledb-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/errors/amazon-simpledb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-simpledb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/conformance/amazon-simpledb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-simpledb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-simpledb/llms/amazon-simpledb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-simpledb-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-simpledb/well-known/amazon-simpledb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-simpledb-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-simpledb/well-known/amazon-simpledb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-simpledb-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-simpledb/hosts/amazon-simpledb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-simpledb-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-simpledb/vendors/amazon-simpledb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-simpledb-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-simpledb/packages/amazon-simpledb-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-simpledb-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-simpledb/packages/amazon-simpledb-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-simpledb-packages.yml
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
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-simpledb/plans/amazon-simpledb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-simpledb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-simpledb/rate-limits/amazon-simpledb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-simpledb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-simpledb/finops/amazon-simpledb-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-simpledb-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/simpledb/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-simpledb/overview
- group: agent
  href: https://artifacts.apis.io/amazon-simpledb/agentic-access/amazon-simpledb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-simpledb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-simpledb/security/amazon-simpledb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-simpledb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-simpledb/security/amazon-simpledb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-simpledb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-simpledb/security/amazon-simpledb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-simpledb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-simpledb/authentication/amazon-simpledb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-simpledb-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/simpledb/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AmazonSimpleDB/latest/DeveloperGuide/Welcome.html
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/database/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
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
  href: https://artifacts.apis.io/amazon-simpledb/rules/amazon-simpledb-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-simpledb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-simpledb/vocabulary/amazon-simpledb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-simpledb-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-simpledb/terms/amazon-simpledb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-simpledb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-simpledb/privacy/amazon-simpledb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-simpledb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-simpledb/compliance/amazon-simpledb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-simpledb-compliance.yml
created: '2026-03-16'
description: Amazon SimpleDB is a highly available NoSQL data store that offloads the work of database administration. It provides simple and powerful data storage and querying capabilities to enable you to build web applications with structured data storage without the overhead of database administration.
examples:
- key_count: 1
  name: Amazon SimpleDB Attribute Does Not Exist Example
  slug: amazon-simpledb-attribute-does-not-exist-example
- key_count: 4
  name: Amazon SimpleDB Attribute Example
  slug: amazon-simpledb-attribute-example
- key_count: 2
  name: Amazon SimpleDB Batch Delete Attributes Request Example
  slug: amazon-simpledb-batch-delete-attributes-request-example
- key_count: 2
  name: Amazon SimpleDB Batch Put Attributes Request Example
  slug: amazon-simpledb-batch-put-attributes-request-example
- key_count: 1
  name: Amazon SimpleDB Create Domain Request Example
  slug: amazon-simpledb-create-domain-request-example
- key_count: 2
  name: Amazon SimpleDB Deletable Attribute Example
  slug: amazon-simpledb-deletable-attribute-example
- key_count: 2
  name: Amazon SimpleDB Deletable Item Example
  slug: amazon-simpledb-deletable-item-example
- key_count: 4
  name: Amazon SimpleDB Delete Attributes Request Example
  slug: amazon-simpledb-delete-attributes-request-example
- key_count: 1
  name: Amazon SimpleDB Delete Domain Request Example
  slug: amazon-simpledb-delete-domain-request-example
- key_count: 1
  name: Amazon SimpleDB Domain Metadata Request Example
  slug: amazon-simpledb-domain-metadata-request-example
- key_count: 7
  name: Amazon SimpleDB Domain Metadata Result Example
  slug: amazon-simpledb-domain-metadata-result-example
- key_count: 1
  name: Amazon SimpleDB Duplicate Item Name Example
  slug: amazon-simpledb-duplicate-item-name-example
- key_count: 4
  name: Amazon SimpleDB Get Attributes Request Example
  slug: amazon-simpledb-get-attributes-request-example
- key_count: 1
  name: Amazon SimpleDB Get Attributes Result Example
  slug: amazon-simpledb-get-attributes-result-example
- key_count: 1
  name: Amazon SimpleDB Invalid Next Token Example
  slug: amazon-simpledb-invalid-next-token-example
- key_count: 1
  name: Amazon SimpleDB Invalid Number Predicates Example
  slug: amazon-simpledb-invalid-number-predicates-example
- key_count: 1
  name: Amazon SimpleDB Invalid Number Value Tests Example
  slug: amazon-simpledb-invalid-number-value-tests-example
- key_count: 1
  name: Amazon SimpleDB Invalid Parameter Value Example
  slug: amazon-simpledb-invalid-parameter-value-example
- key_count: 1
  name: Amazon SimpleDB Invalid Query Expression Example
  slug: amazon-simpledb-invalid-query-expression-example
- key_count: 3
  name: Amazon SimpleDB Item Example
  slug: amazon-simpledb-item-example
- key_count: 2
  name: Amazon SimpleDB List Domains Request Example
  slug: amazon-simpledb-list-domains-request-example
- key_count: 2
  name: Amazon SimpleDB List Domains Result Example
  slug: amazon-simpledb-list-domains-result-example
- key_count: 1
  name: Amazon SimpleDB Missing Parameter Example
  slug: amazon-simpledb-missing-parameter-example
- key_count: 1
  name: Amazon SimpleDB No Such Domain Example
  slug: amazon-simpledb-no-such-domain-example
- key_count: 1
  name: Amazon SimpleDB Number Domain Attributes Exceeded Example
  slug: amazon-simpledb-number-domain-attributes-exceeded-example
- key_count: 1
  name: Amazon SimpleDB Number Domain Bytes Exceeded Example
  slug: amazon-simpledb-number-domain-bytes-exceeded-example
- key_count: 1
  name: Amazon SimpleDB Number Domains Exceeded Example
  slug: amazon-simpledb-number-domains-exceeded-example
- key_count: 1
  name: Amazon SimpleDB Number Item Attributes Exceeded Example
  slug: amazon-simpledb-number-item-attributes-exceeded-example
- key_count: 1
  name: Amazon SimpleDB Number Submitted Attributes Exceeded Example
  slug: amazon-simpledb-number-submitted-attributes-exceeded-example
- key_count: 1
  name: Amazon SimpleDB Number Submitted Items Exceeded Example
  slug: amazon-simpledb-number-submitted-items-exceeded-example
- key_count: 4
  name: Amazon SimpleDB Put Attributes Request Example
  slug: amazon-simpledb-put-attributes-request-example
- key_count: 3
  name: Amazon SimpleDB Replaceable Attribute Example
  slug: amazon-simpledb-replaceable-attribute-example
- key_count: 2
  name: Amazon SimpleDB Replaceable Item Example
  slug: amazon-simpledb-replaceable-item-example
- key_count: 1
  name: Amazon SimpleDB Request Timeout Example
  slug: amazon-simpledb-request-timeout-example
- key_count: 3
  name: Amazon SimpleDB Select Request Example
  slug: amazon-simpledb-select-request-example
- key_count: 2
  name: Amazon SimpleDB Select Result Example
  slug: amazon-simpledb-select-result-example
- key_count: 1
  name: Amazon SimpleDB Too Many Requested Attributes Example
  slug: amazon-simpledb-too-many-requested-attributes-example
- key_count: 3
  name: Amazon SimpleDB Update Condition Example
  slug: amazon-simpledb-update-condition-example
features:
- description: NoSQL data store with no database administration overhead.
  name: Simple Data Storage
- description: Store structured data without a predefined schema.
  name: Schema-less
- description: Automatically replicated data across multiple availability zones.
  name: High Availability
- description: Query data using a simple SELECT expression language.
  name: Select Query Language
finops:
- has_sources: true
  method: derived
  name: Amazon SimpleDB Finops
  primary_unit: machine hour
  service_category: ''
  slug: amazon-simpledb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-simpledb.png
integrations:
- description: Store metadata for S3 objects in SimpleDB.
  name: Amazon S3
- description: Store instance metadata and configuration in SimpleDB.
  name: Amazon EC2
- description: Audit SimpleDB API calls via CloudTrail.
  name: AWS CloudTrail
json_schemas:
- name: AttributeDoesNotExist
  property_count: 1
  slug: amazon-simpledb-attribute-does-not-exist
- name: Attribute
  property_count: 4
  slug: amazon-simpledb-attribute
- name: BatchDeleteAttributesRequest
  property_count: 2
  slug: amazon-simpledb-batch-delete-attributes-request
- name: BatchPutAttributesRequest
  property_count: 2
  slug: amazon-simpledb-batch-put-attributes-request
- name: CreateDomainRequest
  property_count: 1
  slug: amazon-simpledb-create-domain-request
- name: DeletableAttribute
  property_count: 2
  slug: amazon-simpledb-deletable-attribute
- name: DeletableItem
  property_count: 2
  slug: amazon-simpledb-deletable-item
- name: DeleteAttributesRequest
  property_count: 4
  slug: amazon-simpledb-delete-attributes-request
- name: DeleteDomainRequest
  property_count: 1
  slug: amazon-simpledb-delete-domain-request
- name: DomainMetadataRequest
  property_count: 1
  slug: amazon-simpledb-domain-metadata-request
- name: DomainMetadataResult
  property_count: 7
  slug: amazon-simpledb-domain-metadata-result
- name: DuplicateItemName
  property_count: 1
  slug: amazon-simpledb-duplicate-item-name
- name: GetAttributesRequest
  property_count: 4
  slug: amazon-simpledb-get-attributes-request
- name: GetAttributesResult
  property_count: 1
  slug: amazon-simpledb-get-attributes-result
- name: InvalidNextToken
  property_count: 1
  slug: amazon-simpledb-invalid-next-token
- name: InvalidNumberPredicates
  property_count: 1
  slug: amazon-simpledb-invalid-number-predicates
- name: InvalidNumberValueTests
  property_count: 1
  slug: amazon-simpledb-invalid-number-value-tests
- name: InvalidParameterValue
  property_count: 1
  slug: amazon-simpledb-invalid-parameter-value
- name: InvalidQueryExpression
  property_count: 1
  slug: amazon-simpledb-invalid-query-expression
- name: Item
  property_count: 3
  slug: amazon-simpledb-item
- name: ListDomainsRequest
  property_count: 2
  slug: amazon-simpledb-list-domains-request
- name: ListDomainsResult
  property_count: 2
  slug: amazon-simpledb-list-domains-result
- name: MissingParameter
  property_count: 1
  slug: amazon-simpledb-missing-parameter
- name: NoSuchDomain
  property_count: 1
  slug: amazon-simpledb-no-such-domain
- name: NumberDomainAttributesExceeded
  property_count: 1
  slug: amazon-simpledb-number-domain-attributes-exceeded
- name: NumberDomainBytesExceeded
  property_count: 1
  slug: amazon-simpledb-number-domain-bytes-exceeded
- name: NumberDomainsExceeded
  property_count: 1
  slug: amazon-simpledb-number-domains-exceeded
- name: NumberItemAttributesExceeded
  property_count: 1
  slug: amazon-simpledb-number-item-attributes-exceeded
- name: NumberSubmittedAttributesExceeded
  property_count: 1
  slug: amazon-simpledb-number-submitted-attributes-exceeded
- name: NumberSubmittedItemsExceeded
  property_count: 1
  slug: amazon-simpledb-number-submitted-items-exceeded
- name: PutAttributesRequest
  property_count: 4
  slug: amazon-simpledb-put-attributes-request
- name: ReplaceableAttribute
  property_count: 3
  slug: amazon-simpledb-replaceable-attribute
- name: ReplaceableItem
  property_count: 2
  slug: amazon-simpledb-replaceable-item
- name: RequestTimeout
  property_count: 1
  slug: amazon-simpledb-request-timeout
- name: SelectRequest
  property_count: 3
  slug: amazon-simpledb-select-request
- name: SelectResult
  property_count: 2
  slug: amazon-simpledb-select-result
- name: TooManyRequestedAttributes
  property_count: 1
  slug: amazon-simpledb-too-many-requested-attributes
- name: UpdateCondition
  property_count: 3
  slug: amazon-simpledb-update-condition
json_structures:
- name: Amazon SimpleDB Attribute Does Not Exist Structure
  property_count: 1
  slug: amazon-simpledb-attribute-does-not-exist-structure
- name: Amazon SimpleDB Attribute Structure
  property_count: 4
  slug: amazon-simpledb-attribute-structure
- name: Amazon SimpleDB Batch Delete Attributes Request Structure
  property_count: 2
  slug: amazon-simpledb-batch-delete-attributes-request-structure
- name: Amazon SimpleDB Batch Put Attributes Request Structure
  property_count: 2
  slug: amazon-simpledb-batch-put-attributes-request-structure
- name: Amazon SimpleDB Create Domain Request Structure
  property_count: 1
  slug: amazon-simpledb-create-domain-request-structure
- name: Amazon SimpleDB Deletable Attribute Structure
  property_count: 2
  slug: amazon-simpledb-deletable-attribute-structure
- name: Amazon SimpleDB Deletable Item Structure
  property_count: 2
  slug: amazon-simpledb-deletable-item-structure
- name: Amazon SimpleDB Delete Attributes Request Structure
  property_count: 4
  slug: amazon-simpledb-delete-attributes-request-structure
- name: Amazon SimpleDB Delete Domain Request Structure
  property_count: 1
  slug: amazon-simpledb-delete-domain-request-structure
- name: Amazon SimpleDB Domain Metadata Request Structure
  property_count: 1
  slug: amazon-simpledb-domain-metadata-request-structure
- name: Amazon SimpleDB Domain Metadata Result Structure
  property_count: 7
  slug: amazon-simpledb-domain-metadata-result-structure
- name: Amazon SimpleDB Duplicate Item Name Structure
  property_count: 1
  slug: amazon-simpledb-duplicate-item-name-structure
- name: Amazon SimpleDB Get Attributes Request Structure
  property_count: 4
  slug: amazon-simpledb-get-attributes-request-structure
- name: Amazon SimpleDB Get Attributes Result Structure
  property_count: 1
  slug: amazon-simpledb-get-attributes-result-structure
- name: Amazon SimpleDB Invalid Next Token Structure
  property_count: 1
  slug: amazon-simpledb-invalid-next-token-structure
- name: Amazon SimpleDB Invalid Number Predicates Structure
  property_count: 1
  slug: amazon-simpledb-invalid-number-predicates-structure
- name: Amazon SimpleDB Invalid Number Value Tests Structure
  property_count: 1
  slug: amazon-simpledb-invalid-number-value-tests-structure
- name: Amazon SimpleDB Invalid Parameter Value Structure
  property_count: 1
  slug: amazon-simpledb-invalid-parameter-value-structure
- name: Amazon SimpleDB Invalid Query Expression Structure
  property_count: 1
  slug: amazon-simpledb-invalid-query-expression-structure
- name: Amazon SimpleDB Item Structure
  property_count: 3
  slug: amazon-simpledb-item-structure
- name: Amazon SimpleDB List Domains Request Structure
  property_count: 2
  slug: amazon-simpledb-list-domains-request-structure
- name: Amazon SimpleDB List Domains Result Structure
  property_count: 2
  slug: amazon-simpledb-list-domains-result-structure
- name: Amazon SimpleDB Missing Parameter Structure
  property_count: 1
  slug: amazon-simpledb-missing-parameter-structure
- name: Amazon SimpleDB No Such Domain Structure
  property_count: 1
  slug: amazon-simpledb-no-such-domain-structure
- name: Amazon SimpleDB Number Domain Attributes Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-domain-attributes-exceeded-structure
- name: Amazon SimpleDB Number Domain Bytes Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-domain-bytes-exceeded-structure
- name: Amazon SimpleDB Number Domains Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-domains-exceeded-structure
- name: Amazon SimpleDB Number Item Attributes Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-item-attributes-exceeded-structure
- name: Amazon SimpleDB Number Submitted Attributes Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-submitted-attributes-exceeded-structure
- name: Amazon SimpleDB Number Submitted Items Exceeded Structure
  property_count: 1
  slug: amazon-simpledb-number-submitted-items-exceeded-structure
- name: Amazon SimpleDB Put Attributes Request Structure
  property_count: 4
  slug: amazon-simpledb-put-attributes-request-structure
- name: Amazon SimpleDB Replaceable Attribute Structure
  property_count: 3
  slug: amazon-simpledb-replaceable-attribute-structure
- name: Amazon SimpleDB Replaceable Item Structure
  property_count: 2
  slug: amazon-simpledb-replaceable-item-structure
- name: Amazon SimpleDB Request Timeout Structure
  property_count: 1
  slug: amazon-simpledb-request-timeout-structure
- name: Amazon SimpleDB Select Request Structure
  property_count: 3
  slug: amazon-simpledb-select-request-structure
- name: Amazon SimpleDB Select Result Structure
  property_count: 2
  slug: amazon-simpledb-select-result-structure
- name: Amazon SimpleDB Too Many Requested Attributes Structure
  property_count: 1
  slug: amazon-simpledb-too-many-requested-attributes-structure
- name: Amazon SimpleDB Update Condition Structure
  property_count: 3
  slug: amazon-simpledb-update-condition-structure
jsonld:
- class_count: 39
  name: Amazon Simpledb Context
  property_count: 24
  slug: amazon-simpledb-context
layout: provider
modified: '2026-09-15'
name: Amazon SimpleDB
nav: Providers
network: true
overview: 'Amazon SimpleDB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Amazon SimpleDB API. Tagged areas include Amazon Web Services, Cloud Storage, Data Storage, Database, and NoSQL.


  The Amazon SimpleDB catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon SimpleDB''s developer surface includes sandbox, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 43 more developer resources.'
plans:
- name: Amazon SimpleDB Plans Pricing
  plan_count: 4
  slug: amazon-simpledb-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 10
  name: Amazon SimpleDB Rate Limits
  slug: amazon-simpledb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon SimpleDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-simpledb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon SimpleDB API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-simpledb-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon SimpleDB API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: amazon-simpledb-spectral-rules
score:
  band: exemplar
  composite: 72.2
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
    base: 69.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.17
  coverage:
    artifact_dirs: 40
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 71.5
    developer_ergonomics: 67.0
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/amazon-simpledb/amazon-simpledb-2026-06-20T171823.png
security:
- kind: authentication
  name: Amazon SimpleDB Authentication
  slug: amazon-simpledb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon SimpleDB Domain Security
  slug: amazon-simpledb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon SimpleDB Vulnerability Disclosure
  slug: amazon-simpledb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon SimpleDB Trust Center
  slug: amazon-simpledb-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-simpledb
tags:
- Amazon Web Services
- Cloud Storage
- Data Storage
- Database
- NoSQL
use_cases:
- description: Store and query structured data for web applications.
  name: Web Application Data Storage
- description: Store user attributes and preferences without schema management.
  name: User Profile Storage
- description: Store metadata for files, media, or other cloud resources.
  name: Metadata Storage
website: https://aws.amazon.com/simpledb/
---
