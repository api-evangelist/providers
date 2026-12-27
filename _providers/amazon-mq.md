---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Amazon MQ Agentic Access
  operation_count: 25
  slug: amazon-mq-agentic-access
  summary_line: 25 operations · 13 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Broker Engine Types API from Amazon MQ — 1 operation(s) for broker engine types.
  name: Amazon MQ Broker Engine Types API
  phrasing_intents:
  - id: DescribeBrokerEngineTypes
    intent: List broker engine types and versions
    question: Which broker engines and versions does Amazon MQ support?
  phrasing_ops: 1
  slug: amazon-mq-broker-engine-types-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Broker Instance Options API from Amazon MQ — 1 operation(s) for broker instance options.
  name: Amazon MQ Broker Instance Options API
  phrasing_intents:
  - id: DescribeBrokerInstanceOptions
    intent: List available broker instance types
    question: Which broker instance types are available for my broker engine?
  phrasing_ops: 1
  slug: amazon-mq-broker-instance-options-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Brokers API from Amazon MQ — 5 operation(s) for brokers.
  name: Amazon MQ Brokers API
  phrasing_intents:
  - id: CreateBroker
    intent: Create a message broker
    question: How do I spin up a new ActiveMQ or RabbitMQ broker?
  - id: ListBrokers
    intent: List all message brokers
    question: Which message brokers exist in my Amazon MQ account?
  - id: DeleteBroker
    intent: Delete a message broker
    question: How do I tear down a message broker I no longer need?
  - id: DescribeBroker
    intent: Get details of one broker
    question: What are the details of a specific message broker?
  - id: UpdateBroker
    intent: Apply a pending configuration change to a broker
    question: How do I change a broker's configuration without restarting it?
  - id: CreateUser
    intent: Add an ActiveMQ user to a broker
    question: How do I create a new ActiveMQ user with a password?
  - id: DeleteUser
    intent: Delete an ActiveMQ user
    question: How do I remove a user from a message broker?
  - id: DescribeUser
    intent: Get an ActiveMQ user
    question: What groups and console access does a specific ActiveMQ user have?
  phrasing_ops: 11
  slug: amazon-mq-brokers-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Configurations API from Amazon MQ — 4 operation(s) for configurations.
  name: Amazon MQ Configurations API
  phrasing_intents:
  - id: CreateConfiguration
    intent: Create a broker configuration
    question: How do I create a new configuration for my broker?
  - id: ListConfigurations
    intent: List broker configurations
    question: Which broker configurations exist in my Amazon MQ account?
  - id: DeleteConfiguration
    intent: Delete a broker configuration
    question: How do I delete a configuration I no longer use?
  - id: DescribeConfiguration
    intent: Get a broker configuration
    question: What engine type and version does a given configuration use?
  - id: UpdateConfiguration
    intent: Update a broker configuration
    question: How do I change the broker configuration XML after it's created?
  - id: DescribeConfigurationRevision
    intent: Get a broker configuration revision
    question: What did a configuration look like at a specific revision?
  - id: ListConfigurationRevisions
    intent: List a broker configuration's revisions
    question: What revisions exist for a configuration?
  phrasing_ops: 7
  slug: amazon-mq-configurations-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon MQ — 2 operation(s) for tags.
  name: Amazon MQ Tags API
  phrasing_intents:
  - id: CreateTags
    intent: Add tags to a broker
    question: How do I tag an Amazon MQ broker for cost allocation?
  - id: DeleteTags
    intent: Remove tags from a broker
    question: Can I remove a tag key from my Amazon MQ broker?
  - id: ListTags
    intent: List tags on a broker
    question: Which tags are on my Amazon MQ broker?
  phrasing_ops: 3
  slug: amazon-mq-tags-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mq Operations API from Amazon MQ — 5 operation(s) for mq operations.
  name: Amazon MQ Mq Operations API
  phrasing_intents:
  - id: RebootBroker
    intent: Reboot a broker
    question: How do I reboot a broker that's acting up?
  - id: DescribeConfigurationRevision
    intent: Describe a configuration revision
    question: What does a specific configuration revision contain?
  - id: ListConfigurationRevisions
    intent: List a configuration's revisions
    question: Which revisions exist for a configuration?
  - id: DescribeSharedResources
    intent: List resources shared to a broker
    question: Which resources are shared with a broker?
  - id: Promote
    intent: Promote a replica to primary broker
    question: How do I promote a data replication replica to primary?
  phrasing_ops: 5
  slug: amazon-mq-operations-api
- baseURL: https://mq.{region}.amazonaws.com
  baseurl_source: declared
  description: The Mq Users API from Amazon MQ — 2 operation(s) for mq users.
  name: Amazon MQ Mq Users API
  phrasing_intents:
  - id: CreateUser
    intent: Create an ActiveMQ user
    question: How do I add a new ActiveMQ user to a broker?
  - id: DeleteUser
    intent: Delete an ActiveMQ user
    question: How do I remove an ActiveMQ user from a broker?
  - id: DescribeUser
    intent: Get an ActiveMQ user on a broker
    question: What groups and console access does a particular ActiveMQ user have?
  - id: UpdateUser
    intent: Update an ActiveMQ user
    question: How do I change an existing ActiveMQ user's password or groups?
  - id: ListUsers
    intent: List ActiveMQ users on a broker
    question: Which ActiveMQ users exist on my broker?
  phrasing_ops: 5
  slug: amazon-mq-users-api
artifact_total: 303
collections:
- collection_type: postman
  name: AmazonMQ Broker Engine Types API
  slug: postman-amazon-mq-broker-engine-types-api
- collection_type: postman
  name: AmazonMQ Broker Engine Types Broker Instance Options API
  slug: postman-amazon-mq-broker-instance-options-api
- collection_type: postman
  name: AmazonMQ Broker Engine Types Brokers API
  slug: postman-amazon-mq-brokers-api
- collection_type: postman
  name: AmazonMQ Broker Engine Types Configurations API
  slug: postman-amazon-mq-configurations-api
- collection_type: postman
  name: AmazonMQ Broker Engine Types Tags API
  slug: postman-amazon-mq-tags-api
- collection_type: open
  name: AmazonMQ Broker Engine Types API
  slug: open-amazon-mq-broker-engine-types-api
- collection_type: open
  name: AmazonMQ Broker Engine Types Broker Instance Options API
  slug: open-amazon-mq-broker-instance-options-api
- collection_type: open
  name: AmazonMQ Broker Engine Types Brokers API
  slug: open-amazon-mq-brokers-api
- collection_type: open
  name: AmazonMQ Broker Engine Types Configurations API
  slug: open-amazon-mq-configurations-api
- collection_type: open
  name: AmazonMQ Broker Engine Types Tags API
  slug: open-amazon-mq-tags-api
- collection_type: open
  name: Amazon MQ API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-mq/rules/amazon-mq-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mq-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/rules/amazon-mq-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mq-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/rules/amazon-mq-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mq-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/json-ld/amazon-mq-mq-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mq-mq-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mq/json-ld/amazon-mq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-mq-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-mq/vocabulary/amazon-mq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/data-model/amazon-mq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-mq-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-mq/cli/amazon-mq-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-mq-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/conventions/amazon-mq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-mq-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/conventions/amazon-mq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-mq-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/amazon-mq-release-notes.html
- group: design
  href: https://artifacts.apis.io/amazon-mq/lifecycle/amazon-mq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-mq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/errors/amazon-mq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-mq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/conformance/amazon-mq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-mq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mq/llms/amazon-mq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-mq-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-mq/mcp/amazon-mq-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-mq-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mq/mcp/amazon-mq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-mq-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mq/well-known/amazon-mq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-mq-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-mq/well-known/amazon-mq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-mq-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-mq/hosts/amazon-mq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-mq-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-mq/vendors/amazon-mq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-mq-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-mq/packages/amazon-mq-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-mq-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-mq/packages/amazon-mq-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-mq-packages.yml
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
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-mq/plans/amazon-mq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-mq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-mq/rate-limits/amazon-mq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-mq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-mq/finops/amazon-mq-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-mq-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/amazon-mq/
- group: other
  href: https://artifacts.apis.io/amazon-mq/capabilities/amazon-mq-capability-edges.yml
  title: Amazon MQ Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-mq-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-mq/overview
- group: agent
  href: https://artifacts.apis.io/amazon-mq/agentic-access/amazon-mq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-mq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mq/security/amazon-mq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-mq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mq/security/amazon-mq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-mq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mq/security/amazon-mq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-mq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mq/authentication/amazon-mq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-mq-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/amazon-mq/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/amazon-mq/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/amazon-mq/latest/api-reference/welcome.html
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
  url: https://aws.amazon.com/blogs/compute/category/messaging/amazon-mq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/amazon-mq/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-mq/rules/amazon-mq-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-mq-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mq/vocabulary/amazon-mq-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mq-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-mq/terms/amazon-mq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-mq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-mq/compliance/amazon-mq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-mq-compliance.yml
created: '2026-03-16'
description: Amazon MQ is a managed message broker service for Apache ActiveMQ and RabbitMQ that makes it easy to set up and operate message brokers in the cloud, enabling you to migrate to a message broker without writing the code that typically enables interoperability with existing applications.
examples:
- key_count: 2
  name: Mq Api Action Required Example
  slug: mq-api-action-required-example
- key_count: 0
  name: Mq Api Authentication Strategy Example
  slug: mq-api-authentication-strategy-example
- key_count: 1
  name: Mq Api Availability Zone Example
  slug: mq-api-availability-zone-example
- key_count: 2
  name: Mq Api Broker Engine Type Example
  slug: mq-api-broker-engine-type-example
- key_count: 3
  name: Mq Api Broker Instance Example
  slug: mq-api-broker-instance-example
- key_count: 6
  name: Mq Api Broker Instance Option Example
  slug: mq-api-broker-instance-option-example
- key_count: 0
  name: Mq Api Broker State Example
  slug: mq-api-broker-state-example
- key_count: 0
  name: Mq Api Broker Storage Type Example
  slug: mq-api-broker-storage-type-example
- key_count: 8
  name: Mq Api Broker Summary Example
  slug: mq-api-broker-summary-example
- key_count: 0
  name: Mq Api Change Type Example
  slug: mq-api-change-type-example
- key_count: 10
  name: Mq Api Configuration Example
  slug: mq-api-configuration-example
- key_count: 2
  name: Mq Api Configuration Id Example
  slug: mq-api-configuration-id-example
- key_count: 3
  name: Mq Api Configuration Revision Example
  slug: mq-api-configuration-revision-example
- key_count: 3
  name: Mq Api Configurations Example
  slug: mq-api-configurations-example
- key_count: 19
  name: Mq Api Create Broker Request Example
  slug: mq-api-create-broker-request-example
- key_count: 2
  name: Mq Api Create Broker Response Example
  slug: mq-api-create-broker-response-example
- key_count: 5
  name: Mq Api Create Configuration Request Example
  slug: mq-api-create-configuration-request-example
- key_count: 6
  name: Mq Api Create Configuration Response Example
  slug: mq-api-create-configuration-response-example
- key_count: 1
  name: Mq Api Create Tags Request Example
  slug: mq-api-create-tags-request-example
- key_count: 3
  name: Mq Api Create User Request Example
  slug: mq-api-create-user-request-example
- key_count: 0
  name: Mq Api Create User Response Example
  slug: mq-api-create-user-response-example
- key_count: 0
  name: Mq Api Day Of Week Example
  slug: mq-api-day-of-week-example
- key_count: 0
  name: Mq Api Delete Broker Request Example
  slug: mq-api-delete-broker-request-example
- key_count: 1
  name: Mq Api Delete Broker Response Example
  slug: mq-api-delete-broker-response-example
- key_count: 0
  name: Mq Api Delete Tags Request Example
  slug: mq-api-delete-tags-request-example
- key_count: 0
  name: Mq Api Delete User Request Example
  slug: mq-api-delete-user-request-example
- key_count: 0
  name: Mq Api Delete User Response Example
  slug: mq-api-delete-user-response-example
- key_count: 0
  name: Mq Api Deployment Mode Example
  slug: mq-api-deployment-mode-example
- key_count: 0
  name: Mq Api Describe Broker Engine Types Request Example
  slug: mq-api-describe-broker-engine-types-request-example
- key_count: 3
  name: Mq Api Describe Broker Engine Types Response Example
  slug: mq-api-describe-broker-engine-types-response-example
- key_count: 0
  name: Mq Api Describe Broker Instance Options Request Example
  slug: mq-api-describe-broker-instance-options-request-example
- key_count: 3
  name: Mq Api Describe Broker Instance Options Response Example
  slug: mq-api-describe-broker-instance-options-response-example
- key_count: 0
  name: Mq Api Describe Broker Request Example
  slug: mq-api-describe-broker-request-example
- key_count: 29
  name: Mq Api Describe Broker Response Example
  slug: mq-api-describe-broker-response-example
- key_count: 0
  name: Mq Api Describe Configuration Request Example
  slug: mq-api-describe-configuration-request-example
- key_count: 10
  name: Mq Api Describe Configuration Response Example
  slug: mq-api-describe-configuration-response-example
- key_count: 0
  name: Mq Api Describe Configuration Revision Request Example
  slug: mq-api-describe-configuration-revision-request-example
- key_count: 4
  name: Mq Api Describe Configuration Revision Response Example
  slug: mq-api-describe-configuration-revision-response-example
- key_count: 0
  name: Mq Api Describe User Request Example
  slug: mq-api-describe-user-request-example
- key_count: 5
  name: Mq Api Describe User Response Example
  slug: mq-api-describe-user-response-example
- key_count: 2
  name: Mq Api Encryption Options Example
  slug: mq-api-encryption-options-example
- key_count: 0
  name: Mq Api Engine Type Example
  slug: mq-api-engine-type-example
- key_count: 1
  name: Mq Api Engine Version Example
  slug: mq-api-engine-version-example
- key_count: 11
  name: Mq Api Ldap Server Metadata Input Example
  slug: mq-api-ldap-server-metadata-input-example
- key_count: 10
  name: Mq Api Ldap Server Metadata Output Example
  slug: mq-api-ldap-server-metadata-output-example
- key_count: 0
  name: Mq Api List Brokers Request Example
  slug: mq-api-list-brokers-request-example
- key_count: 2
  name: Mq Api List Brokers Response Example
  slug: mq-api-list-brokers-response-example
- key_count: 0
  name: Mq Api List Configuration Revisions Request Example
  slug: mq-api-list-configuration-revisions-request-example
- key_count: 4
  name: Mq Api List Configuration Revisions Response Example
  slug: mq-api-list-configuration-revisions-response-example
- key_count: 0
  name: Mq Api List Configurations Request Example
  slug: mq-api-list-configurations-request-example
- key_count: 3
  name: Mq Api List Configurations Response Example
  slug: mq-api-list-configurations-response-example
- key_count: 0
  name: Mq Api List Tags Request Example
  slug: mq-api-list-tags-request-example
- key_count: 1
  name: Mq Api List Tags Response Example
  slug: mq-api-list-tags-response-example
- key_count: 0
  name: Mq Api List Users Request Example
  slug: mq-api-list-users-request-example
- key_count: 4
  name: Mq Api List Users Response Example
  slug: mq-api-list-users-response-example
- key_count: 2
  name: Mq Api Logs Example
  slug: mq-api-logs-example
- key_count: 5
  name: Mq Api Logs Summary Example
  slug: mq-api-logs-summary-example
- key_count: 0
  name: Mq Api Max Results Example
  slug: mq-api-max-results-example
- key_count: 2
  name: Mq Api Pending Logs Example
  slug: mq-api-pending-logs-example
- key_count: 0
  name: Mq Api Reboot Broker Request Example
  slug: mq-api-reboot-broker-request-example
- key_count: 0
  name: Mq Api Reboot Broker Response Example
  slug: mq-api-reboot-broker-response-example
- key_count: 3
  name: Mq Api Sanitization Warning Example
  slug: mq-api-sanitization-warning-example
- key_count: 0
  name: Mq Api Sanitization Warning Reason Example
  slug: mq-api-sanitization-warning-reason-example
- key_count: 0
  name: Mq Api Unauthorized Exception Example
  slug: mq-api-unauthorized-exception-example
- key_count: 9
  name: Mq Api Update Broker Request Example
  slug: mq-api-update-broker-request-example
- key_count: 10
  name: Mq Api Update Broker Response Example
  slug: mq-api-update-broker-response-example
- key_count: 2
  name: Mq Api Update Configuration Request Example
  slug: mq-api-update-configuration-request-example
- key_count: 6
  name: Mq Api Update Configuration Response Example
  slug: mq-api-update-configuration-response-example
- key_count: 3
  name: Mq Api Update User Request Example
  slug: mq-api-update-user-request-example
- key_count: 0
  name: Mq Api Update User Response Example
  slug: mq-api-update-user-response-example
- key_count: 4
  name: Mq Api User Example
  slug: mq-api-user-example
- key_count: 3
  name: Mq Api User Pending Changes Example
  slug: mq-api-user-pending-changes-example
- key_count: 2
  name: Mq Api User Summary Example
  slug: mq-api-user-summary-example
- key_count: 3
  name: Mq Api Weekly Start Time Example
  slug: mq-api-weekly-start-time-example
features:
- description: Fully managed Apache ActiveMQ and RabbitMQ brokers with automated provisioning and maintenance.
  name: Managed Message Brokers
- description: Supports AMQP, MQTT, OpenWire, STOMP, and WebSocket protocols for broad compatibility.
  name: Protocol Support
- description: Active/standby configurations with automatic failover for high availability.
  name: High Availability
- description: Create networks of brokers for distributed messaging across regions and availability zones.
  name: Network of Brokers
- description: Programmatically create, configure, and manage brokers and configurations.
  name: Broker Management API
- description: Encryption at rest and in transit, VPC isolation, and IAM integration.
  name: Security
finops:
- has_sources: false
  method: generated
  name: Amazon MQ Finops
  primary_unit: request
  service_category: API
  slug: amazon-mq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-mq.png
integrations:
- description: Deploy brokers within a VPC for network isolation and security.
  name: Amazon VPC
- description: Monitor broker metrics, queue depths, and consumer lag.
  name: Amazon CloudWatch
- description: Encrypt broker data at rest using AWS KMS keys.
  name: AWS KMS
- description: Control access to Amazon MQ resources with IAM policies.
  name: AWS IAM
- description: Provision and manage brokers using CloudFormation templates.
  name: Amazon CloudFormation
json_schemas:
- name: CreateBrokerRequest
  property_count: 22
  slug: amazon-mq-create-broker-request
- name: CreateConfigurationRequest
  property_count: 5
  slug: amazon-mq-create-configuration-request
- name: CreateConfigurationResponse
  property_count: 6
  slug: amazon-mq-create-configuration-response
- name: CreateTagsRequest
  property_count: 2
  slug: amazon-mq-create-tags-request
- name: CreateUserRequest
  property_count: 6
  slug: amazon-mq-create-user-request
- name: DeleteTagsRequest
  property_count: 2
  slug: amazon-mq-delete-tags-request
- name: DeleteUserRequest
  property_count: 2
  slug: amazon-mq-delete-user-request
- name: DescribeBrokerEngineTypesRequest
  property_count: 3
  slug: amazon-mq-describe-broker-engine-types-request
- name: DescribeBrokerEngineTypesResponse
  property_count: 3
  slug: amazon-mq-describe-broker-engine-types-response
- name: DescribeBrokerInstanceOptionsRequest
  property_count: 5
  slug: amazon-mq-describe-broker-instance-options-request
- name: DescribeBrokerInstanceOptionsResponse
  property_count: 3
  slug: amazon-mq-describe-broker-instance-options-response
- name: DescribeBrokerResponse
  property_count: 35
  slug: amazon-mq-describe-broker-response
- name: DescribeConfigurationResponse
  property_count: 10
  slug: amazon-mq-describe-configuration-response
- name: DescribeConfigurationRevisionResponse
  property_count: 4
  slug: amazon-mq-describe-configuration-revision-response
- name: DescribeSharedResourcesRequest
  property_count: 3
  slug: amazon-mq-describe-shared-resources-request
- name: DescribeSharedResourcesResponse
  property_count: 2
  slug: amazon-mq-describe-shared-resources-response
- name: DescribeUserResponse
  property_count: 6
  slug: amazon-mq-describe-user-response
- name: ListBrokersRequest
  property_count: 2
  slug: amazon-mq-list-brokers-request
- name: ListBrokersResponse
  property_count: 2
  slug: amazon-mq-list-brokers-response
- name: ListConfigurationRevisionsRequest
  property_count: 3
  slug: amazon-mq-list-configuration-revisions-request
- name: ListConfigurationRevisionsResponse
  property_count: 4
  slug: amazon-mq-list-configuration-revisions-response
- name: ListConfigurationsResponse
  property_count: 3
  slug: amazon-mq-list-configurations-response
- name: ListTagsRequest
  property_count: 1
  slug: amazon-mq-list-tags-request
- name: ListTagsResponse
  property_count: 1
  slug: amazon-mq-list-tags-response
- name: ListUsersRequest
  property_count: 3
  slug: amazon-mq-list-users-request
- name: ListUsersResponse
  property_count: 4
  slug: amazon-mq-list-users-response
- name: PromoteRequest
  property_count: 2
  slug: amazon-mq-promote-request
- name: UpdateBrokerRequest
  property_count: 13
  slug: amazon-mq-update-broker-request
- name: UpdateBrokerResponse
  property_count: 16
  slug: amazon-mq-update-broker-response
- name: UpdateConfigurationRequest
  property_count: 3
  slug: amazon-mq-update-configuration-request
- name: UpdateConfigurationResponse
  property_count: 6
  slug: amazon-mq-update-configuration-response
- name: UpdateUserRequest
  property_count: 6
  slug: amazon-mq-update-user-request
- name: ActionRequired
  property_count: 2
  slug: mq-api-action-required
- name: AuthenticationStrategy
  property_count: 0
  slug: mq-api-authentication-strategy
- name: AvailabilityZone
  property_count: 1
  slug: mq-api-availability-zone
- name: BrokerEngineType
  property_count: 2
  slug: mq-api-broker-engine-type
- name: BrokerInstanceOption
  property_count: 6
  slug: mq-api-broker-instance-option
- name: BrokerInstance
  property_count: 3
  slug: mq-api-broker-instance
- name: BrokerState
  property_count: 0
  slug: mq-api-broker-state
- name: BrokerStorageType
  property_count: 0
  slug: mq-api-broker-storage-type
- name: BrokerSummary
  property_count: 8
  slug: mq-api-broker-summary
- name: ChangeType
  property_count: 0
  slug: mq-api-change-type
- name: ConfigurationId
  property_count: 2
  slug: mq-api-configuration-id
- name: ConfigurationRevision
  property_count: 3
  slug: mq-api-configuration-revision
- name: Configuration
  property_count: 10
  slug: mq-api-configuration
- name: Configurations
  property_count: 3
  slug: mq-api-configurations
- name: CreateBrokerRequest
  property_count: 19
  slug: mq-api-create-broker-request
- name: CreateBrokerResponse
  property_count: 2
  slug: mq-api-create-broker-response
- name: CreateConfigurationRequest
  property_count: 5
  slug: mq-api-create-configuration-request
- name: CreateConfigurationResponse
  property_count: 6
  slug: mq-api-create-configuration-response
- name: CreateTagsRequest
  property_count: 1
  slug: mq-api-create-tags-request
- name: CreateUserRequest
  property_count: 3
  slug: mq-api-create-user-request
- name: CreateUserResponse
  property_count: 0
  slug: mq-api-create-user-response
- name: DayOfWeek
  property_count: 0
  slug: mq-api-day-of-week
- name: DeleteBrokerRequest
  property_count: 0
  slug: mq-api-delete-broker-request
- name: DeleteBrokerResponse
  property_count: 1
  slug: mq-api-delete-broker-response
- name: DeleteTagsRequest
  property_count: 0
  slug: mq-api-delete-tags-request
- name: DeleteUserRequest
  property_count: 0
  slug: mq-api-delete-user-request
- name: DeleteUserResponse
  property_count: 0
  slug: mq-api-delete-user-response
- name: DeploymentMode
  property_count: 0
  slug: mq-api-deployment-mode
- name: DescribeBrokerEngineTypesRequest
  property_count: 0
  slug: mq-api-describe-broker-engine-types-request
- name: DescribeBrokerEngineTypesResponse
  property_count: 3
  slug: mq-api-describe-broker-engine-types-response
- name: DescribeBrokerInstanceOptionsRequest
  property_count: 0
  slug: mq-api-describe-broker-instance-options-request
- name: DescribeBrokerInstanceOptionsResponse
  property_count: 3
  slug: mq-api-describe-broker-instance-options-response
- name: DescribeBrokerRequest
  property_count: 0
  slug: mq-api-describe-broker-request
- name: DescribeBrokerResponse
  property_count: 29
  slug: mq-api-describe-broker-response
- name: DescribeConfigurationRequest
  property_count: 0
  slug: mq-api-describe-configuration-request
- name: DescribeConfigurationResponse
  property_count: 10
  slug: mq-api-describe-configuration-response
- name: DescribeConfigurationRevisionRequest
  property_count: 0
  slug: mq-api-describe-configuration-revision-request
- name: DescribeConfigurationRevisionResponse
  property_count: 4
  slug: mq-api-describe-configuration-revision-response
- name: DescribeUserRequest
  property_count: 0
  slug: mq-api-describe-user-request
- name: DescribeUserResponse
  property_count: 5
  slug: mq-api-describe-user-response
- name: EncryptionOptions
  property_count: 2
  slug: mq-api-encryption-options
- name: EngineType
  property_count: 0
  slug: mq-api-engine-type
- name: EngineVersion
  property_count: 1
  slug: mq-api-engine-version
- name: LdapServerMetadataInput
  property_count: 11
  slug: mq-api-ldap-server-metadata-input
- name: LdapServerMetadataOutput
  property_count: 10
  slug: mq-api-ldap-server-metadata-output
- name: ListBrokersRequest
  property_count: 0
  slug: mq-api-list-brokers-request
- name: ListBrokersResponse
  property_count: 2
  slug: mq-api-list-brokers-response
- name: ListConfigurationRevisionsRequest
  property_count: 0
  slug: mq-api-list-configuration-revisions-request
- name: ListConfigurationRevisionsResponse
  property_count: 4
  slug: mq-api-list-configuration-revisions-response
- name: ListConfigurationsRequest
  property_count: 0
  slug: mq-api-list-configurations-request
- name: ListConfigurationsResponse
  property_count: 3
  slug: mq-api-list-configurations-response
- name: ListTagsRequest
  property_count: 0
  slug: mq-api-list-tags-request
- name: ListTagsResponse
  property_count: 1
  slug: mq-api-list-tags-response
- name: ListUsersRequest
  property_count: 0
  slug: mq-api-list-users-request
- name: ListUsersResponse
  property_count: 4
  slug: mq-api-list-users-response
- name: Logs
  property_count: 2
  slug: mq-api-logs
- name: LogsSummary
  property_count: 5
  slug: mq-api-logs-summary
- name: MaxResults
  property_count: 0
  slug: mq-api-max-results
- name: PendingLogs
  property_count: 2
  slug: mq-api-pending-logs
- name: RebootBrokerRequest
  property_count: 0
  slug: mq-api-reboot-broker-request
- name: RebootBrokerResponse
  property_count: 0
  slug: mq-api-reboot-broker-response
- name: SanitizationWarningReason
  property_count: 0
  slug: mq-api-sanitization-warning-reason
- name: SanitizationWarning
  property_count: 3
  slug: mq-api-sanitization-warning
- name: UnauthorizedException
  property_count: 0
  slug: mq-api-unauthorized-exception
- name: UpdateBrokerRequest
  property_count: 9
  slug: mq-api-update-broker-request
- name: UpdateBrokerResponse
  property_count: 10
  slug: mq-api-update-broker-response
- name: UpdateConfigurationRequest
  property_count: 2
  slug: mq-api-update-configuration-request
- name: UpdateConfigurationResponse
  property_count: 6
  slug: mq-api-update-configuration-response
- name: UpdateUserRequest
  property_count: 3
  slug: mq-api-update-user-request
- name: UpdateUserResponse
  property_count: 0
  slug: mq-api-update-user-response
- name: UserPendingChanges
  property_count: 3
  slug: mq-api-user-pending-changes
- name: User
  property_count: 4
  slug: mq-api-user
- name: UserSummary
  property_count: 2
  slug: mq-api-user-summary
- name: WeeklyStartTime
  property_count: 3
  slug: mq-api-weekly-start-time
json_structures:
- name: Mq Api Action Required Structure
  property_count: 2
  slug: mq-api-action-required-structure
- name: Mq Api Authentication Strategy Structure
  property_count: 0
  slug: mq-api-authentication-strategy-structure
- name: Mq Api Availability Zone Structure
  property_count: 1
  slug: mq-api-availability-zone-structure
- name: Mq Api Broker Engine Type Structure
  property_count: 2
  slug: mq-api-broker-engine-type-structure
- name: Mq Api Broker Instance Option Structure
  property_count: 6
  slug: mq-api-broker-instance-option-structure
- name: Mq Api Broker Instance Structure
  property_count: 3
  slug: mq-api-broker-instance-structure
- name: Mq Api Broker State Structure
  property_count: 0
  slug: mq-api-broker-state-structure
- name: Mq Api Broker Storage Type Structure
  property_count: 0
  slug: mq-api-broker-storage-type-structure
- name: Mq Api Broker Summary Structure
  property_count: 8
  slug: mq-api-broker-summary-structure
- name: Mq Api Change Type Structure
  property_count: 0
  slug: mq-api-change-type-structure
- name: Mq Api Configuration Id Structure
  property_count: 2
  slug: mq-api-configuration-id-structure
- name: Mq Api Configuration Revision Structure
  property_count: 3
  slug: mq-api-configuration-revision-structure
- name: Mq Api Configuration Structure
  property_count: 10
  slug: mq-api-configuration-structure
- name: Mq Api Configurations Structure
  property_count: 3
  slug: mq-api-configurations-structure
- name: Mq Api Create Broker Request Structure
  property_count: 19
  slug: mq-api-create-broker-request-structure
- name: Mq Api Create Broker Response Structure
  property_count: 2
  slug: mq-api-create-broker-response-structure
- name: Mq Api Create Configuration Request Structure
  property_count: 5
  slug: mq-api-create-configuration-request-structure
- name: Mq Api Create Configuration Response Structure
  property_count: 6
  slug: mq-api-create-configuration-response-structure
- name: Mq Api Create Tags Request Structure
  property_count: 1
  slug: mq-api-create-tags-request-structure
- name: Mq Api Create User Request Structure
  property_count: 3
  slug: mq-api-create-user-request-structure
- name: Mq Api Create User Response Structure
  property_count: 0
  slug: mq-api-create-user-response-structure
- name: Mq Api Day Of Week Structure
  property_count: 0
  slug: mq-api-day-of-week-structure
- name: Mq Api Delete Broker Request Structure
  property_count: 0
  slug: mq-api-delete-broker-request-structure
- name: Mq Api Delete Broker Response Structure
  property_count: 1
  slug: mq-api-delete-broker-response-structure
- name: Mq Api Delete Tags Request Structure
  property_count: 0
  slug: mq-api-delete-tags-request-structure
- name: Mq Api Delete User Request Structure
  property_count: 0
  slug: mq-api-delete-user-request-structure
- name: Mq Api Delete User Response Structure
  property_count: 0
  slug: mq-api-delete-user-response-structure
- name: Mq Api Deployment Mode Structure
  property_count: 0
  slug: mq-api-deployment-mode-structure
- name: Mq Api Describe Broker Engine Types Request Structure
  property_count: 0
  slug: mq-api-describe-broker-engine-types-request-structure
- name: Mq Api Describe Broker Engine Types Response Structure
  property_count: 3
  slug: mq-api-describe-broker-engine-types-response-structure
- name: Mq Api Describe Broker Instance Options Request Structure
  property_count: 0
  slug: mq-api-describe-broker-instance-options-request-structure
- name: Mq Api Describe Broker Instance Options Response Structure
  property_count: 3
  slug: mq-api-describe-broker-instance-options-response-structure
- name: Mq Api Describe Broker Request Structure
  property_count: 0
  slug: mq-api-describe-broker-request-structure
- name: Mq Api Describe Broker Response Structure
  property_count: 29
  slug: mq-api-describe-broker-response-structure
- name: Mq Api Describe Configuration Request Structure
  property_count: 0
  slug: mq-api-describe-configuration-request-structure
- name: Mq Api Describe Configuration Response Structure
  property_count: 10
  slug: mq-api-describe-configuration-response-structure
- name: Mq Api Describe Configuration Revision Request Structure
  property_count: 0
  slug: mq-api-describe-configuration-revision-request-structure
- name: Mq Api Describe Configuration Revision Response Structure
  property_count: 4
  slug: mq-api-describe-configuration-revision-response-structure
- name: Mq Api Describe User Request Structure
  property_count: 0
  slug: mq-api-describe-user-request-structure
- name: Mq Api Describe User Response Structure
  property_count: 5
  slug: mq-api-describe-user-response-structure
- name: Mq Api Encryption Options Structure
  property_count: 2
  slug: mq-api-encryption-options-structure
- name: Mq Api Engine Type Structure
  property_count: 0
  slug: mq-api-engine-type-structure
- name: Mq Api Engine Version Structure
  property_count: 1
  slug: mq-api-engine-version-structure
- name: Mq Api Ldap Server Metadata Input Structure
  property_count: 11
  slug: mq-api-ldap-server-metadata-input-structure
- name: Mq Api Ldap Server Metadata Output Structure
  property_count: 10
  slug: mq-api-ldap-server-metadata-output-structure
- name: Mq Api List Brokers Request Structure
  property_count: 0
  slug: mq-api-list-brokers-request-structure
- name: Mq Api List Brokers Response Structure
  property_count: 2
  slug: mq-api-list-brokers-response-structure
- name: Mq Api List Configuration Revisions Request Structure
  property_count: 0
  slug: mq-api-list-configuration-revisions-request-structure
- name: Mq Api List Configuration Revisions Response Structure
  property_count: 4
  slug: mq-api-list-configuration-revisions-response-structure
- name: Mq Api List Configurations Request Structure
  property_count: 0
  slug: mq-api-list-configurations-request-structure
- name: Mq Api List Configurations Response Structure
  property_count: 3
  slug: mq-api-list-configurations-response-structure
- name: Mq Api List Tags Request Structure
  property_count: 0
  slug: mq-api-list-tags-request-structure
- name: Mq Api List Tags Response Structure
  property_count: 1
  slug: mq-api-list-tags-response-structure
- name: Mq Api List Users Request Structure
  property_count: 0
  slug: mq-api-list-users-request-structure
- name: Mq Api List Users Response Structure
  property_count: 4
  slug: mq-api-list-users-response-structure
- name: Mq Api Logs Structure
  property_count: 2
  slug: mq-api-logs-structure
- name: Mq Api Logs Summary Structure
  property_count: 5
  slug: mq-api-logs-summary-structure
- name: Mq Api Max Results Structure
  property_count: 0
  slug: mq-api-max-results-structure
- name: Mq Api Pending Logs Structure
  property_count: 2
  slug: mq-api-pending-logs-structure
- name: Mq Api Reboot Broker Request Structure
  property_count: 0
  slug: mq-api-reboot-broker-request-structure
- name: Mq Api Reboot Broker Response Structure
  property_count: 0
  slug: mq-api-reboot-broker-response-structure
- name: Mq Api Sanitization Warning Reason Structure
  property_count: 0
  slug: mq-api-sanitization-warning-reason-structure
- name: Mq Api Sanitization Warning Structure
  property_count: 3
  slug: mq-api-sanitization-warning-structure
- name: Mq Api Unauthorized Exception Structure
  property_count: 0
  slug: mq-api-unauthorized-exception-structure
- name: Mq Api Update Broker Request Structure
  property_count: 9
  slug: mq-api-update-broker-request-structure
- name: Mq Api Update Broker Response Structure
  property_count: 10
  slug: mq-api-update-broker-response-structure
- name: Mq Api Update Configuration Request Structure
  property_count: 2
  slug: mq-api-update-configuration-request-structure
- name: Mq Api Update Configuration Response Structure
  property_count: 6
  slug: mq-api-update-configuration-response-structure
- name: Mq Api Update User Request Structure
  property_count: 3
  slug: mq-api-update-user-request-structure
- name: Mq Api Update User Response Structure
  property_count: 0
  slug: mq-api-update-user-response-structure
- name: Mq Api User Pending Changes Structure
  property_count: 3
  slug: mq-api-user-pending-changes-structure
- name: Mq Api User Structure
  property_count: 4
  slug: mq-api-user-structure
- name: Mq Api User Summary Structure
  property_count: 2
  slug: mq-api-user-summary-structure
- name: Mq Api Weekly Start Time Structure
  property_count: 3
  slug: mq-api-weekly-start-time-structure
jsonld:
- class_count: 74
  name: Amazon Mq Context
  property_count: 106
  slug: amazon-mq-context
- class_count: 76
  name: Amazon Mq Mq Api Context
  property_count: 84
  slug: amazon-mq-mq-api-context
layout: provider
mcp_servers:
- description: AWS Labs open-source MCP server bridging MCP clients to Amazon MQ to create, configure and manage ActiveMQ and RabbitMQ brokers; mutative actions are limited to resources it tagged itself (mcp_server_
  name: Amazon MQ MCP Server
  slug: amazon-mq-mcp-server
modified: '2026-09-16'
name: Amazon MQ
nav: Providers
network: true
overview: 'Amazon MQ is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Broker Engine Types API, Broker Instance Options API, Brokers API, and 4 more. Tagged areas include Amazon Web Services, Message Queue, Messaging, Message Broker, and RabbitMQ.


  The Amazon MQ catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon MQ''s developer surface includes CLI, signup flow, getting-started guide, authentication, developer portal, documentation, API reference, and 50 more developer resources.'
plans:
- name: Amazon MQ Plans Pricing
  plan_count: 3
  slug: amazon-mq-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Amazon MQ Rate Limits
  slug: amazon-mq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon MQ — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-mq-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon MQ API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-mq-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon MQ API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 13
  slug: amazon-mq-spectral-rules
score:
  band: exemplar
  composite: 74.0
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
    base: 71.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.0
  coverage:
    artifact_dirs: 43
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 82.0
    discoverability: 88.3
    operational_transparency: 64.3
  previous_composite: 74.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-mq/amazon-mq-2026-06-20T171747.png
security:
- kind: authentication
  name: Amazon MQ Authentication
  slug: amazon-mq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon MQ Domain Security
  slug: amazon-mq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon MQ Vulnerability Disclosure
  slug: amazon-mq-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon MQ Trust Center
  slug: amazon-mq-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: manage-configuration
  slug: amazon-mq-manage-configuration
  url: https://artifacts.apis.io/amazon-mq/skills/amazon-mq-manage-configuration.md
- name: provision-broker
  slug: amazon-mq-provision-broker
  url: https://artifacts.apis.io/amazon-mq/skills/amazon-mq-provision-broker.md
slug: amazon-mq
tags:
- Amazon Web Services
- Message Queue
- Messaging
- Message Broker
- RabbitMQ
use_cases:
- description: Migrate on-premises ActiveMQ or RabbitMQ workloads to AWS without code changes.
  name: Application Migration
- description: Use message queues to decouple microservices for improved reliability and scalability.
  name: Microservices Decoupling
- description: Connect enterprise applications using standard messaging protocols.
  name: Enterprise Integration
- description: Build event-driven applications with reliable message delivery.
  name: Event-Driven Architecture
website: https://aws.amazon.com/amazon-mq/
---
