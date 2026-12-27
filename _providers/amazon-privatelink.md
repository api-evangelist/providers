---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Amazon PrivateLink Agentic Access
  operation_count: 13
  slug: amazon-privatelink-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 4
apis:
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Endpoint connection management
  name: Amazon PrivateLink Endpoint Connections API
  phrasing_intents:
  - id: DescribeVpcEndpointConnections
    intent: List connections to my endpoint services
    question: Which VPCs are connected to my VPC endpoint services?
  - id: AcceptVpcEndpointConnections
    intent: Accept VPC endpoint connection requests
    question: How do I accept a VPC endpoint connection request to my service?
  - id: RejectVpcEndpointConnections
    intent: Reject VPC endpoint connection requests
    question: How do I turn down a VPC endpoint connection request?
  phrasing_ops: 3
  slug: amazon-privatelink-endpoint-connections-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: VPC endpoint services (provider side)
  name: Amazon PrivateLink Endpoint Services API
  phrasing_intents:
  - id: CreateVpcEndpointServiceConfiguration
    intent: Create a VPC endpoint service
    question: How do I let VPCs connect to my own service over PrivateLink?
  - id: DescribeVpcEndpointServices
    intent: List VPC endpoint services
    question: Which VPC endpoint services are available to my VPC?
  - id: ModifyVpcEndpointServiceConfiguration
    intent: Change an endpoint service's settings
    question: Can I stop requiring manual acceptance of endpoint connections?
  - id: DeleteVpcEndpointServiceConfigurations
    intent: Delete VPC endpoint services
    question: How do I remove an endpoint service configuration?
  phrasing_ops: 4
  slug: amazon-privatelink-endpoint-services-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Endpoint service principal management
  name: Amazon PrivateLink Principals API
  phrasing_intents:
  - id: ModifyVpcEndpointServicePermissions
    intent: Allow or deny principals on an endpoint service
    question: How do I let another account discover my VPC endpoint service?
  - id: DescribeVpcEndpointServicePermissions
    intent: List who can discover an endpoint service
    question: Which accounts are allowed to discover my VPC endpoint service?
  phrasing_ops: 2
  slug: amazon-privatelink-principals-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: VPC endpoints (consumer side)
  name: Amazon PrivateLink VPC Endpoints API
  phrasing_intents:
  - id: CreateVpcEndpoint
    intent: Create a VPC endpoint for a service
    question: How do I privately connect my VPC to a service using PrivateLink?
  - id: DescribeVpcEndpoints
    intent: List VPC endpoints
    question: Which VPC endpoints exist in my account?
  - id: ModifyVpcEndpoint
    intent: Modify a VPC endpoint's policy
    question: How do I change the policy on an existing VPC endpoint?
  - id: DeleteVpcEndpoints
    intent: Delete VPC endpoints
    question: How do I remove VPC endpoints I no longer need?
  phrasing_ops: 4
  slug: amazon-privatelink-vpc-endpoints-api
artifact_total: 96
collections:
- collection_type: postman
  name: Amazon PrivateLink Endpoint Connections API
  slug: postman-amazon-privatelink-endpoint-connections-api
- collection_type: postman
  name: Amazon PrivateLink Endpoint Connections Endpoint Services API
  slug: postman-amazon-privatelink-endpoint-services-api
- collection_type: postman
  name: Amazon PrivateLink Endpoint Connections Principals API
  slug: postman-amazon-privatelink-principals-api
- collection_type: postman
  name: Amazon PrivateLink Endpoint Connections VPC Endpoints API
  slug: postman-amazon-privatelink-vpc-endpoints-api
- collection_type: open
  name: Amazon PrivateLink Endpoint Connections API
  slug: open-amazon-privatelink-endpoint-connections-api
- collection_type: open
  name: Amazon PrivateLink Endpoint Connections Endpoint Services API
  slug: open-amazon-privatelink-endpoint-services-api
- collection_type: open
  name: Amazon PrivateLink Endpoint Connections Principals API
  slug: open-amazon-privatelink-principals-api
- collection_type: open
  name: Amazon PrivateLink Endpoint Connections VPC Endpoints API
  slug: open-amazon-privatelink-vpc-endpoints-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/rules/amazon-privatelink-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-privatelink-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/rules/amazon-privatelink-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-privatelink-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/rules/amazon-privatelink-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-privatelink-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/vocabulary/amazon-privatelink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-privatelink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/data-model/amazon-privatelink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-privatelink-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/cli/amazon-privatelink-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-privatelink-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-privatelink/changelog/amazon-privatelink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-privatelink-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/conventions/amazon-privatelink-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-privatelink-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/conventions/amazon-privatelink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-privatelink-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/errors/amazon-privatelink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-privatelink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/conformance/amazon-privatelink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-privatelink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-privatelink/llms/amazon-privatelink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-privatelink-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-privatelink/well-known/amazon-privatelink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-privatelink-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-privatelink/well-known/amazon-privatelink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-privatelink-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-privatelink/hosts/amazon-privatelink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-privatelink-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-privatelink/vendors/amazon-privatelink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-privatelink-vendors.yml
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
  url: https://docs.aws.amazon.com/vpc/latest/privatelink/getting-started.html
- group: commercial
  href: https://artifacts.apis.io/amazon-privatelink/plans/amazon-privatelink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-privatelink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-privatelink/rate-limits/amazon-privatelink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-privatelink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-privatelink/finops/amazon-privatelink-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-privatelink-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/privatelink/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-privatelink/overview
- group: agent
  href: https://artifacts.apis.io/amazon-privatelink/agentic-access/amazon-privatelink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-privatelink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-privatelink/security/amazon-privatelink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-privatelink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-privatelink/security/amazon-privatelink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-privatelink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-privatelink/security/amazon-privatelink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-privatelink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-privatelink/authentication/amazon-privatelink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-privatelink-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/privatelink/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/vpc/latest/privatelink/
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
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/tag/aws-privatelink/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/vpc/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/rules/amazon-privatelink-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-privatelink-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/vocabulary/amazon-privatelink-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-privatelink-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-ld/amazon-privatelink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-privatelink-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-accept-vpc-endpoint-connections-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-accept-vpc-endpoint-connections-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-create-vpc-endpoint-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-create-vpc-endpoint-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-create-vpc-endpoint-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-create-vpc-endpoint-result-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-create-vpc-endpoint-service-configuration-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-create-vpc-endpoint-service-configuration-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-create-vpc-endpoint-service-configuration-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-create-vpc-endpoint-service-configuration-result-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-delete-vpc-endpoints-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-delete-vpc-endpoints-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-describe-vpc-endpoint-connections-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-describe-vpc-endpoint-connections-result-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-describe-vpc-endpoint-services-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-describe-vpc-endpoint-services-result-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-describe-vpc-endpoints-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-describe-vpc-endpoints-result-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-modify-vpc-endpoint-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-modify-vpc-endpoint-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-reject-vpc-endpoint-connections-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-reject-vpc-endpoint-connections-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-service-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-service-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-service-detail-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-service-detail-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-vpc-endpoint-connection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-vpc-endpoint-connection-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/json-schema/amazon-privatelink-vpc-endpoint-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-privatelink-vpc-endpoint-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-accept-vpc-endpoint-connections-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-accept-vpc-endpoint-connections-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-create-vpc-endpoint-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-create-vpc-endpoint-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-create-vpc-endpoint-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-create-vpc-endpoint-result-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-create-vpc-endpoint-service-configuration-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-create-vpc-endpoint-service-configuration-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-create-vpc-endpoint-service-configuration-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-create-vpc-endpoint-service-configuration-result-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-delete-vpc-endpoints-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-delete-vpc-endpoints-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-describe-vpc-endpoint-connections-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-describe-vpc-endpoint-connections-result-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-describe-vpc-endpoint-services-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-describe-vpc-endpoint-services-result-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-describe-vpc-endpoints-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-describe-vpc-endpoints-result-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-modify-vpc-endpoint-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-modify-vpc-endpoint-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-reject-vpc-endpoint-connections-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-reject-vpc-endpoint-connections-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-service-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-service-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-service-detail-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-service-detail-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-vpc-endpoint-connection-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-vpc-endpoint-connection-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-privatelink/json-structure/amazon-privatelink-vpc-endpoint-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-privatelink-vpc-endpoint-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-accept-vpc-endpoint-connections-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-accept-vpc-endpoint-connections-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-create-vpc-endpoint-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-create-vpc-endpoint-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-create-vpc-endpoint-result-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-create-vpc-endpoint-result-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-create-vpc-endpoint-service-configuration-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-create-vpc-endpoint-service-configuration-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-create-vpc-endpoint-service-configuration-result-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-create-vpc-endpoint-service-configuration-result-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-delete-vpc-endpoint-service-configurations-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-delete-vpc-endpoints-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-delete-vpc-endpoints-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-describe-vpc-endpoint-connections-result-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-describe-vpc-endpoint-connections-result-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-describe-vpc-endpoint-services-result-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-describe-vpc-endpoint-services-result-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-describe-vpc-endpoints-result-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-describe-vpc-endpoints-result-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-modify-vpc-endpoint-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-modify-vpc-endpoint-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-modify-vpc-endpoint-service-configuration-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-modify-vpc-endpoint-service-permissions-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-reject-vpc-endpoint-connections-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-reject-vpc-endpoint-connections-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-service-configuration-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-service-configuration-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-service-detail-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-service-detail-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-vpc-endpoint-connection-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-vpc-endpoint-connection-example.json
- group: build
  href: https://artifacts.apis.io/amazon-privatelink/examples/amazon-privatelink-vpc-endpoint-example.json
  title: ''
  type: Examples
  url: examples/amazon-privatelink-vpc-endpoint-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: commercial
  href: https://artifacts.apis.io/amazon-privatelink/terms/amazon-privatelink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-privatelink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-privatelink/compliance/amazon-privatelink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-privatelink-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-privatelink/eligibility/amazon-privatelink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-privatelink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-privatelink/ai-preferences/amazon-privatelink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-privatelink-ai-preferences.yml
created: '2026-03-16'
description: AWS PrivateLink provides private connectivity between virtual private clouds (VPCs), AWS services, and your on-premises networks without exposing your traffic to the public internet. It makes it easy to connect services across different accounts and VPCs to simplify your network architecture while maintaining security and compliance.
examples:
- key_count: 2
  name: Amazon PrivateLink Accept Vpc Endpoint Connections Request Example
  slug: amazon-privatelink-accept-vpc-endpoint-connections-request-example
- key_count: 7
  name: Amazon PrivateLink Create Vpc Endpoint Request Example
  slug: amazon-privatelink-create-vpc-endpoint-request-example
- key_count: 1
  name: Amazon PrivateLink Create Vpc Endpoint Result Example
  slug: amazon-privatelink-create-vpc-endpoint-result-example
- key_count: 4
  name: Amazon PrivateLink Create Vpc Endpoint Service Configuration Request Example
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-request-example
- key_count: 1
  name: Amazon PrivateLink Create Vpc Endpoint Service Configuration Result Example
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-result-example
- key_count: 1
  name: Amazon PrivateLink Delete Vpc Endpoint Service Configurations Request Example
  slug: amazon-privatelink-delete-vpc-endpoint-service-configurations-request-example
- key_count: 1
  name: Amazon PrivateLink Delete Vpc Endpoints Request Example
  slug: amazon-privatelink-delete-vpc-endpoints-request-example
- key_count: 2
  name: Amazon PrivateLink Describe Vpc Endpoint Connections Result Example
  slug: amazon-privatelink-describe-vpc-endpoint-connections-result-example
- key_count: 3
  name: Amazon PrivateLink Describe Vpc Endpoint Services Result Example
  slug: amazon-privatelink-describe-vpc-endpoint-services-result-example
- key_count: 2
  name: Amazon PrivateLink Describe Vpc Endpoints Result Example
  slug: amazon-privatelink-describe-vpc-endpoints-result-example
- key_count: 3
  name: Amazon PrivateLink Modify Vpc Endpoint Request Example
  slug: amazon-privatelink-modify-vpc-endpoint-request-example
- key_count: 3
  name: Amazon PrivateLink Modify Vpc Endpoint Service Configuration Request Example
  slug: amazon-privatelink-modify-vpc-endpoint-service-configuration-request-example
- key_count: 3
  name: Amazon PrivateLink Modify Vpc Endpoint Service Permissions Request Example
  slug: amazon-privatelink-modify-vpc-endpoint-service-permissions-request-example
- key_count: 2
  name: Amazon PrivateLink Reject Vpc Endpoint Connections Request Example
  slug: amazon-privatelink-reject-vpc-endpoint-connections-request-example
- key_count: 8
  name: Amazon PrivateLink Service Configuration Example
  slug: amazon-privatelink-service-configuration-example
- key_count: 8
  name: Amazon PrivateLink Service Detail Example
  slug: amazon-privatelink-service-detail-example
- key_count: 5
  name: Amazon PrivateLink Vpc Endpoint Connection Example
  slug: amazon-privatelink-vpc-endpoint-connection-example
- key_count: 9
  name: Amazon PrivateLink Vpc Endpoint Example
  slug: amazon-privatelink-vpc-endpoint-example
features:
- description: Connect to AWS services and endpoint services without using public IP addresses or internet gateways.
  name: Private VPC Endpoints
- description: Expose services running in your VPC to other VPCs and accounts using Network Load Balancers.
  name: VPC Endpoint Services
- description: Elastic network interfaces with private IP addresses that serve as entry points for supported services.
  name: Interface Endpoints
- description: Route table targets for S3 and DynamoDB traffic without using internet gateways.
  name: Gateway Endpoints
- description: Enable service consumers in other AWS accounts to access your endpoint services privately.
  name: Cross-Account Connectivity
- description: Control which service consumers can connect to your endpoint service with acceptance required settings.
  name: Acceptance Control
- description: Configure private DNS names for interface endpoints to simplify connectivity without code changes.
  name: Private DNS
- description: Control access to services through endpoint policy documents for fine-grained access control.
  name: Endpoint Policies
finops:
- has_sources: true
  method: derived
  name: Amazon PrivateLink Finops
  primary_unit: gb of data processed
  service_category: ''
  slug: amazon-privatelink-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: PrivateLink endpoints live in VPC subnets and use VPC security groups for access control.
  name: AWS VPC
- description: Access endpoint services from on-premises via Direct Connect without internet routing.
  name: AWS Direct Connect
- description: Combine PrivateLink with Site-to-Site VPN for private access from on-premises.
  name: AWS VPN
- description: Back endpoint services with NLBs for high availability and automatic scaling.
  name: AWS Network Load Balancer
- description: Subscribe to AWS Marketplace services and connect privately using PrivateLink.
  name: AWS Marketplace
json_schemas:
- name: AcceptVpcEndpointConnectionsRequest
  property_count: 2
  slug: amazon-privatelink-accept-vpc-endpoint-connections-request
- name: CreateVpcEndpointRequest
  property_count: 7
  slug: amazon-privatelink-create-vpc-endpoint-request
- name: CreateVpcEndpointResult
  property_count: 1
  slug: amazon-privatelink-create-vpc-endpoint-result
- name: CreateVpcEndpointServiceConfigurationRequest
  property_count: 4
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-request
- name: CreateVpcEndpointServiceConfigurationResult
  property_count: 1
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-result
- name: DeleteVpcEndpointServiceConfigurationsRequest
  property_count: 1
  slug: amazon-privatelink-delete-vpc-endpoint-service-configurations-request
- name: DeleteVpcEndpointsRequest
  property_count: 1
  slug: amazon-privatelink-delete-vpc-endpoints-request
- name: DescribeVpcEndpointConnectionsResult
  property_count: 2
  slug: amazon-privatelink-describe-vpc-endpoint-connections-result
- name: DescribeVpcEndpointServicesResult
  property_count: 3
  slug: amazon-privatelink-describe-vpc-endpoint-services-result
- name: DescribeVpcEndpointsResult
  property_count: 2
  slug: amazon-privatelink-describe-vpc-endpoints-result
- name: ModifyVpcEndpointRequest
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-request
- name: ModifyVpcEndpointServiceConfigurationRequest
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-service-configuration-request
- name: ModifyVpcEndpointServicePermissionsRequest
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-service-permissions-request
- name: RejectVpcEndpointConnectionsRequest
  property_count: 2
  slug: amazon-privatelink-reject-vpc-endpoint-connections-request
- name: ServiceConfiguration
  property_count: 8
  slug: amazon-privatelink-service-configuration
- name: ServiceDetail
  property_count: 8
  slug: amazon-privatelink-service-detail
- name: VpcEndpointConnection
  property_count: 5
  slug: amazon-privatelink-vpc-endpoint-connection
- name: VpcEndpoint
  property_count: 9
  slug: amazon-privatelink-vpc-endpoint
json_structures:
- name: Amazon PrivateLink Accept Vpc Endpoint Connections Request Structure
  property_count: 2
  slug: amazon-privatelink-accept-vpc-endpoint-connections-request-structure
- name: Amazon PrivateLink Create Vpc Endpoint Request Structure
  property_count: 7
  slug: amazon-privatelink-create-vpc-endpoint-request-structure
- name: Amazon PrivateLink Create Vpc Endpoint Result Structure
  property_count: 1
  slug: amazon-privatelink-create-vpc-endpoint-result-structure
- name: Amazon PrivateLink Create Vpc Endpoint Service Configuration Request Structure
  property_count: 4
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-request-structure
- name: Amazon PrivateLink Create Vpc Endpoint Service Configuration Result Structure
  property_count: 1
  slug: amazon-privatelink-create-vpc-endpoint-service-configuration-result-structure
- name: Amazon PrivateLink Delete Vpc Endpoint Service Configurations Request Structure
  property_count: 1
  slug: amazon-privatelink-delete-vpc-endpoint-service-configurations-request-structure
- name: Amazon PrivateLink Delete Vpc Endpoints Request Structure
  property_count: 1
  slug: amazon-privatelink-delete-vpc-endpoints-request-structure
- name: Amazon PrivateLink Describe Vpc Endpoint Connections Result Structure
  property_count: 2
  slug: amazon-privatelink-describe-vpc-endpoint-connections-result-structure
- name: Amazon PrivateLink Describe Vpc Endpoint Services Result Structure
  property_count: 3
  slug: amazon-privatelink-describe-vpc-endpoint-services-result-structure
- name: Amazon PrivateLink Describe Vpc Endpoints Result Structure
  property_count: 2
  slug: amazon-privatelink-describe-vpc-endpoints-result-structure
- name: Amazon PrivateLink Modify Vpc Endpoint Request Structure
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-request-structure
- name: Amazon PrivateLink Modify Vpc Endpoint Service Configuration Request Structure
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-service-configuration-request-structure
- name: Amazon PrivateLink Modify Vpc Endpoint Service Permissions Request Structure
  property_count: 3
  slug: amazon-privatelink-modify-vpc-endpoint-service-permissions-request-structure
- name: Amazon PrivateLink Reject Vpc Endpoint Connections Request Structure
  property_count: 2
  slug: amazon-privatelink-reject-vpc-endpoint-connections-request-structure
- name: Amazon PrivateLink Service Configuration Structure
  property_count: 8
  slug: amazon-privatelink-service-configuration-structure
- name: Amazon PrivateLink Service Detail Structure
  property_count: 8
  slug: amazon-privatelink-service-detail-structure
- name: Amazon PrivateLink Vpc Endpoint Connection Structure
  property_count: 5
  slug: amazon-privatelink-vpc-endpoint-connection-structure
- name: Amazon PrivateLink Vpc Endpoint Structure
  property_count: 9
  slug: amazon-privatelink-vpc-endpoint-structure
jsonld:
- class_count: 18
  name: Amazon Privatelink Context
  property_count: 34
  slug: amazon-privatelink-context
layout: provider
modified: '2026-11-11'
name: Amazon PrivateLink
nav: Providers
network: true
overview: 'Amazon PrivateLink is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Endpoint Connections API, Endpoint Services API, Principals API, and 1 more. Tagged areas include Amazon Web Services, Networking, Private Connectivity, Security, and VPC.


  The Amazon PrivateLink catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon PrivateLink''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, developer portal, documentation, and 96 more developer resources.'
plans:
- name: Amazon PrivateLink Plans Pricing
  plan_count: 6
  slug: amazon-privatelink-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 11
  name: Amazon PrivateLink Rate Limits
  slug: amazon-privatelink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon PrivateLink — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-privatelink-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon PrivateLink API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-privatelink-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon PrivateLink API Rules
  rule_count: 22
  severity_counts:
    error: 12
    hint: 0
    info: 0
    warn: 10
  slug: amazon-privatelink-spectral-rules
score:
  band: strong
  composite: 65.2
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
    base: 62.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 34.5
    developer_ergonomics: 66.3
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/amazon-privatelink/amazon-privatelink-2026-06-20T171800.png
security:
- kind: authentication
  name: Amazon PrivateLink Authentication
  slug: amazon-privatelink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon PrivateLink Domain Security
  slug: amazon-privatelink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon PrivateLink Vulnerability Disclosure
  slug: amazon-privatelink-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon PrivateLink Trust Center
  slug: amazon-privatelink-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-privatelink
tags:
- Amazon Web Services
- Networking
- Private Connectivity
- Security
- VPC
- Zero Trust
- Endpoint Services
use_cases:
- description: Deliver SaaS services to customers privately without internet exposure using PrivateLink.
  name: SaaS Service Delivery
- description: Enable microservices in different VPCs or accounts to communicate privately.
  name: Microservices Private Connectivity
- description: Meet compliance requirements by keeping data transfer off the public internet.
  name: Regulatory Compliance
- description: Connect to marketplace services and partner APIs without public internet routing.
  name: Third-Party Service Integration
- description: Access AWS services from on-premises networks via VPN or Direct Connect without public endpoints.
  name: On-Premises Private Access
website: https://aws.amazon.com/privatelink/
---
