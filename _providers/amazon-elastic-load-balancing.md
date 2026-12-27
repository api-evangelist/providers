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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Amazon Elastic Load Balancing Agentic Access
  operation_count: 51
  slug: amazon-elastic-load-balancing-agentic-access
  summary_line: 51 operations · 48 acting
api_count: 11
apis:
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing listeners
  name: Amazon Elastic Load Balancing Listeners API
  phrasing_intents:
  - id: CreateListener
    intent: Create a listener on a load balancer
    question: How do I add a listener to an Application Load Balancer?
  - id: DeleteListener
    intent: Delete a load balancer listener
    question: How do I remove a listener from a load balancer?
  - id: DescribeListeners
    intent: List listeners on a load balancer
    question: Which listeners are attached to my Application Load Balancer?
  - id: ModifyListener
    intent: Change a load balancer listener
    question: How do I change the port or protocol of an existing listener?
  phrasing_ops: 4
  slug: amazon-elastic-load-balancing-listeners-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing load balancers
  name: Amazon Elastic Load Balancing Load Balancers API
  phrasing_intents:
  - id: CreateLoadBalancer
    intent: Create an Application, Network or Gateway Load Balancer
    question: How do I create an Application Load Balancer in a VPC?
  - id: DeleteLoadBalancer
    intent: Delete a load balancer
    question: How do I delete an Application Load Balancer?
  - id: DescribeLoadBalancers
    intent: List or describe load balancers
    question: Which Application Load Balancers do I have?
  - id: AttachLoadBalancerToSubnets
    intent: Add subnets to a load balancer
    question: How do I add more subnets to an existing load balancer?
  - id: DetachLoadBalancerFromSubnets
    intent: Remove subnets from a load balancer
    question: How do I remove a subnet from a load balancer?
  - id: ModifyLoadBalancerAttributes
    intent: Change a load balancer's attributes
    question: How do I change the attributes of an Application Load Balancer?
  phrasing_ops: 6
  slug: amazon-elastic-load-balancing-load-balancers-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing listener rules
  name: Amazon Elastic Load Balancing Rules API
  phrasing_intents:
  - id: CreateRule
    intent: Create a listener rule
    question: How do I add a new rule to an Application Load Balancer listener?
  - id: DeleteRule
    intent: Delete a listener rule
    question: How do I remove a listener rule I no longer need?
  - id: DescribeRules
    intent: Describe listener rules
    question: What rules are configured on my Application Load Balancer listener?
  - id: ModifyRule
    intent: Modify a listener rule
    question: How do I change the conditions or actions of an existing listener rule?
  phrasing_ops: 4
  slug: amazon-elastic-load-balancing-rules-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing target groups
  name: Amazon Elastic Load Balancing Target Groups API
  phrasing_intents:
  - id: CreateTargetGroup
    intent: Create a target group for load balancers
    question: How do I create a target group for an Application Load Balancer?
  - id: DeleteTargetGroup
    intent: Delete a target group
    question: How do I delete a target group that no action references?
  - id: DescribeTargetGroups
    intent: Describe target groups
    question: Which target groups exist in my account?
  - id: ModifyTargetGroup
    intent: Change a target group's health checks
    question: How do I change the health check path on an existing target group?
  phrasing_ops: 4
  slug: amazon-elastic-load-balancing-target-groups-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: Operations for registering and deregistering targets
  name: Amazon Elastic Load Balancing Targets API
  phrasing_intents:
  - id: DeregisterTargets
    intent: Deregister targets from a target group
    question: How do I stop a load balancer from sending traffic to a specific EC2 instance?
  - id: RegisterTargets
    intent: Register targets with a target group
    question: How do I add EC2 instances to a target group so the load balancer can route traffic to them?
  - id: DescribeTargetHealth
    intent: Check the health of targets
    question: Are my registered targets healthy, and which ones are unhealthy?
  phrasing_ops: 3
  slug: amazon-elastic-load-balancing-targets-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Listener Certificate API from Amazon Elastic Load Balancing — 3 operation(s) for elastic load balancing listener certificate.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Listener Certificate API
  phrasing_intents:
  - id: AddListenerCertificates
    intent: Add a certificate to an HTTPS/TLS listener
    question: How do I install a new SSL certificate on an HTTPS listener?
  - id: DescribeListenerCertificates
    intent: List a listener's certificates
    question: Which certificates are configured on my HTTPS listener?
  - id: RemoveListenerCertificates
    intent: Remove a certificate from an HTTPS/TLS listener
    question: How do I remove a certificate from a listener?
  phrasing_ops: 3
  slug: amazon-elastic-load-balancing-listener-certificate-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Operations API from Amazon Elastic Load Balancing — 21 operation(s) for elastic load balancing operations.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Operations API
  phrasing_intents:
  - id: ConfigureHealthCheck
    intent: Configure health checks for an EC2 instance
    question: How do I set the health check interval and threshold for my EC2 instances behind a load balancer?
  - id: ModifyLoadBalancerAttributes
    intent: Change a load balancer's attributes
    question: Can I change the cross-zone load balancing setting on a load balancer?
  - id: DeleteSharedTrustStoreAssociation
    intent: Delete a shared trust store association
    question: How do I remove a shared trust store association from a resource?
  - id: DescribeTargetHealth
    intent: Describe target health for a target group
    question: Are my targets healthy right now?
  - id: DescribeAccountLimits
    intent: Check my account's load balancer quotas
    question: What are the maximum limits on the number of load balancers I can create?
  - id: DescribeCapacityReservation
    intent: Describe a load balancer's capacity reservation
    question: Is my load balancer capacity reserved?
  - id: ModifyCapacityReservation
    intent: Modify a load balancer's capacity reservation
    question: How do I change the minimum capacity reserved for a load balancer?
  - id: DescribeListenerAttributes
    intent: Describe a listener's attributes
    question: What attributes does a listener have?
  phrasing_ops: 35
  slug: amazon-elastic-load-balancing-operations-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Tag API from Amazon Elastic Load Balancing — 3 operation(s) for elastic load balancing tag.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Tag API
  phrasing_intents:
  - id: AddTags
    intent: Add tags to load balancers and other resources
    question: How do I tag an Application Load Balancer or target group?
  - id: DescribeTags
    intent: Describe tags on load balancing resources
    question: What tags are applied to my load balancers?
  - id: RemoveTags
    intent: Remove tags from load balancers and other resources
    question: How do I remove a tag key from a load balancer?
  phrasing_ops: 3
  slug: amazon-elastic-load-balancing-tag-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Trust Store API from Amazon Elastic Load Balancing — 4 operation(s) for elastic load balancing trust store.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Trust Store API
  phrasing_intents:
  - id: CreateTrustStore
    intent: Create a trust store for mutual TLS
    question: How do I create a trust store to verify client certificates on my ALB?
  - id: DeleteTrustStore
    intent: Delete a trust store
    question: How do I delete a trust store I no longer use?
  - id: DescribeTrustStores
    intent: List or look up trust stores
    question: Which trust stores exist in my account?
  - id: ModifyTrustStore
    intent: Replace a trust store's CA certificate bundle
    question: How do I rotate the CA certificate bundle in a trust store?
  phrasing_ops: 4
  slug: amazon-elastic-load-balancing-trust-store-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Trust Store Revocation API from Amazon Elastic Load Balancing — 3 operation(s) for elastic load balancing trust store revocation.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Trust Store Revocation API
  phrasing_intents:
  - id: AddTrustStoreRevocations
    intent: Add a revocation file to a trust store
    question: How do I add a revoked certificate file to a trust store?
  - id: DescribeTrustStoreRevocations
    intent: Describe revocations in a trust store
    question: Which certificate revocations are in my trust store?
  - id: RemoveTrustStoreRevocations
    intent: Remove revocation files from a trust store
    question: How do I remove revoked certificates from a trust store?
  phrasing_ops: 3
  slug: amazon-elastic-load-balancing-trust-store-revocation-api
- baseURL: https://elasticloadbalancing.amazonaws.com
  baseurl_source: declared
  description: The Elastic Load Balancing Load Balancer Policy API from Amazon Elastic Load Balancing — 4 operation(s) for elastic load balancing load balancer policy.
  name: Amazon Elastic Load Balancing Elastic Load Balancing Load Balancer Policy API
  phrasing_intents:
  - id: CreateLoadBalancerPolicy
    intent: Create a load balancer policy
    question: How do I create a custom policy for an Application Load Balancer?
  - id: DeleteLoadBalancerPolicy
    intent: Delete a load balancer policy
    question: How do I remove a policy from a load balancer?
  - id: DescribeLoadBalancerPolicies
    intent: Describe load balancer policies
    question: What attributes does a load balancer policy have?
  - id: SetLoadBalancerPoliciesForBackendServer
    intent: Apply policies to a backend port
    question: How do I enable back-end server authentication on an instance port?
  phrasing_ops: 4
  slug: amazon-elastic-load-balancing-load-balancer-policy-api
arazzos:
- description: Create a target group and attach a host-header rule to an existing listener.
  name: Amazon Elastic Load Balancing Add a Host-Based Routing Rule
  slug: amazon-elastic-load-balancing-add-host-based-routing-rule-workflow
- description: Look up a load balancer by name and attach a new forwarding listener.
  name: Amazon Elastic Load Balancing Add a Listener to an Existing Load Balancer
  slug: amazon-elastic-load-balancing-add-listener-to-existing-load-balancer-workflow
- description: Attach a path-pattern fixed-response rule to a listener and confirm it.
  name: Amazon Elastic Load Balancing Add a Path-Based Maintenance Rule
  slug: amazon-elastic-load-balancing-add-path-maintenance-rule-workflow
- description: Walk a load balancer's listeners and target groups to inventory its routing.
  name: Amazon Elastic Load Balancing Audit Load Balancer Configuration
  slug: amazon-elastic-load-balancing-audit-load-balancer-configuration-workflow
- description: Resolve a load balancer by name, inventory its listeners, then delete it.
  name: Amazon Elastic Load Balancing Decommission a Load Balancer
  slug: amazon-elastic-load-balancing-decommission-load-balancer-workflow
- description: Confirm a target exists, deregister it, then poll until it has drained.
  name: Amazon Elastic Load Balancing Drain and Deregister a Target
  slug: amazon-elastic-load-balancing-drain-and-deregister-target-workflow
- description: Register a target then poll its health until it reaches the healthy state.
  name: Amazon Elastic Load Balancing Poll Target Health Until Healthy
  slug: amazon-elastic-load-balancing-poll-target-health-until-healthy-workflow
- description: Stand up an Application Load Balancer with a target group, listener, and registered targets.
  name: Amazon Elastic Load Balancing Provision an Application Load Balancer
  slug: amazon-elastic-load-balancing-provision-application-load-balancer-workflow
- description: Stand up a TCP Network Load Balancer with a target group, listener, and registered targets.
  name: Amazon Elastic Load Balancing Provision a Network Load Balancer
  slug: amazon-elastic-load-balancing-provision-network-load-balancer-workflow
- description: Create a target group, register a target, then read back its health state.
  name: Amazon Elastic Load Balancing Register Targets and Check Health
  slug: amazon-elastic-load-balancing-register-targets-and-check-health-workflow
- description: Resolve a load balancer by name and apply an attribute change.
  name: Amazon Elastic Load Balancing Tune Load Balancer Attributes
  slug: amazon-elastic-load-balancing-tune-load-balancer-attributes-workflow
artifact_total: 139
collections:
- collection_type: postman
  name: Amazon Elastic Load Balancing v2 API
  slug: postman-amazon-elastic-load-balancing
- collection_type: open
  name: Amazon Elastic Load Balancing v2 Listeners API
  slug: open-amazon-elastic-load-balancing-listeners-api
- collection_type: open
  name: Amazon Elastic Load Balancing v2 Listeners Load Balancers API
  slug: open-amazon-elastic-load-balancing-load-balancers-api
- collection_type: open
  name: Amazon Elastic Load Balancing v2 Listeners Rules API
  slug: open-amazon-elastic-load-balancing-rules-api
- collection_type: open
  name: Amazon Elastic Load Balancing v2 Listeners Target Groups API
  slug: open-amazon-elastic-load-balancing-target-groups-api
- collection_type: open
  name: Amazon Elastic Load Balancing v2 Listeners Targets API
  slug: open-amazon-elastic-load-balancing-targets-api
- collection_type: open
  name: Amazon Elastic Load Balancing v2 API
  slug: open-amazon-elastic-load-balancing
common:
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/rules/amazon-elastic-load-balancing-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elastic-load-balancing-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/rules/amazon-elastic-load-balancing-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elastic-load-balancing-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/rules/amazon-elastic-load-balancing-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-elastic-load-balancing-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/vocabulary/amazon-elastic-load-balancing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-elastic-load-balancing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/data-model/amazon-elastic-load-balancing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-elastic-load-balancing-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/cli/amazon-elastic-load-balancing-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-elastic-load-balancing-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/changelog/amazon-elastic-load-balancing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-elastic-load-balancing-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/conventions/amazon-elastic-load-balancing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-elastic-load-balancing-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/conventions/amazon-elastic-load-balancing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-elastic-load-balancing-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/lifecycle/amazon-elastic-load-balancing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-elastic-load-balancing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/errors/amazon-elastic-load-balancing-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-elastic-load-balancing-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/errors/amazon-elastic-load-balancing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-elastic-load-balancing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/conformance/amazon-elastic-load-balancing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-elastic-load-balancing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/llms/amazon-elastic-load-balancing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-elastic-load-balancing-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/well-known/amazon-elastic-load-balancing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-elastic-load-balancing-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/well-known/amazon-elastic-load-balancing-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-elastic-load-balancing-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/well-known/amazon-elastic-load-balancing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-elastic-load-balancing-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/hosts/amazon-elastic-load-balancing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-elastic-load-balancing-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/vendors/amazon-elastic-load-balancing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-elastic-load-balancing-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/packages/amazon-elastic-load-balancing-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-elastic-load-balancing-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/packages/amazon-elastic-load-balancing-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-elastic-load-balancing-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: operate
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/rate-limits/amazon-elastic-load-balancing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-elastic-load-balancing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/finops/amazon-elastic-load-balancing-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-elastic-load-balancing-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/elasticloadbalancing/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/plans/amazon-elastic-load-balancing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-elastic-load-balancing-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/elasticloadbalancing/
- group: other
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/capabilities/amazon-elastic-load-balancing-capability-edges.yml
  title: Amazon Elastic Load Balancing Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-elastic-load-balancing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/agentic-access/amazon-elastic-load-balancing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-elastic-load-balancing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/security/amazon-elastic-load-balancing-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-elastic-load-balancing-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/security/amazon-elastic-load-balancing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-elastic-load-balancing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/security/amazon-elastic-load-balancing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-elastic-load-balancing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/authentication/amazon-elastic-load-balancing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-elastic-load-balancing-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-elastic-load-balancing/overview
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-add-host-based-routing-rule-workflow.yml
  title: Amazon Elastic Load Balancing Add a Host-Based Routing Rule
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-add-host-based-routing-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-add-listener-to-existing-load-balancer-workflow.yml
  title: Amazon Elastic Load Balancing Add a Listener to an Existing Load Balancer
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-add-listener-to-existing-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-add-path-maintenance-rule-workflow.yml
  title: Amazon Elastic Load Balancing Add a Path-Based Maintenance Rule
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-add-path-maintenance-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-audit-load-balancer-configuration-workflow.yml
  title: Amazon Elastic Load Balancing Audit Load Balancer Configuration
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-audit-load-balancer-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-decommission-load-balancer-workflow.yml
  title: Amazon Elastic Load Balancing Decommission a Load Balancer
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-decommission-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-drain-and-deregister-target-workflow.yml
  title: Amazon Elastic Load Balancing Drain and Deregister a Target
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-drain-and-deregister-target-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-poll-target-health-until-healthy-workflow.yml
  title: Amazon Elastic Load Balancing Poll Target Health Until Healthy
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-poll-target-health-until-healthy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-provision-application-load-balancer-workflow.yml
  title: Amazon Elastic Load Balancing Provision an Application Load Balancer
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-provision-application-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-provision-network-load-balancer-workflow.yml
  title: Amazon Elastic Load Balancing Provision a Network Load Balancer
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-provision-network-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-register-targets-and-check-health-workflow.yml
  title: Amazon Elastic Load Balancing Register Targets and Check Health
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-register-targets-and-check-health-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/arazzo/amazon-elastic-load-balancing-tune-load-balancer-attributes-workflow.yml
  title: Amazon Elastic Load Balancing Tune Load Balancer Attributes
  type: Arazzo
  url: arazzo/amazon-elastic-load-balancing-tune-load-balancer-attributes-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/elasticloadbalancing/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/elasticloadbalancing/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ec2/home#LoadBalancers/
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
  type: Support
  url: https://aws.amazon.com/support/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/elasticloadbalancing/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/elasticloadbalancing
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/rules/amazon-elastic-load-balancing-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-elastic-load-balancing-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/vocabulary/amazon-elastic-load-balancing-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-elastic-load-balancing-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/terms/amazon-elastic-load-balancing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-elastic-load-balancing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/compliance/amazon-elastic-load-balancing-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-elastic-load-balancing-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-elastic-load-balancing/eligibility/amazon-elastic-load-balancing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-elastic-load-balancing-eligibility.yml
created: '2024-01-15'
description: Amazon Elastic Load Balancing automatically distributes incoming application traffic across multiple targets, such as Amazon EC2 instances, containers, IP addresses, and Lambda functions, ensuring high availability and fault tolerance for your applications.
examples:
- key_count: 5
  name: Amazon Elastic Load Balancing Action Example
  slug: amazon-elastic-load-balancing-action-example
- key_count: 1
  name: Amazon Elastic Load Balancing Create Listener Response Example
  slug: amazon-elastic-load-balancing-create-listener-response-example
- key_count: 1
  name: Amazon Elastic Load Balancing Create Load Balancer Response Example
  slug: amazon-elastic-load-balancing-create-load-balancer-response-example
- key_count: 1
  name: Amazon Elastic Load Balancing Create Rule Response Example
  slug: amazon-elastic-load-balancing-create-rule-response-example
- key_count: 1
  name: Amazon Elastic Load Balancing Create Target Group Response Example
  slug: amazon-elastic-load-balancing-create-target-group-response-example
- key_count: 2
  name: Amazon Elastic Load Balancing Describe Listeners Response Example
  slug: amazon-elastic-load-balancing-describe-listeners-response-example
- key_count: 2
  name: Amazon Elastic Load Balancing Describe Load Balancers Response Example
  slug: amazon-elastic-load-balancing-describe-load-balancers-response-example
- key_count: 2
  name: Amazon Elastic Load Balancing Describe Rules Response Example
  slug: amazon-elastic-load-balancing-describe-rules-response-example
- key_count: 2
  name: Amazon Elastic Load Balancing Describe Target Groups Response Example
  slug: amazon-elastic-load-balancing-describe-target-groups-response-example
- key_count: 1
  name: Amazon Elastic Load Balancing Describe Target Health Response Example
  slug: amazon-elastic-load-balancing-describe-target-health-response-example
- key_count: 10
  name: Amazon Elastic Load Balancing Example
  slug: amazon-elastic-load-balancing-example
- key_count: 7
  name: Amazon Elastic Load Balancing Listener Example
  slug: amazon-elastic-load-balancing-listener-example
- key_count: 10
  name: Amazon Elastic Load Balancing Load Balancer Example
  slug: amazon-elastic-load-balancing-load-balancer-example
- key_count: 5
  name: Amazon Elastic Load Balancing Rule Example
  slug: amazon-elastic-load-balancing-rule-example
- key_count: 2
  name: Amazon Elastic Load Balancing Tag Example
  slug: amazon-elastic-load-balancing-tag-example
- key_count: 10
  name: Amazon Elastic Load Balancing Target Group Example
  slug: amazon-elastic-load-balancing-target-group-example
features:
- description: HTTP/HTTPS load balancing with advanced request routing based on content
  name: Application Load Balancer
- description: Ultra-high performance TCP/UDP load balancing at OSI layer 4
  name: Network Load Balancer
- description: Distribute traffic to third-party virtual appliances for inspection
  name: Gateway Load Balancer
- description: Automatically route traffic away from unhealthy targets
  name: Health Checks
- description: Offload SSL/TLS decryption from application servers
  name: SSL/TLS Termination
finops:
- has_sources: true
  method: derived
  name: Amazon Elastic Load Balancing Finops
  primary_unit: load balancer-hour
  service_category: ''
  slug: amazon-elastic-load-balancing-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Distribute traffic across EC2 instances
  name: Amazon EC2
- description: Load balance traffic to containerized applications
  name: Amazon ECS
- description: Route HTTP requests directly to Lambda functions
  name: AWS Lambda
- description: Integrate with DNS for global traffic routing
  name: Amazon Route 53
- description: Protect applications from web exploits and bots
  name: AWS WAF
json_schemas:
- name: Action
  property_count: 5
  slug: amazon-elastic-load-balancing-action
- name: AddListenerCertificatesInput
  property_count: 2
  slug: amazon-elastic-load-balancing-add-listener-certificates-input
- name: AddListenerCertificatesOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-add-listener-certificates-output
- name: AddTagsInput
  property_count: 2
  slug: amazon-elastic-load-balancing-add-tags-input
- name: AddTagsOutput
  property_count: 0
  slug: amazon-elastic-load-balancing-add-tags-output
- name: AddTrustStoreRevocationsInput
  property_count: 2
  slug: amazon-elastic-load-balancing-add-trust-store-revocations-input
- name: AddTrustStoreRevocationsOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-add-trust-store-revocations-output
- name: CreateListenerResponse
  property_count: 1
  slug: amazon-elastic-load-balancing-create-listener-response
- name: CreateLoadBalancerPolicyInput
  property_count: 4
  slug: amazon-elastic-load-balancing-create-load-balancer-policy-input
- name: CreateLoadBalancerPolicyOutput
  property_count: 0
  slug: amazon-elastic-load-balancing-create-load-balancer-policy-output
- name: CreateLoadBalancerResponse
  property_count: 1
  slug: amazon-elastic-load-balancing-create-load-balancer-response
- name: CreateRuleResponse
  property_count: 1
  slug: amazon-elastic-load-balancing-create-rule-response
- name: CreateTargetGroupResponse
  property_count: 1
  slug: amazon-elastic-load-balancing-create-target-group-response
- name: CreateTrustStoreInput
  property_count: 5
  slug: amazon-elastic-load-balancing-create-trust-store-input
- name: CreateTrustStoreOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-create-trust-store-output
- name: DeleteLoadBalancerPolicyInput
  property_count: 2
  slug: amazon-elastic-load-balancing-delete-load-balancer-policy-input
- name: DescribeCapacityReservationOutput
  property_count: 4
  slug: amazon-elastic-load-balancing-describe-capacity-reservation-output
- name: DescribeListenerCertificatesInput
  property_count: 3
  slug: amazon-elastic-load-balancing-describe-listener-certificates-input
- name: DescribeListenerCertificatesOutput
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-listener-certificates-output
- name: DescribeListenersResponse
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-listeners-response
- name: DescribeLoadBalancerPoliciesInput
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-load-balancer-policies-input
- name: DescribeLoadBalancerPoliciesOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-describe-load-balancer-policies-output
- name: DescribeLoadBalancersResponse
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-load-balancers-response
- name: DescribeRulesResponse
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-rules-response
- name: DescribeSSLPoliciesInput
  property_count: 4
  slug: amazon-elastic-load-balancing-describe-sslpolicies-input
- name: DescribeTagsInput
  property_count: 1
  slug: amazon-elastic-load-balancing-describe-tags-input
- name: DescribeTagsOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-describe-tags-output
- name: DescribeTargetGroupsResponse
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-target-groups-response
- name: DescribeTargetHealthResponse
  property_count: 1
  slug: amazon-elastic-load-balancing-describe-target-health-response
- name: DescribeTrustStoreRevocationsInput
  property_count: 4
  slug: amazon-elastic-load-balancing-describe-trust-store-revocations-input
- name: DescribeTrustStoreRevocationsOutput
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-trust-store-revocations-output
- name: DescribeTrustStoresInput
  property_count: 4
  slug: amazon-elastic-load-balancing-describe-trust-stores-input
- name: DescribeTrustStoresOutput
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-trust-stores-output
- name: Listener
  property_count: 7
  slug: amazon-elastic-load-balancing-listener
- name: LoadBalancer
  property_count: 12
  slug: amazon-elastic-load-balancing-load-balancer
- name: ModifyCapacityReservationOutput
  property_count: 4
  slug: amazon-elastic-load-balancing-modify-capacity-reservation-output
- name: ModifyTrustStoreInput
  property_count: 4
  slug: amazon-elastic-load-balancing-modify-trust-store-input
- name: ModifyTrustStoreOutput
  property_count: 1
  slug: amazon-elastic-load-balancing-modify-trust-store-output
- name: RemoveListenerCertificatesInput
  property_count: 2
  slug: amazon-elastic-load-balancing-remove-listener-certificates-input
- name: RemoveListenerCertificatesOutput
  property_count: 0
  slug: amazon-elastic-load-balancing-remove-listener-certificates-output
- name: RemoveTagsInput
  property_count: 2
  slug: amazon-elastic-load-balancing-remove-tags-input
- name: RemoveTagsOutput
  property_count: 0
  slug: amazon-elastic-load-balancing-remove-tags-output
- name: RemoveTrustStoreRevocationsInput
  property_count: 2
  slug: amazon-elastic-load-balancing-remove-trust-store-revocations-input
- name: RemoveTrustStoreRevocationsOutput
  property_count: 0
  slug: amazon-elastic-load-balancing-remove-trust-store-revocations-output
- name: Rule
  property_count: 5
  slug: amazon-elastic-load-balancing-rule
- name: Amazon Elastic Load Balancer
  property_count: 16
  slug: amazon-elastic-load-balancing
- name: SetIpAddressTypeInput
  property_count: 2
  slug: amazon-elastic-load-balancing-set-ip-address-type-input
- name: SetLoadBalancerPoliciesForBackendServerInput
  property_count: 3
  slug: amazon-elastic-load-balancing-set-load-balancer-policies-for-backend-server-input
- name: SetSecurityGroupsInput
  property_count: 3
  slug: amazon-elastic-load-balancing-set-security-groups-input
- name: SetSubnetsInput
  property_count: 5
  slug: amazon-elastic-load-balancing-set-subnets-input
- name: Tag
  property_count: 2
  slug: amazon-elastic-load-balancing-tag
- name: TargetGroup
  property_count: 15
  slug: amazon-elastic-load-balancing-target-group
json_structures:
- name: Amazon Elastic Load Balancing Action Structure
  property_count: 5
  slug: amazon-elastic-load-balancing-action-structure
- name: Amazon Elastic Load Balancing Create Listener Response Structure
  property_count: 1
  slug: amazon-elastic-load-balancing-create-listener-response-structure
- name: Amazon Elastic Load Balancing Create Load Balancer Response Structure
  property_count: 1
  slug: amazon-elastic-load-balancing-create-load-balancer-response-structure
- name: Amazon Elastic Load Balancing Create Rule Response Structure
  property_count: 1
  slug: amazon-elastic-load-balancing-create-rule-response-structure
- name: Amazon Elastic Load Balancing Create Target Group Response Structure
  property_count: 1
  slug: amazon-elastic-load-balancing-create-target-group-response-structure
- name: Amazon Elastic Load Balancing Describe Listeners Response Structure
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-listeners-response-structure
- name: Amazon Elastic Load Balancing Describe Load Balancers Response Structure
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-load-balancers-response-structure
- name: Amazon Elastic Load Balancing Describe Rules Response Structure
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-rules-response-structure
- name: Amazon Elastic Load Balancing Describe Target Groups Response Structure
  property_count: 2
  slug: amazon-elastic-load-balancing-describe-target-groups-response-structure
- name: Amazon Elastic Load Balancing Describe Target Health Response Structure
  property_count: 1
  slug: amazon-elastic-load-balancing-describe-target-health-response-structure
- name: Amazon Elastic Load Balancing Listener Structure
  property_count: 7
  slug: amazon-elastic-load-balancing-listener-structure
- name: Amazon Elastic Load Balancing Load Balancer Structure
  property_count: 12
  slug: amazon-elastic-load-balancing-load-balancer-structure
- name: Amazon Elastic Load Balancing Rule Structure
  property_count: 5
  slug: amazon-elastic-load-balancing-rule-structure
- name: Amazon Elastic Load Balancing Structure
  property_count: 16
  slug: amazon-elastic-load-balancing-structure
- name: Amazon Elastic Load Balancing Tag Structure
  property_count: 2
  slug: amazon-elastic-load-balancing-tag-structure
- name: Amazon Elastic Load Balancing Target Group Structure
  property_count: 15
  slug: amazon-elastic-load-balancing-target-group-structure
jsonld:
- class_count: 0
  name: Amazon Elastic Load Balancing Context
  property_count: 6
  slug: amazon-elastic-load-balancing-context
layout: provider
modified: '2026-09-16'
name: Amazon Elastic Load Balancing
nav: Providers
network: true
overview: 'Amazon Elastic Load Balancing is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Listeners API, Load Balancers API, Rules API, and 8 more. Tagged areas include Amazon Web Services, High Availability, Load Balancing, Networking, and Scalability.


  The Amazon Elastic Load Balancing catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Elastic Load Balancing''s developer surface includes CLI, changelog, getting-started guide, pricing, authentication, developer portal, documentation, and 64 more developer resources.'
plans:
- name: Amazon Elastic Load Balancing Plans Pricing
  plan_count: 9
  slug: amazon-elastic-load-balancing-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Amazon Elastic Load Balancing Rate Limits
  slug: amazon-elastic-load-balancing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon Elastic Load Balancing — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-elastic-load-balancing-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon Elastic Load Balancing API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: amazon-elastic-load-balancing-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Elastic Load Balancing API Rules
  rule_count: 26
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 14
  slug: amazon-elastic-load-balancing-spectral-rules
score:
  band: exemplar
  composite: 75.9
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
    base: 73.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.91
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 79.1
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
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
screenshot: https://apis.io/screenshots/amazon-elastic-load-balancing/amazon-elastic-load-balancing-2026-06-20T171649.png
security:
- kind: authentication
  name: Amazon Elastic Load Balancing Authentication
  slug: amazon-elastic-load-balancing-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Elastic Load Balancing Domain Security
  slug: amazon-elastic-load-balancing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Elastic Load Balancing Vulnerability Disclosure
  slug: amazon-elastic-load-balancing-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Elastic Load Balancing Trust Center
  slug: amazon-elastic-load-balancing-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-elastic-load-balancing
tags:
- Amazon Web Services
- High Availability
- Load Balancing
- Networking
- Scalability
use_cases:
- description: Distribute HTTP/HTTPS traffic across multiple web servers
  name: Web Application Load Balancing
- description: Route requests to different microservices based on URL paths or headers
  name: Microservices Routing
- description: Load balance traffic to ECS containers and Kubernetes pods
  name: Container Load Balancing
- description: Distribute global traffic across multiple AWS regions
  name: Multi-Region Traffic Management
website: https://aws.amazon.com/elasticloadbalancing/
---
