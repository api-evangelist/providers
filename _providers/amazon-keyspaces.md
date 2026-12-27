---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Amazon Keyspaces Agentic Access
  operation_count: 19
  slug: amazon-keyspaces-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 4
apis:
- baseURL: https://cassandra.amazonaws.com
  baseurl_source: declared
  description: Cassandra keyspace management
  name: Amazon Keyspaces API
  phrasing_intents:
  - id: CreateKeyspace
    intent: Create a Keyspaces keyspace
    question: How do I create a new keyspace in Amazon Keyspaces?
  - id: DeleteKeyspace
    intent: Delete a Keyspaces keyspace
    question: How do I delete a keyspace and all its tables?
  - id: GetKeyspace
    intent: Get a Keyspaces keyspace
    question: What replication strategy and status does a keyspace have?
  - id: ListKeyspaces
    intent: List Keyspaces keyspaces
    question: Which keyspaces exist in my account?
  - id: UpdateKeyspace
    intent: Add a Region to a Keyspaces keyspace
    question: How do I replicate a keyspace into another Region?
  phrasing_ops: 5
  slug: amazon-keyspaces-keyspaces-api
- baseURL: https://cassandra.amazonaws.com
  baseurl_source: declared
  description: Cassandra table management
  name: Amazon Keyspaces Tables API
  phrasing_intents:
  - id: CreateTable
    intent: Create a Keyspaces table
    question: How do I create a new table in a Keyspaces keyspace?
  - id: DeleteTable
    intent: Delete a Keyspaces table
    question: How do I delete a table and all of its data?
  - id: GetTable
    intent: Get a Keyspaces table's status
    question: Is my table active yet, and what is its status?
  - id: ListTables
    intent: List tables in a keyspace
    question: Which tables exist in my Keyspaces keyspace?
  - id: RestoreTable
    intent: Restore a table to a point in time
    question: How do I restore a deleted table to a point in time?
  - id: UpdateTable
    intent: Update a table's settings
    question: How do I add columns to an existing table?
  phrasing_ops: 6
  slug: amazon-keyspaces-tables-api
- baseURL: https://cassandra.amazonaws.com
  baseurl_source: declared
  description: The Keyspaces Operations API from Amazon Keyspaces — 4 operation(s) for keyspaces operations.
  name: Amazon Keyspaces Keyspaces Operations API
  phrasing_intents:
  - id: GetTableAutoScalingSettings
    intent: Get auto scaling settings for a table
    question: What auto scaling settings are configured for my Keyspaces table?
  - id: ListTagsForResource
    intent: List tags on a Keyspaces resource
    question: Which tags are attached to my Keyspaces table or stream?
  - id: TagResource
    intent: Add tags to a Keyspaces resource
    question: How do I tag a Keyspaces table so it shows up in cost reports?
  - id: UntagResource
    intent: Remove tags from a Keyspaces resource
    question: Can I remove tags from a Keyspaces table?
  - id: GetRecords
    intent: Read records from a Keyspaces data stream shard
    question: How do I read the captured changes from a Keyspaces data stream shard?
  - id: GetShardIterator
    intent: Get a bookmark for reading a data stream shard
    question: Where do I start reading a Keyspaces data stream shard from?
  - id: GetStream
    intent: Get a Keyspaces data capture stream
    question: What is the status and retention of a Keyspaces data capture stream?
  - id: ListStreams
    intent: List Keyspaces data capture streams
    question: Which data capture streams exist on my Keyspaces account?
  phrasing_ops: 8
  slug: amazon-keyspaces-operations-api
- baseURL: https://cassandra.amazonaws.com
  baseurl_source: declared
  description: The Keyspaces Type API from Amazon Keyspaces — 4 operation(s) for keyspaces type.
  name: Amazon Keyspaces Keyspaces Type API
  phrasing_intents:
  - id: CreateType
    intent: Create a user-defined type in a keyspace
    question: How do I define a new user-defined type in a Keyspaces keyspace?
  - id: DeleteType
    intent: Delete a user-defined type
    question: Can I delete a UDT that is still used in a table?
  - id: GetType
    intent: Get a user-defined type's definition
    question: What field definitions make up a particular UDT?
  - id: ListTypes
    intent: List user-defined types in a keyspace
    question: Which user-defined types exist in a keyspace?
  phrasing_ops: 4
  slug: amazon-keyspaces-type-api
arazzos:
- description: Read a source table's schema and create a new table from it in a target keyspace.
  name: Amazon Keyspaces Clone Table Schema
  slug: amazon-keyspaces-clone-table-workflow
- description: Delete a table, wait for it to drain, then delete its keyspace.
  name: Amazon Keyspaces Decommission Keyspace
  slug: amazon-keyspaces-decommission-keyspace-workflow
- description: Confirm a keyspace, add a table, then list its tables to verify the table appears.
  name: Amazon Keyspaces Keyspace Inventory
  slug: amazon-keyspaces-keyspace-inventory-workflow
- description: Create a keyspace, add a table to it, and wait until the table is ACTIVE.
  name: Amazon Keyspaces Provision Table
  slug: amazon-keyspaces-provision-table-workflow
- description: Restore a table to a point in time and wait for the restored copy to be ACTIVE.
  name: Amazon Keyspaces Restore Table
  slug: amazon-keyspaces-restore-table-workflow
- description: Add columns to an existing table and wait for it to return to ACTIVE.
  name: Amazon Keyspaces Update Table Schema
  slug: amazon-keyspaces-update-table-schema-workflow
artifact_total: 59
collections:
- collection_type: postman
  name: Amazon Keyspaces API
  slug: postman-amazon-keyspaces
- collection_type: open
  name: Amazon Keyspaces API
  slug: open-amazon-keyspaces-keyspaces-api
- collection_type: open
  name: Amazon Keyspaces Tables API
  slug: open-amazon-keyspaces-tables-api
- collection_type: open
  name: Amazon Keyspaces API
  slug: open-amazon-keyspaces
common:
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/rules/amazon-keyspaces-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-keyspaces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/rules/amazon-keyspaces-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-keyspaces-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/rules/amazon-keyspaces-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-keyspaces-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/vocabulary/amazon-keyspaces-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-keyspaces-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/data-model/amazon-keyspaces-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-keyspaces-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-keyspaces/changelog/amazon-keyspaces-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-keyspaces-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/conventions/amazon-keyspaces-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-keyspaces-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/lifecycle/amazon-keyspaces-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-keyspaces-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/errors/amazon-keyspaces-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-keyspaces-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/errors/amazon-keyspaces-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-keyspaces-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/conformance/amazon-keyspaces-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-keyspaces-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-keyspaces/llms/amazon-keyspaces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-keyspaces-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-keyspaces/mcp/amazon-keyspaces-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-keyspaces-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-keyspaces/mcp/amazon-keyspaces-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-keyspaces-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-keyspaces/well-known/amazon-keyspaces-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-keyspaces-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-keyspaces/well-known/amazon-keyspaces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-keyspaces-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-keyspaces/hosts/amazon-keyspaces-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-keyspaces-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-keyspaces/vendors/amazon-keyspaces-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-keyspaces-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-keyspaces/packages/amazon-keyspaces-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-keyspaces-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-keyspaces/capabilities/amazon-keyspaces-capability-edges.yml
  title: Amazon Keyspaces Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-keyspaces-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-keyspaces/plans/amazon-keyspaces-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-keyspaces-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-keyspaces/rate-limits/amazon-keyspaces-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-keyspaces-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-keyspaces/finops/amazon-keyspaces-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-keyspaces-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/keyspaces/
- group: agent
  href: https://artifacts.apis.io/amazon-keyspaces/agentic-access/amazon-keyspaces-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-keyspaces-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-keyspaces/security/amazon-keyspaces-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-keyspaces-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-keyspaces/security/amazon-keyspaces-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-keyspaces-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-keyspaces/security/amazon-keyspaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-keyspaces-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-keyspaces/authentication/amazon-keyspaces-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-keyspaces-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-keyspaces/overview
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-clone-table-workflow.yml
  title: Amazon Keyspaces Clone Table Schema
  type: Arazzo
  url: arazzo/amazon-keyspaces-clone-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-decommission-keyspace-workflow.yml
  title: Amazon Keyspaces Decommission Keyspace
  type: Arazzo
  url: arazzo/amazon-keyspaces-decommission-keyspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-keyspace-inventory-workflow.yml
  title: Amazon Keyspaces Keyspace Inventory
  type: Arazzo
  url: arazzo/amazon-keyspaces-keyspace-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-provision-table-workflow.yml
  title: Amazon Keyspaces Provision Table
  type: Arazzo
  url: arazzo/amazon-keyspaces-provision-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-restore-table-workflow.yml
  title: Amazon Keyspaces Restore Table
  type: Arazzo
  url: arazzo/amazon-keyspaces-restore-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/arazzo/amazon-keyspaces-update-table-schema-workflow.yml
  title: Amazon Keyspaces Update Table Schema
  type: Arazzo
  url: arazzo/amazon-keyspaces-update-table-schema-workflow.yml
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/keyspaces/home
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/keyspaces/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/keyspaces/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/keyspaces/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/keyspaces/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/keyspaces/getting-started/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/keyspaces/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/rules/amazon-keyspaces-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-keyspaces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-keyspaces/vocabulary/amazon-keyspaces-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-keyspaces-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-keyspaces/terms/amazon-keyspaces-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-keyspaces-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-keyspaces/compliance/amazon-keyspaces-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-keyspaces-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-keyspaces/eligibility/amazon-keyspaces-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-keyspaces-eligibility.yml
created: '2024-01-15'
description: Amazon Keyspaces (for Apache Cassandra) is a scalable, highly available, and managed Apache Cassandra-compatible database service that lets you run Cassandra workloads on AWS without managing servers or software.
examples:
- key_count: 3
  name: Amazon Keyspaces Keyspace Example
  slug: amazon-keyspaces-keyspace-example
- key_count: 5
  name: Amazon Keyspaces Table Example
  slug: amazon-keyspaces-table-example
features:
- description: Fully compatible with Apache Cassandra drivers, tools, and applications with no code changes required.
  name: Cassandra Compatibility
- description: Automatically scales table throughput and storage up and down based on application traffic.
  name: Serverless Scaling
- description: Continuous backup with PITR enables restoration of tables to any second within the last 35 days.
  name: Point-in-Time Recovery
- description: Data is encrypted at rest by default using AWS managed keys or customer-managed keys via AWS KMS.
  name: Encryption at Rest
- description: Access Amazon Keyspaces from within VPCs using VPC endpoints for enhanced network security.
  name: Virtual Private Cloud (VPC) Support
- description: Choose on-demand or provisioned capacity mode with auto scaling for predictable workloads.
  name: Capacity Modes
finops:
- has_sources: true
  method: derived
  name: Amazon Keyspaces Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-keyspaces-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Use customer-managed keys for encryption with AWS Key Management Service.
  name: AWS KMS
- description: Audit all API calls to Amazon Keyspaces for security and compliance.
  name: AWS CloudTrail
- description: Access Keyspaces securely from within your VPC using VPC endpoints.
  name: Amazon VPC
- description: Control access to Keyspaces resources using IAM policies and roles.
  name: AWS Identity and Access Management
json_schemas:
- name: CreateTypeRequest
  property_count: 3
  slug: amazon-keyspaces-create-type-request
- name: CreateTypeResponse
  property_count: 2
  slug: amazon-keyspaces-create-type-response
- name: GetRecordsInput
  property_count: 2
  slug: amazon-keyspaces-get-records-input
- name: GetRecordsOutput
  property_count: 3
  slug: amazon-keyspaces-get-records-output
- name: GetShardIteratorInput
  property_count: 4
  slug: amazon-keyspaces-get-shard-iterator-input
- name: GetStreamInput
  property_count: 4
  slug: amazon-keyspaces-get-stream-input
- name: GetStreamOutput
  property_count: 9
  slug: amazon-keyspaces-get-stream-output
- name: GetTypeRequest
  property_count: 2
  slug: amazon-keyspaces-get-type-request
- name: GetTypeResponse
  property_count: 9
  slug: amazon-keyspaces-get-type-response
- name: Keyspace
  property_count: 3
  slug: amazon-keyspaces-keyspace
- name: ListStreamsInput
  property_count: 4
  slug: amazon-keyspaces-list-streams-input
- name: ListTypesRequest
  property_count: 3
  slug: amazon-keyspaces-list-types-request
- name: ListTypesResponse
  property_count: 2
  slug: amazon-keyspaces-list-types-response
- name: Table
  property_count: 5
  slug: amazon-keyspaces-table
json_structures:
- name: Amazon Keyspaces Keyspace Structure
  property_count: 3
  slug: amazon-keyspaces-keyspace-structure
- name: Amazon Keyspaces Table Structure
  property_count: 5
  slug: amazon-keyspaces-table-structure
jsonld:
- class_count: 2
  name: Amazon Keyspaces Context
  property_count: 7
  slug: amazon-keyspaces-context
layout: provider
mcp_servers:
- description: MCP server; 6 tools listed.
  name: Amazon Keyspaces MCP Server
  slug: amazon-keyspaces-mcp-server
modified: '2026-09-16'
name: Amazon Keyspaces
nav: Providers
network: true
overview: 'Amazon Keyspaces is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Tables API, Keyspaces Operations API, and 2 more. Tagged areas include Amazon Web Services, Cassandra, Database, Managed Database, and NoSQL.


  The Amazon Keyspaces catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Keyspaces'' developer surface includes changelog, signup flow, authentication, support, developer console, CLI, developer portal, and 53 more developer resources.'
plans:
- name: Amazon Keyspaces Plans Pricing
  plan_count: 0
  slug: amazon-keyspaces-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 6
  name: Amazon Keyspaces Rate Limits
  slug: amazon-keyspaces-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Keyspaces — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-keyspaces-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Keyspaces API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-keyspaces-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Keyspaces API Rules
  rule_count: 24
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 14
  slug: amazon-keyspaces-spectral-rules
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.21
  coverage:
    artifact_dirs: 45
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 77.9
    discoverability: 88.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-keyspaces/amazon-keyspaces-2026-06-20T171716.png
security:
- kind: authentication
  name: Amazon Keyspaces Authentication
  slug: amazon-keyspaces-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Keyspaces Domain Security
  slug: amazon-keyspaces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Keyspaces Vulnerability Disclosure
  slug: amazon-keyspaces-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Keyspaces Trust Center
  slug: amazon-keyspaces-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-keyspaces
tags:
- Amazon Web Services
- Cassandra
- Database
- Managed Database
- NoSQL
- Wide Column
use_cases:
- description: Store high-volume sensor data and telemetry from IoT devices with wide-column schema.
  name: IoT Data Storage
- description: Track user events, clickstreams, and behavioral data at massive scale.
  name: User Activity Tracking
- description: Manage time-series data for monitoring, metrics, and log aggregation.
  name: Time-Series Data
- description: Lift and shift existing Cassandra applications to a fully managed cloud service.
  name: Migrate Cassandra Workloads
website: https://aws.amazon.com/keyspaces/
---
