---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: half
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 4
  name: Amazon Shield Agentic Access
  operation_count: 37
  slug: amazon-shield-agentic-access
  summary_line: 37 operations · 31 acting · 4 human-in-the-loop
api_count: 5
apis:
- baseURL: https://shield.amazonaws.com
  baseurl_source: declared
  description: The Amazon Shield REST API API from Amazon Shield — 1 operation(s) for amazon shield rest api.
  name: Amazon Shield Amazon Shield REST API
  phrasing_intents:
  - id: CreateProtection
    intent: Enable Shield Advanced for a resource
    question: How do I enable Shield Advanced for a CloudFront distribution or load balancer?
  - id: DescribeProtection
    intent: Get details of a Shield Advanced protection
    question: What are the details of a Shield Advanced protection on a resource?
  - id: ListProtections
    intent: List Shield Advanced protections
    question: Which resources have Shield Advanced protection?
  - id: CreateProtectionGroup
    intent: Group protected resources for collective detection
    question: How do I group protected resources so Shield Advanced detects attacks on them collectively?
  - id: CreateSubscription
    intent: Activate Shield Advanced for an account
    question: How do I turn on Shield Advanced protection for my AWS account?
  - id: DescribeSubscription
    intent: View an account's Shield Advanced subscription
    question: What are the details of my account's Shield Advanced subscription?
  - id: DescribeAttack
    intent: Get details of a DDoS attack
    question: What happened during a DDoS attack on my Shield-protected resources?
  phrasing_ops: 7
  slug: amazon-shield-amazon-shield-rest-api-api
- baseURL: https://shield.amazonaws.com
  baseurl_source: declared
  description: The Shield Application Layer Automatic Response API from Amazon Shield — 3 operation(s) for shield application layer automatic response.
  name: Amazon Shield Shield Application Layer Automatic Response API
  phrasing_intents:
  - id: DisableApplicationLayerAutomaticResponse
    intent: Turn off automatic DDoS protection
    question: How do I stop Shield Advanced from creating WAF rules for a CloudFront distribution?
  - id: EnableApplicationLayerAutomaticResponse
    intent: Turn on automatic DDoS protection
    question: How do I enable automatic WAF rule creation for a CloudFront distribution?
  - id: UpdateApplicationLayerAutomaticResponse
    intent: Update automatic DDoS protection settings
    question: How do I change the automatic DDoS protection action on a resource?
  phrasing_ops: 3
  slug: amazon-shield-application-layer-automatic-response-api
- baseURL: https://shield.amazonaws.com
  baseurl_source: declared
  description: The Shield Operations API from Amazon Shield — 19 operation(s) for shield operations.
  name: Amazon Shield Shield Operations API
  phrasing_intents:
  - id: AssociateDRTLogBucket
    intent: Authorize the SRT to read my logs
    question: How do I let the Shield Response Team read my Application Load Balancer access logs?
  - id: DisassociateDRTLogBucket
    intent: Stop the SRT reading my logs
    question: How do I revoke the SRT's access to an S3 bucket I shared?
  - id: AssociateDRTRole
    intent: Authorize the SRT to access my account
    question: How do I let the Shield Response Team inspect my WAF rules during an attack?
  - id: DisassociateDRTRole
    intent: Remove Shield Response Team access to my account
    question: How do I stop the Shield Response Team from accessing my account?
  - id: AssociateHealthCheck
    intent: Add health-based detection to a protection
    question: How do I use Route 53 health checks to improve attack detection for a resource?
  - id: DisassociateHealthCheck
    intent: Remove health-based detection from a protection
    question: How do I stop using a Route 53 health check for attack detection on a resource?
  - id: AssociateProactiveEngagementDetails
    intent: Set the SRT emergency contact list
    question: How do I add emergency contacts so the Shield Response Team can reach me?
  - id: DeleteProtection
    intent: Delete a Shield Advanced protection
    question: How do I remove Shield Advanced protection from a resource?
  phrasing_ops: 19
  slug: amazon-shield-operations-api
- baseURL: https://shield.amazonaws.com
  baseurl_source: declared
  description: The Shield Protection Group API from Amazon Shield — 4 operation(s) for shield protection group.
  name: Amazon Shield Shield Protection Group API
  phrasing_intents:
  - id: CreateProtectionGroup
    intent: Group protected resources for detection
    question: How do I group several protected resources so Shield detects attacks on them as one?
  - id: DeleteProtectionGroup
    intent: Delete a protection group
    question: How do I remove a protection group I no longer need?
  - id: DescribeProtectionGroup
    intent: Describe a protection group
    question: What aggregation, pattern and members does a protection group have?
  - id: ListProtectionGroups
    intent: List protection groups
    question: Which protection groups exist in my account?
  - id: UpdateProtectionGroup
    intent: Update a protection group
    question: How do I change the aggregation or pattern of an existing protection group?
  phrasing_ops: 5
  slug: amazon-shield-protection-group-api
- baseURL: https://shield.amazonaws.com
  baseurl_source: declared
  description: The Shield Resource API from Amazon Shield — 3 operation(s) for shield resource.
  name: Amazon Shield Shield Resource API
  phrasing_intents:
  - id: ListResourcesInProtectionGroup
    intent: List resources in a Shield protection group
    question: Which resources are protected by a Shield protection group?
  - id: TagResource
    intent: Tag a Shield resource
    question: How do I tag a Shield resource for cost allocation?
  - id: UntagResource
    intent: Remove tags from a Shield resource
    question: Can I remove tags from a Shield resource?
  phrasing_ops: 3
  slug: amazon-shield-resource-api
artifact_total: 108
collections:
- collection_type: postman
  name: Amazon Shield REST Amazon Shield REST API API
  slug: postman-amazon-shield-amazon-shield-rest-api-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #CreateProtectionGroup API'
  slug: postman-amazon-shield-createprotectiongroup-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #CreateSubscription API'
  slug: postman-amazon-shield-createsubscription-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeAttack API'
  slug: postman-amazon-shield-describeattack-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeProtection API'
  slug: postman-amazon-shield-describeprotection-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeSubscription API'
  slug: postman-amazon-shield-describesubscription-api
- collection_type: postman
  name: 'Amazon Shield REST Amazon Shield REST API #ListProtections API'
  slug: postman-amazon-shield-listprotections-api
- collection_type: open
  name: Amazon Shield REST Amazon Shield REST API API
  slug: open-amazon-shield-amazon-shield-rest-api-api
- collection_type: open
  name: Amazon Shield REST API
  slug: open-amazon-shield-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #CreateProtectionGroup API'
  slug: open-amazon-shield-createprotectiongroup-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #CreateSubscription API'
  slug: open-amazon-shield-createsubscription-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeAttack API'
  slug: open-amazon-shield-describeattack-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeProtection API'
  slug: open-amazon-shield-describeprotection-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #DescribeSubscription API'
  slug: open-amazon-shield-describesubscription-api
- collection_type: open
  name: 'Amazon Shield REST Amazon Shield REST API #ListProtections API'
  slug: open-amazon-shield-listprotections-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-shield/rules/amazon-shield-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-shield-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/rules/amazon-shield-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-shield-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/rules/amazon-shield-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-shield-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/vocabulary/amazon-shield-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-shield-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/data-model/amazon-shield-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-shield-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-shield/cli/amazon-shield-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-shield-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/conventions/amazon-shield-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-shield-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  href: https://artifacts.apis.io/amazon-shield/lifecycle/amazon-shield-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-shield-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/lifecycle/amazon-shield-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-shield-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/errors/amazon-shield-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-shield-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/conformance/amazon-shield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-shield-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-shield/llms/amazon-shield-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-shield-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-shield/well-known/amazon-shield-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-shield-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-shield/well-known/amazon-shield-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-shield-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-shield/hosts/amazon-shield-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-shield-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-shield/vendors/amazon-shield-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-shield-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-shield/packages/amazon-shield-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-shield-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-shield/packages/amazon-shield-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-shield-packages.yml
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
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-shield/plans/amazon-shield-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-shield-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-shield/rate-limits/amazon-shield-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-shield-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-shield/finops/amazon-shield-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-shield-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/shield/
- group: other
  href: https://artifacts.apis.io/amazon-shield/capabilities/amazon-shield-capability-edges.yml
  title: Amazon Shield Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-shield-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-shield/overview
- group: agent
  href: https://artifacts.apis.io/amazon-shield/agentic-access/amazon-shield-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-shield-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-shield/security/amazon-shield-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-shield-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-shield/security/amazon-shield-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-shield-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-shield/security/amazon-shield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-shield-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-shield/authentication/amazon-shield-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-shield-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/shield/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/waf/latest/developerguide/shield-chapter.html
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
  url: https://console.aws.amazon.com/wafv2/shieldv2
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-ld/amazon-shield-context-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-shield-context-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-ld/amazon-shield-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-shield-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-attack-detail-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-attack-detail-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-create-protection-group-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-create-protection-group-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-create-protection-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-create-protection-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-create-protection-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-create-protection-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-describe-attack-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-describe-attack-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-describe-attack-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-describe-attack-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-describe-protection-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-describe-protection-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-describe-protection-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-describe-protection-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-list-protections-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-list-protections-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-list-protections-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-list-protections-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-mitigation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-mitigation-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-protection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-protection-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-summarized-counter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-summarized-counter-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-api-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-api-tag-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-shield/json-schema/amazon-shield-protection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-shield-protection-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-attack-detail-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-attack-detail-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-create-protection-group-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-create-protection-group-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-create-protection-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-create-protection-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-create-protection-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-create-protection-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-describe-attack-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-describe-attack-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-describe-attack-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-describe-attack-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-describe-protection-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-describe-protection-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-describe-protection-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-describe-protection-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-list-protections-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-list-protections-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-list-protections-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-list-protections-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-mitigation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-mitigation-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-protection-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-protection-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-summarized-counter-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-summarized-counter-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-api-tag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-api-tag-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/json-structure/amazon-shield-protection-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-shield-protection-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-attack-detail-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-attack-detail-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-create-protection-group-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-create-protection-group-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-create-protection-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-create-protection-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-create-protection-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-create-protection-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-describe-attack-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-describe-attack-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-describe-attack-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-describe-attack-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-describe-protection-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-describe-protection-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-describe-protection-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-describe-protection-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-list-protections-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-list-protections-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-list-protections-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-list-protections-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-mitigation-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-mitigation-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-protection-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-protection-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-summarized-counter-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-summarized-counter-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-api-tag-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-api-tag-example.json
- group: build
  href: https://artifacts.apis.io/amazon-shield/examples/amazon-shield-protection-example.json
  title: ''
  type: Examples
  url: examples/amazon-shield-protection-example.json
- group: design
  href: https://artifacts.apis.io/amazon-shield/rules/amazon-shield-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-shield-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-shield/vocabulary/amazon-shield-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-shield-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-shield/openapi/_superseded/amazon-shield-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-shield-api-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-shield/terms/amazon-shield-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-shield-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-shield/privacy/amazon-shield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-shield-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-shield/compliance/amazon-shield-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-shield-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-shield/eligibility/amazon-shield-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-shield-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-shield/ai-preferences/amazon-shield-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-shield-ai-preferences.yml
created: '2024-01-15'
description: AWS Shield is a managed Distributed Denial of Service (DDoS) protection service that safeguards applications running on AWS. It provides always-on detection and automatic inline mitigations that minimize application downtime and latency, with two tiers of protection - Shield Standard for automatic defense against common attacks and Shield Advanced for enhanced detection and 24/7 access to the DDoS Response Team.
examples:
- key_count: 6
  name: Amazon Shield Api Attack Detail Example
  slug: amazon-shield-api-attack-detail-example
- key_count: 5
  name: Amazon Shield Api Create Protection Group Request Example
  slug: amazon-shield-api-create-protection-group-request-example
- key_count: 3
  name: Amazon Shield Api Create Protection Request Example
  slug: amazon-shield-api-create-protection-request-example
- key_count: 1
  name: Amazon Shield Api Create Protection Response Example
  slug: amazon-shield-api-create-protection-response-example
- key_count: 1
  name: Amazon Shield Api Describe Attack Request Example
  slug: amazon-shield-api-describe-attack-request-example
- key_count: 1
  name: Amazon Shield Api Describe Attack Response Example
  slug: amazon-shield-api-describe-attack-response-example
- key_count: 2
  name: Amazon Shield Api Describe Protection Request Example
  slug: amazon-shield-api-describe-protection-request-example
- key_count: 1
  name: Amazon Shield Api Describe Protection Response Example
  slug: amazon-shield-api-describe-protection-response-example
- key_count: 2
  name: Amazon Shield Api List Protections Request Example
  slug: amazon-shield-api-list-protections-request-example
- key_count: 2
  name: Amazon Shield Api List Protections Response Example
  slug: amazon-shield-api-list-protections-response-example
- key_count: 1
  name: Amazon Shield Api Mitigation Example
  slug: amazon-shield-api-mitigation-example
- key_count: 5
  name: Amazon Shield Api Protection Example
  slug: amazon-shield-api-protection-example
- key_count: 6
  name: Amazon Shield Api Summarized Counter Example
  slug: amazon-shield-api-summarized-counter-example
- key_count: 2
  name: Amazon Shield Api Tag Example
  slug: amazon-shield-api-tag-example
- key_count: 7
  name: Amazon Shield Protection Example
  slug: amazon-shield-protection-example
finops:
- has_sources: true
  method: derived
  name: Amazon Shield Finops
  primary_unit: payer account
  service_category: ''
  slug: amazon-shield-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AttackDetail
  property_count: 6
  slug: amazon-shield-api-attack-detail
- name: CreateProtectionGroupRequest
  property_count: 5
  slug: amazon-shield-api-create-protection-group-request
- name: CreateProtectionRequest
  property_count: 3
  slug: amazon-shield-api-create-protection-request
- name: CreateProtectionResponse
  property_count: 1
  slug: amazon-shield-api-create-protection-response
- name: DescribeAttackRequest
  property_count: 1
  slug: amazon-shield-api-describe-attack-request
- name: DescribeAttackResponse
  property_count: 1
  slug: amazon-shield-api-describe-attack-response
- name: DescribeProtectionRequest
  property_count: 2
  slug: amazon-shield-api-describe-protection-request
- name: DescribeProtectionResponse
  property_count: 1
  slug: amazon-shield-api-describe-protection-response
- name: ListProtectionsRequest
  property_count: 2
  slug: amazon-shield-api-list-protections-request
- name: ListProtectionsResponse
  property_count: 2
  slug: amazon-shield-api-list-protections-response
- name: Mitigation
  property_count: 1
  slug: amazon-shield-api-mitigation
- name: Protection
  property_count: 5
  slug: amazon-shield-api-protection
- name: SummarizedCounter
  property_count: 6
  slug: amazon-shield-api-summarized-counter
- name: Tag
  property_count: 2
  slug: amazon-shield-api-tag
- name: AssociateDRTRoleRequest
  property_count: 1
  slug: amazon-shield-associate-drtrole-request
- name: AssociateProactiveEngagementDetailsRequest
  property_count: 1
  slug: amazon-shield-associate-proactive-engagement-details-request
- name: CreateProtectionGroupRequest
  property_count: 6
  slug: amazon-shield-create-protection-group-request
- name: CreateProtectionRequest
  property_count: 3
  slug: amazon-shield-create-protection-request
- name: CreateProtectionResponse
  property_count: 1
  slug: amazon-shield-create-protection-response
- name: DeleteProtectionGroupRequest
  property_count: 1
  slug: amazon-shield-delete-protection-group-request
- name: DescribeProtectionGroupRequest
  property_count: 1
  slug: amazon-shield-describe-protection-group-request
- name: DescribeProtectionRequest
  property_count: 2
  slug: amazon-shield-describe-protection-request
- name: DisableApplicationLayerAutomaticResponseRequest
  property_count: 1
  slug: amazon-shield-disable-application-layer-automatic-response-request
- name: DisableApplicationLayerAutomaticResponseResponse
  property_count: 0
  slug: amazon-shield-disable-application-layer-automatic-response-response
- name: EnableApplicationLayerAutomaticResponseRequest
  property_count: 2
  slug: amazon-shield-enable-application-layer-automatic-response-request
- name: EnableApplicationLayerAutomaticResponseResponse
  property_count: 0
  slug: amazon-shield-enable-application-layer-automatic-response-response
- name: ListAttacksRequest
  property_count: 5
  slug: amazon-shield-list-attacks-request
- name: ListAttacksResponse
  property_count: 2
  slug: amazon-shield-list-attacks-response
- name: ListProtectionGroupsRequest
  property_count: 3
  slug: amazon-shield-list-protection-groups-request
- name: ListProtectionGroupsResponse
  property_count: 2
  slug: amazon-shield-list-protection-groups-response
- name: ListProtectionsRequest
  property_count: 3
  slug: amazon-shield-list-protections-request
- name: ListProtectionsResponse
  property_count: 2
  slug: amazon-shield-list-protections-response
- name: ListResourcesInProtectionGroupRequest
  property_count: 3
  slug: amazon-shield-list-resources-in-protection-group-request
- name: ListResourcesInProtectionGroupResponse
  property_count: 2
  slug: amazon-shield-list-resources-in-protection-group-response
- name: Amazon Shield Protection
  property_count: 7
  slug: amazon-shield-protection
- name: TagResourceRequest
  property_count: 2
  slug: amazon-shield-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-shield-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-shield-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-shield-untag-resource-response
- name: UpdateApplicationLayerAutomaticResponseRequest
  property_count: 2
  slug: amazon-shield-update-application-layer-automatic-response-request
- name: UpdateApplicationLayerAutomaticResponseResponse
  property_count: 0
  slug: amazon-shield-update-application-layer-automatic-response-response
- name: UpdateEmergencyContactSettingsRequest
  property_count: 1
  slug: amazon-shield-update-emergency-contact-settings-request
- name: UpdateProtectionGroupRequest
  property_count: 5
  slug: amazon-shield-update-protection-group-request
- name: UpdateSubscriptionRequest
  property_count: 1
  slug: amazon-shield-update-subscription-request
json_structures:
- name: Amazon Shield Api Attack Detail Structure
  property_count: 6
  slug: amazon-shield-api-attack-detail-structure
- name: Amazon Shield Api Create Protection Group Request Structure
  property_count: 5
  slug: amazon-shield-api-create-protection-group-request-structure
- name: Amazon Shield Api Create Protection Request Structure
  property_count: 3
  slug: amazon-shield-api-create-protection-request-structure
- name: Amazon Shield Api Create Protection Response Structure
  property_count: 1
  slug: amazon-shield-api-create-protection-response-structure
- name: Amazon Shield Api Describe Attack Request Structure
  property_count: 1
  slug: amazon-shield-api-describe-attack-request-structure
- name: Amazon Shield Api Describe Attack Response Structure
  property_count: 1
  slug: amazon-shield-api-describe-attack-response-structure
- name: Amazon Shield Api Describe Protection Request Structure
  property_count: 2
  slug: amazon-shield-api-describe-protection-request-structure
- name: Amazon Shield Api Describe Protection Response Structure
  property_count: 1
  slug: amazon-shield-api-describe-protection-response-structure
- name: Amazon Shield Api List Protections Request Structure
  property_count: 2
  slug: amazon-shield-api-list-protections-request-structure
- name: Amazon Shield Api List Protections Response Structure
  property_count: 2
  slug: amazon-shield-api-list-protections-response-structure
- name: Amazon Shield Api Mitigation Structure
  property_count: 1
  slug: amazon-shield-api-mitigation-structure
- name: Amazon Shield Api Protection Structure
  property_count: 5
  slug: amazon-shield-api-protection-structure
- name: Amazon Shield Api Summarized Counter Structure
  property_count: 6
  slug: amazon-shield-api-summarized-counter-structure
- name: Amazon Shield Api Tag Structure
  property_count: 2
  slug: amazon-shield-api-tag-structure
- name: Amazon Shield Protection Structure
  property_count: 7
  slug: amazon-shield-protection-structure
jsonld:
- class_count: 14
  name: Amazon Shield Context
  property_count: 31
  slug: amazon-shield-context-context
- class_count: 0
  name: Amazon Shield Context
  property_count: 3
  slug: amazon-shield-context
layout: provider
modified: '2026-09-16'
name: Amazon Shield
nav: Providers
network: true
overview: 'Amazon Shield is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Amazon Shield REST API, Shield Application Layer Automatic Response API, Shield Operations API, and 2 more. Tagged areas include Amazon Web Services, DDoS Protection, Networking, and Security.


  The Amazon Shield catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Shield''s developer surface includes CLI, sandbox, getting-started guide, authentication, developer portal, documentation, support, and 95 more developer resources.'
plans:
- name: Amazon Shield Plans Pricing
  plan_count: 3
  slug: amazon-shield-plans-pricing
- name: Amazon Shield Price Estimates
  plan_count: 0
  slug: amazon-shield-price-estimates
random_paper: 4
rate_limits:
- limit_count: 5
  name: Amazon Shield Rate Limits
  slug: amazon-shield-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Shield — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-shield-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Shield API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-shield-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Shield API Rules
  rule_count: 24
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 15
  slug: amazon-shield-spectral-rules
score:
  band: exemplar
  composite: 75.0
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
    base: 72.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.03
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 70.9
    discoverability: 82.1
    operational_transparency: 42.9
  previous_composite: 75.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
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
screenshot: https://apis.io/screenshots/amazon-shield/amazon-shield-2026-06-20T171822.png
security:
- kind: authentication
  name: Amazon Shield Authentication
  slug: amazon-shield-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Shield Domain Security
  slug: amazon-shield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Shield Vulnerability Disclosure
  slug: amazon-shield-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Shield Trust Center
  slug: amazon-shield-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-shield
tags:
- Amazon Web Services
- DDoS Protection
- Networking
- Security
website: https://aws.amazon.com/shield/
---
