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
  band: agent-native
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Amazon Route 53 Agentic Access
  operation_count: 75
  slug: amazon-route-53-agentic-access
  summary_line: 75 operations · 33 acting · 1 human-in-the-loop
api_count: 15
apis:
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: Operations for managing health checks.
  name: Amazon Route 53 Health Checks API
  phrasing_intents:
  - id: CreateHealthCheck
    intent: Create a health check
    question: How do I monitor a website's availability with a Route 53 health check?
  - id: ListHealthChecks
    intent: List health checks
    question: Which health checks are configured in my Route 53 account?
  - id: DeleteHealthCheck
    intent: Delete a health check
    question: How do I remove a health check I no longer need?
  - id: GetHealthCheck
    intent: Get a health check
    question: What settings does a particular health check use?
  - id: UpdateHealthCheck
    intent: Update a health check
    question: Can I change the port or IP address a health check checks?
  phrasing_ops: 5
  slug: amazon-route-53-health-checks-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: Operations for managing DNS hosted zones.
  name: Amazon Route 53 Hosted Zones API
  phrasing_intents:
  - id: CreateHostedZone
    intent: Create a hosted zone
    question: How do I create a hosted zone for a domain like example.com?
  - id: ListHostedZones
    intent: List hosted zones
    question: Which public and private hosted zones does my account have?
  - id: DeleteHostedZone
    intent: Delete a hosted zone
    question: How do I delete a hosted zone?
  - id: GetHostedZone
    intent: Get a hosted zone's details
    question: Which name servers are assigned to my hosted zone?
  - id: UpdateHostedZoneComment
    intent: Update a hosted zone's comment
    question: How do I add a comment to a hosted zone?
  phrasing_ops: 5
  slug: amazon-route-53-hosted-zones-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: Operations for managing DNS resource record sets.
  name: Amazon Route 53 Resource Record Sets API
  phrasing_intents:
  - id: ChangeResourceRecordSets
    intent: Create, change or delete DNS records
    question: How do I point a subdomain at an IP address?
  - id: ListResourceRecordSets
    intent: List a hosted zone's DNS records
    question: What A, AAAA and CNAME records are in my hosted zone?
  phrasing_ops: 2
  slug: amazon-route-53-resource-record-sets-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Cidrcollection API from Amazon Route 53 — 3 operation(s) for route 53 cidrcollection.
  name: Amazon Route 53 Route 53 Cidrcollection API
  phrasing_intents:
  - id: ChangeCidrCollection
    intent: Add, change or remove CIDR blocks in a collection
    question: How do I move several CIDR blocks to a different location in one update?
  - id: DeleteCidrCollection
    intent: Delete a CIDR collection
    question: Can I delete a CIDR collection that still has CIDR blocks in it?
  - id: CreateCidrCollection
    intent: Create a CIDR collection
    question: How do I create a CIDR collection to group IP ranges by location?
  - id: ListCidrCollections
    intent: List CIDR collections
    question: Which CIDR collections exist in my account?
  - id: ListCidrLocations
    intent: List the locations in a CIDR collection
    question: What locations are defined in a CIDR collection?
  phrasing_ops: 5
  slug: amazon-route-53-cidrcollection-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Delegationset API from Amazon Route 53 — 2 operation(s) for route 53 delegationset.
  name: Amazon Route 53 Route 53 Delegationset API
  phrasing_intents:
  - id: CreateReusableDelegationSet
    intent: Create a reusable delegation set
    question: How do I create a reusable delegation set of four name servers?
  - id: ListReusableDelegationSets
    intent: List reusable delegation sets
    question: Which reusable delegation sets exist in my account?
  - id: DeleteReusableDelegationSet
    intent: Delete a reusable delegation set
    question: How do I delete a reusable delegation set?
  - id: GetReusableDelegationSet
    intent: Get a reusable delegation set's name servers
    question: What four name servers are assigned to a reusable delegation set?
  phrasing_ops: 4
  slug: amazon-route-53-delegationset-api
- baseURL: https://route53domains.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Route 53 Operations API from Amazon Route 53 — 30 operation(s) for route 53 operations.
  name: Amazon Route 53 Route 53 Operations API
  phrasing_intents:
  - id: CheckDomainAvailability
    intent: Check whether a domain name is available
    question: Is the domain name I want still available for registration?
  - id: CheckDomainTransferability
    intent: Check whether a domain can be transferred to Route 53
    question: Can I transfer my domain to Route 53?
  - id: ListOperations
    intent: List domain operations performed on the account
    question: What domain operations has my account performed?
  - id: PushDomain
    intent: Push a domain to transit for transfer to another registrar
    question: How do I move a domain to another registrar?
  - id: RenewDomain
    intent: Renew a domain registration
    question: How do I renew a domain before it expires?
  - id: ResendContactReachabilityEmail
    intent: Resend the contact reachability email
    question: The registrant contact email needs confirmation; can I resend the reachability email?
  - id: ResendOperationAuthorization
    intent: Resend an operation authorization email
    question: Can I resend the authorization email for an operation?
  - id: RetrieveDomainAuthCode
    intent: Get a domain's authorization code
    question: Where do I get the authorization code to transfer a domain?
  phrasing_ops: 62
  slug: amazon-route-53-operations-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Queryloggingconfig API from Amazon Route 53 — 2 operation(s) for route 53 queryloggingconfig.
  name: Amazon Route 53 Route 53 Queryloggingconfig API
  phrasing_intents:
  - id: CreateQueryLoggingConfig
    intent: Start logging DNS queries to CloudWatch
    question: How do I log DNS queries for a hosted zone to CloudWatch?
  - id: ListQueryLoggingConfigs
    intent: List DNS query logging configurations
    question: Which hosted zones have DNS query logging turned on?
  - id: DeleteQueryLoggingConfig
    intent: Stop logging DNS queries
    question: How do I stop logging DNS queries for a hosted zone?
  - id: GetQueryLoggingConfig
    intent: Get a DNS query logging config
    question: What log group does a specific query logging config send to?
  phrasing_ops: 4
  slug: amazon-route-53-queryloggingconfig-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Tags API from Amazon Route 53 — 2 operation(s) for route 53 tags.
  name: Amazon Route 53 Route 53 Tags API
  phrasing_intents:
  - id: ChangeTagsForResource
    intent: Add, edit or remove tags on a hosted zone or health check
    question: How do I tag a hosted zone for cost allocation?
  - id: ListTagsForResource
    intent: List tags on a hosted zone or health check
    question: What tags are on a Route 53 hosted zone?
  - id: ListTagsForResources
    intent: List tags on up to ten hosted zones or health checks
    question: Can I look up tags for several hosted zones at once?
  - id: DeleteTagsForDomain
    intent: Delete tags from a domain
    question: How do I remove tags from a domain I own?
  - id: ListTagsForDomain
    intent: List tags on a domain
    question: What tags are on a domain?
  - id: UpdateTagsForDomain
    intent: Add or update tags on a domain
    question: How do I tag a domain for cost allocation?
  - id: ListTagsForResource
    intent: List tags on a Route 53 resource
    question: Which tags are on this Route 53 resource?
  - id: TagResource
    intent: Add tags to a resource
    question: How do I tag a hosted zone or health check?
  phrasing_ops: 9
  slug: amazon-route-53-tags-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Trafficpolicy API from Amazon Route 53 — 3 operation(s) for route 53 trafficpolicy.
  name: Amazon Route 53 Route 53 Trafficpolicy API
  phrasing_intents:
  - id: CreateTrafficPolicy
    intent: Create a traffic policy
    question: How do I create a traffic policy to manage DNS failover across regions?
  - id: CreateTrafficPolicyVersion
    intent: Create a new version of a traffic policy
    question: How do I add a new version to an existing traffic policy?
  - id: DeleteTrafficPolicy
    intent: Delete a traffic policy version
    question: How do I delete a version of a traffic policy?
  - id: GetTrafficPolicy
    intent: Get a traffic policy version
    question: What does a specific version of my traffic policy contain?
  - id: UpdateTrafficPolicyComment
    intent: Update a traffic policy version's comment
    question: Can I change the comment on a traffic policy version?
  - id: ListTrafficPolicies
    intent: List traffic policies
    question: Which traffic policies do I have in Route 53?
  phrasing_ops: 6
  slug: amazon-route-53-trafficpolicy-api
- baseURL_template: https://route53.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Trafficpolicyinstance API from Amazon Route 53 — 2 operation(s) for route 53 trafficpolicyinstance.
  name: Amazon Route 53 Route 53 Trafficpolicyinstance API
  phrasing_intents:
  - id: CreateTrafficPolicyInstance
    intent: Create a traffic policy instance
    question: How do I point a domain at a traffic policy version?
  - id: DeleteTrafficPolicyInstance
    intent: Delete a traffic policy instance
    question: How do I remove a traffic policy instance and its records?
  - id: GetTrafficPolicyInstance
    intent: Get a traffic policy instance
    question: Has my traffic policy instance finished creating?
  - id: UpdateTrafficPolicyInstance
    intent: Update a traffic policy instance
    question: How do I switch an existing traffic policy instance to a different policy version?
  - id: ListTrafficPolicyInstances
    intent: List traffic policy instances
    question: Which traffic policy instances have I created?
  - id: ListTrafficPolicyInstancesByHostedZone
    intent: List traffic policy instances in a hosted zone
    question: Which traffic policy instances are in a particular hosted zone?
  - id: ListTrafficPolicyInstancesByPolicy
    intent: List traffic policy instances for a policy version
    question: Which traffic policy instances use a given policy version?
  phrasing_ops: 7
  slug: amazon-route-53-trafficpolicyinstance-api
- baseURL_template: https://route53domains.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Domain API from Amazon Route 53 — 4 operation(s) for route 53 domain.
  name: Amazon Route 53 Route 53 Domain API
  phrasing_intents:
  - id: DeleteDomain
    intent: Delete a domain registration
    question: How do I permanently delete a domain registration?
  - id: ListDomains
    intent: List registered domains
    question: Which domain names are registered to my account?
  - id: RegisterDomain
    intent: Register a new domain
    question: How do I register a new domain name?
  - id: RestoreDomain
    intent: Restore an expired or deleted domain
    question: Can I bring back a domain I let expire or delete?
  phrasing_ops: 4
  slug: amazon-route-53-domain-api
- baseURL_template: https://route53domains.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Domain Transfer API from Amazon Route 53 — 3 operation(s) for route 53 domain transfer.
  name: Amazon Route 53 Route 53 Domain Transfer API
  phrasing_intents:
  - id: AcceptDomainTransferFromAnotherAwsAccount
    intent: Accept a domain transfer from another AWS account
    question: How do I accept a domain that another AWS account wants to transfer to mine?
  - id: CancelDomainTransferToAnotherAwsAccount
    intent: Cancel a domain transfer to another AWS account
    question: How do I stop a domain from being transferred out of my account to another AWS account?
  - id: RejectDomainTransferFromAnotherAwsAccount
    intent: Reject a domain transfer from another AWS account
    question: How do I decline a domain transfer from another AWS account?
  phrasing_ops: 3
  slug: amazon-route-53-domain-transfer-api
- baseURL_template: https://route53profiles.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Profile API from Amazon Route 53 — 2 operation(s) for route 53 profile.
  name: Amazon Route 53 Route 53 Profile API
  phrasing_intents:
  - id: CreateProfile
    intent: Create a Route 53 Profile
    question: How do I create a Route 53 Profile for a set of hosted zones?
  - id: DeleteProfile
    intent: Delete a Route 53 Profile
    question: How do I delete a Route 53 Profile?
  - id: GetProfile
    intent: Get a Route 53 Profile
    question: Is a given Route 53 Profile shared, and what is its status?
  - id: ListProfiles
    intent: List Route 53 Profiles
    question: Which Route 53 Profiles are associated with my account?
  phrasing_ops: 4
  slug: amazon-route-53-profile-api
- baseURL_template: https://route53profiles.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Profileassociation API from Amazon Route 53 — 2 operation(s) for route 53 profileassociation.
  name: Amazon Route 53 Route 53 Profileassociation API
  phrasing_intents:
  - id: AssociateProfile
    intent: Associate a VPC with a Route 53 Profiles profile
    question: How do I route DNS queries from a VPC through a Route 53 Profiles profile?
  - id: GetProfileAssociation
    intent: Get a VPC profile association
    question: Which profile is a VPC associated with?
  - id: UpdateProfileAssociation
    intent: Change a VPC profile association's priority
    question: How do I change the priority of a profile association?
  - id: ListProfileAssociations
    intent: List VPCs associated with a profile
    question: Which VPCs are associated with a profile?
  phrasing_ops: 4
  slug: amazon-route-53-profileassociation-api
- baseURL_template: https://route53profiles.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Route 53 Profileresourceassociation API from Amazon Route 53 — 2 operation(s) for route 53 profileresourceassociation.
  name: Amazon Route 53 Route 53 Profileresourceassociation API
  phrasing_intents:
  - id: AssociateResourceToProfile
    intent: Associate a resource with a DNS profile
    question: How do I attach a private hosted zone to a Route 53 DNS profile?
  - id: GetProfileResourceAssociation
    intent: Get a DNS profile resource association
    question: What resource and priority does a profile association use?
  - id: UpdateProfileResourceAssociation
    intent: Update a DNS profile resource association
    question: Can I change the priority of a DNS Firewall rule group in a profile?
  - id: ListProfileResourceAssociations
    intent: List resources in a DNS profile
    question: Which hosted zones and firewall rule groups are in a profile?
  phrasing_ops: 4
  slug: amazon-route-53-profileresourceassociation-api
artifact_total: 174
collections:
- collection_type: postman
  name: Amazon Route 53 Health Checks API
  slug: postman-amazon-route-53-health-checks-api
- collection_type: postman
  name: Amazon Route 53 Health Checks Hosted Zones API
  slug: postman-amazon-route-53-hosted-zones-api
- collection_type: postman
  name: Amazon Route 53 Health Checks Resource Record Sets API
  slug: postman-amazon-route-53-resource-record-sets-api
- collection_type: open
  name: Amazon Route 53 Health Checks API
  slug: open-amazon-route-53-health-checks-api
- collection_type: open
  name: Amazon Route 53 Health Checks Hosted Zones API
  slug: open-amazon-route-53-hosted-zones-api
- collection_type: open
  name: Amazon Route 53 Health Checks Resource Record Sets API
  slug: open-amazon-route-53-resource-record-sets-api
- collection_type: open
  name: Amazon Route 53 API
  slug: open-amazon-route-53
common:
- group: agent
  href: https://artifacts.apis.io/amazon-route-53/llms/amazon-route-53-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-route-53-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/route53/
- group: design
  href: https://artifacts.apis.io/amazon-route-53/rules/amazon-route-53-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-route-53-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/rules/amazon-route-53-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-route-53-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/rules/amazon-route-53-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-route-53-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/vocabulary/amazon-route-53-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-route-53-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/data-model/amazon-route-53-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-route-53-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-route-53/cli/amazon-route-53-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-route-53-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/conventions/amazon-route-53-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-route-53-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/conventions/amazon-route-53-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-route-53-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/lifecycle/amazon-route-53-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-route-53-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/errors/amazon-route-53-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-route-53-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/errors/amazon-route-53-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-route-53-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/conformance/amazon-route-53-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-route-53-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/well-known/amazon-route-53-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-route-53-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/well-known/amazon-route-53-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-route-53-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-route-53/well-known/amazon-route-53-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-route-53-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-route-53/hosts/amazon-route-53-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-route-53-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-route-53/vendors/amazon-route-53-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-route-53-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-route-53/packages/amazon-route-53-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-route-53-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-route-53/packages/amazon-route-53-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-route-53-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/getting-started.html
- group: other
  href: https://artifacts.apis.io/amazon-route-53/capabilities/amazon-route-53-capability-edges.yml
  title: Amazon Route 53 Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-route-53-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-route-53/plans/amazon-route-53-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-route-53-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-route-53/rate-limits/amazon-route-53-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-route-53-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-route-53/finops/amazon-route-53-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-route-53-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-route-53/overview
- group: agent
  href: https://artifacts.apis.io/amazon-route-53/agentic-access/amazon-route-53-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-route-53-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/security/amazon-route-53-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-route-53-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/security/amazon-route-53-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-route-53-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/security/amazon-route-53-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-route-53-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-route-53/authentication/amazon-route-53-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-route-53-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/route53/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/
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
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/aws
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/route53/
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
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-route53
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-ld/amazon-route-53-context-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-route-53-context-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-ld/amazon-route-53-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-route-53-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-hosted-zone-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-hosted-zone-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-change-info-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-change-info-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-change-resource-record-sets-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-change-resource-record-sets-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-change-resource-record-sets-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-change-resource-record-sets-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-create-health-check-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-create-health-check-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-create-health-check-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-create-health-check-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-create-hosted-zone-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-create-hosted-zone-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-create-hosted-zone-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-create-hosted-zone-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-delegation-set-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-delegation-set-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-delete-hosted-zone-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-delete-hosted-zone-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-get-health-check-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-get-health-check-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-get-hosted-zone-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-get-hosted-zone-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-health-check-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-health-check-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-hosted-zone-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-hosted-zone-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-list-health-checks-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-list-health-checks-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-list-hosted-zones-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-list-hosted-zones-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-list-resource-record-sets-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-list-resource-record-sets-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/json-schema/amazon-route-53-openapi-resource-record-set-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-route-53-openapi-resource-record-set-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-hosted-zone-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-hosted-zone-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-change-info-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-change-info-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-change-resource-record-sets-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-change-resource-record-sets-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-change-resource-record-sets-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-change-resource-record-sets-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-create-health-check-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-create-health-check-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-create-health-check-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-create-health-check-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-create-hosted-zone-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-create-hosted-zone-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-create-hosted-zone-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-create-hosted-zone-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-delegation-set-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-delegation-set-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-delete-hosted-zone-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-delete-hosted-zone-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-get-health-check-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-get-health-check-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-get-hosted-zone-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-get-hosted-zone-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-health-check-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-health-check-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-hosted-zone-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-hosted-zone-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-list-health-checks-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-list-health-checks-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-list-hosted-zones-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-list-hosted-zones-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-list-resource-record-sets-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-list-resource-record-sets-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/json-structure/amazon-route-53-openapi-resource-record-set-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-route-53-openapi-resource-record-set-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-hosted-zone-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-hosted-zone-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-change-info-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-change-info-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-change-resource-record-sets-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-change-resource-record-sets-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-change-resource-record-sets-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-change-resource-record-sets-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-create-health-check-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-create-health-check-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-create-health-check-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-create-health-check-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-create-hosted-zone-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-create-hosted-zone-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-create-hosted-zone-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-create-hosted-zone-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-delegation-set-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-delegation-set-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-delete-hosted-zone-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-delete-hosted-zone-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-get-health-check-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-get-health-check-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-get-hosted-zone-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-get-hosted-zone-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-health-check-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-health-check-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-hosted-zone-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-hosted-zone-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-list-health-checks-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-list-health-checks-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-list-hosted-zones-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-list-hosted-zones-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-list-resource-record-sets-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-list-resource-record-sets-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-route-53/examples/amazon-route-53-openapi-resource-record-set-example.json
  title: ''
  type: Examples
  url: examples/amazon-route-53-openapi-resource-record-set-example.json
- group: design
  href: https://artifacts.apis.io/amazon-route-53/rules/amazon-route-53-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-route-53-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-route-53/vocabulary/amazon-route-53-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-route-53-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/openapi/_superseded/amazon-route-53-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-route-53-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-route-53/terms/amazon-route-53-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-route-53-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-route-53/privacy/amazon-route-53-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-route-53-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-route-53/compliance/amazon-route-53-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-route-53-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-route-53/eligibility/amazon-route-53-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-route-53-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-route-53/ai-preferences/amazon-route-53-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-route-53-ai-preferences.yml
description: Amazon Route 53 is a highly available and scalable Domain Name System (DNS) web service that provides DNS routing, domain name registration, and health checking capabilities. Route 53 connects user requests to internet applications running on AWS or on-premises infrastructure, and can be used to route traffic based on latency, geolocation, geoproximity, and weighted round-robin policies.
examples:
- key_count: 8
  name: Amazon Route 53 Hosted Zone Example
  slug: amazon-route-53-hosted-zone-example
- key_count: 4
  name: Amazon Route 53 Openapi Change Info Example
  slug: amazon-route-53-openapi-change-info-example
- key_count: 1
  name: Amazon Route 53 Openapi Change Resource Record Sets Request Example
  slug: amazon-route-53-openapi-change-resource-record-sets-request-example
- key_count: 1
  name: Amazon Route 53 Openapi Change Resource Record Sets Response Example
  slug: amazon-route-53-openapi-change-resource-record-sets-response-example
- key_count: 2
  name: Amazon Route 53 Openapi Create Health Check Request Example
  slug: amazon-route-53-openapi-create-health-check-request-example
- key_count: 1
  name: Amazon Route 53 Openapi Create Health Check Response Example
  slug: amazon-route-53-openapi-create-health-check-response-example
- key_count: 5
  name: Amazon Route 53 Openapi Create Hosted Zone Request Example
  slug: amazon-route-53-openapi-create-hosted-zone-request-example
- key_count: 3
  name: Amazon Route 53 Openapi Create Hosted Zone Response Example
  slug: amazon-route-53-openapi-create-hosted-zone-response-example
- key_count: 3
  name: Amazon Route 53 Openapi Delegation Set Example
  slug: amazon-route-53-openapi-delegation-set-example
- key_count: 1
  name: Amazon Route 53 Openapi Delete Hosted Zone Response Example
  slug: amazon-route-53-openapi-delete-hosted-zone-response-example
- key_count: 1
  name: Amazon Route 53 Openapi Get Health Check Response Example
  slug: amazon-route-53-openapi-get-health-check-response-example
- key_count: 2
  name: Amazon Route 53 Openapi Get Hosted Zone Response Example
  slug: amazon-route-53-openapi-get-hosted-zone-response-example
- key_count: 5
  name: Amazon Route 53 Openapi Health Check Example
  slug: amazon-route-53-openapi-health-check-example
- key_count: 6
  name: Amazon Route 53 Openapi Hosted Zone Example
  slug: amazon-route-53-openapi-hosted-zone-example
- key_count: 5
  name: Amazon Route 53 Openapi List Health Checks Response Example
  slug: amazon-route-53-openapi-list-health-checks-response-example
- key_count: 5
  name: Amazon Route 53 Openapi List Hosted Zones Response Example
  slug: amazon-route-53-openapi-list-hosted-zones-response-example
- key_count: 6
  name: Amazon Route 53 Openapi List Resource Record Sets Response Example
  slug: amazon-route-53-openapi-list-resource-record-sets-response-example
- key_count: 10
  name: Amazon Route 53 Openapi Resource Record Set Example
  slug: amazon-route-53-openapi-resource-record-set-example
finops:
- has_sources: true
  method: derived
  name: Amazon Route 53 Finops
  primary_unit: million queries
  service_category: ''
  slug: amazon-route-53-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-route-53.png
json_schemas:
- name: AcceptDomainTransferFromAnotherAwsAccountRequest
  property_count: 2
  slug: amazon-route-53-accept-domain-transfer-from-another-aws-account-request
- name: AcceptDomainTransferFromAnotherAwsAccountResponse
  property_count: 1
  slug: amazon-route-53-accept-domain-transfer-from-another-aws-account-response
- name: AssociateProfileRequest
  property_count: 5
  slug: amazon-route-53-associate-profile-request
- name: AssociateProfileResponse
  property_count: 1
  slug: amazon-route-53-associate-profile-response
- name: AssociateResourceToProfileRequest
  property_count: 4
  slug: amazon-route-53-associate-resource-to-profile-request
- name: AssociateResourceToProfileResponse
  property_count: 1
  slug: amazon-route-53-associate-resource-to-profile-response
- name: CancelDomainTransferToAnotherAwsAccountRequest
  property_count: 1
  slug: amazon-route-53-cancel-domain-transfer-to-another-aws-account-request
- name: CancelDomainTransferToAnotherAwsAccountResponse
  property_count: 1
  slug: amazon-route-53-cancel-domain-transfer-to-another-aws-account-response
- name: ChangeCidrCollectionRequest
  property_count: 3
  slug: amazon-route-53-change-cidr-collection-request
- name: ChangeResourceRecordSetsRequest
  property_count: 2
  slug: amazon-route-53-change-resource-record-sets-request
- name: ChangeResourceRecordSetsResponse
  property_count: 1
  slug: amazon-route-53-change-resource-record-sets-response
- name: ChangeTagsForResourceRequest
  property_count: 4
  slug: amazon-route-53-change-tags-for-resource-request
- name: CreateCidrCollectionRequest
  property_count: 2
  slug: amazon-route-53-create-cidr-collection-request
- name: CreateHealthCheckRequest
  property_count: 2
  slug: amazon-route-53-create-health-check-request
- name: CreateHealthCheckResponse
  property_count: 2
  slug: amazon-route-53-create-health-check-response
- name: CreateHostedZoneRequest
  property_count: 5
  slug: amazon-route-53-create-hosted-zone-request
- name: CreateHostedZoneResponse
  property_count: 5
  slug: amazon-route-53-create-hosted-zone-response
- name: CreateProfileRequest
  property_count: 3
  slug: amazon-route-53-create-profile-request
- name: CreateProfileResponse
  property_count: 1
  slug: amazon-route-53-create-profile-response
- name: CreateQueryLoggingConfigRequest
  property_count: 2
  slug: amazon-route-53-create-query-logging-config-request
- name: CreateQueryLoggingConfigResponse
  property_count: 2
  slug: amazon-route-53-create-query-logging-config-response
- name: CreateReusableDelegationSetRequest
  property_count: 2
  slug: amazon-route-53-create-reusable-delegation-set-request
- name: CreateReusableDelegationSetResponse
  property_count: 2
  slug: amazon-route-53-create-reusable-delegation-set-response
- name: CreateTrafficPolicyRequest
  property_count: 3
  slug: amazon-route-53-create-traffic-policy-request
- name: CreateTrafficPolicyVersionRequest
  property_count: 3
  slug: amazon-route-53-create-traffic-policy-version-request
- name: DeleteProfileRequest
  property_count: 1
  slug: amazon-route-53-delete-profile-request
- name: DeleteProfileResponse
  property_count: 1
  slug: amazon-route-53-delete-profile-response
- name: DeleteQueryLoggingConfigRequest
  property_count: 1
  slug: amazon-route-53-delete-query-logging-config-request
- name: DeleteReusableDelegationSetRequest
  property_count: 1
  slug: amazon-route-53-delete-reusable-delegation-set-request
- name: GetDomainDetailResponse
  property_count: 24
  slug: amazon-route-53-get-domain-detail-response
- name: GetHealthCheckRequest
  property_count: 1
  slug: amazon-route-53-get-health-check-request
- name: GetHostedZoneResponse
  property_count: 3
  slug: amazon-route-53-get-hosted-zone-response
- name: GetOperationDetailResponse
  property_count: 8
  slug: amazon-route-53-get-operation-detail-response
- name: GetProfileAssociationRequest
  property_count: 1
  slug: amazon-route-53-get-profile-association-request
- name: GetProfileAssociationResponse
  property_count: 1
  slug: amazon-route-53-get-profile-association-response
- name: GetProfileRequest
  property_count: 1
  slug: amazon-route-53-get-profile-request
- name: GetProfileResourceAssociationRequest
  property_count: 1
  slug: amazon-route-53-get-profile-resource-association-request
- name: GetProfileResourceAssociationResponse
  property_count: 1
  slug: amazon-route-53-get-profile-resource-association-response
- name: GetProfileResponse
  property_count: 1
  slug: amazon-route-53-get-profile-response
- name: GetQueryLoggingConfigRequest
  property_count: 1
  slug: amazon-route-53-get-query-logging-config-request
- name: GetReusableDelegationSetRequest
  property_count: 1
  slug: amazon-route-53-get-reusable-delegation-set-request
- name: GetTrafficPolicyRequest
  property_count: 2
  slug: amazon-route-53-get-traffic-policy-request
- name: Amazon Route 53 Hosted Zone
  property_count: 8
  slug: amazon-route-53-hosted-zone
- name: ListCidrCollectionsRequest
  property_count: 2
  slug: amazon-route-53-list-cidr-collections-request
- name: ListCidrCollectionsResponse
  property_count: 2
  slug: amazon-route-53-list-cidr-collections-response
- name: ListCidrLocationsRequest
  property_count: 3
  slug: amazon-route-53-list-cidr-locations-request
- name: ListCidrLocationsResponse
  property_count: 2
  slug: amazon-route-53-list-cidr-locations-response
- name: ListDomainsRequest
  property_count: 4
  slug: amazon-route-53-list-domains-request
- name: ListHealthChecksRequest
  property_count: 2
  slug: amazon-route-53-list-health-checks-request
- name: ListHealthChecksResponse
  property_count: 5
  slug: amazon-route-53-list-health-checks-response
- name: ListHostedZonesByNameResponse
  property_count: 7
  slug: amazon-route-53-list-hosted-zones-by-name-response
- name: ListHostedZonesByVPCRequest
  property_count: 4
  slug: amazon-route-53-list-hosted-zones-by-vpcrequest
- name: ListHostedZonesRequest
  property_count: 4
  slug: amazon-route-53-list-hosted-zones-request
- name: ListHostedZonesResponse
  property_count: 5
  slug: amazon-route-53-list-hosted-zones-response
- name: ListQueryLoggingConfigsRequest
  property_count: 3
  slug: amazon-route-53-list-query-logging-configs-request
- name: ListQueryLoggingConfigsResponse
  property_count: 2
  slug: amazon-route-53-list-query-logging-configs-response
- name: ListResourceRecordSetsRequest
  property_count: 5
  slug: amazon-route-53-list-resource-record-sets-request
- name: ListResourceRecordSetsResponse
  property_count: 6
  slug: amazon-route-53-list-resource-record-sets-response
- name: ListReusableDelegationSetsRequest
  property_count: 2
  slug: amazon-route-53-list-reusable-delegation-sets-request
- name: ListReusableDelegationSetsResponse
  property_count: 5
  slug: amazon-route-53-list-reusable-delegation-sets-response
- name: ListTagsForResourceRequest
  property_count: 2
  slug: amazon-route-53-list-tags-for-resource-request
- name: ListTagsForResourcesRequest
  property_count: 2
  slug: amazon-route-53-list-tags-for-resources-request
- name: ListTrafficPoliciesRequest
  property_count: 2
  slug: amazon-route-53-list-traffic-policies-request
- name: ListTrafficPoliciesResponse
  property_count: 4
  slug: amazon-route-53-list-traffic-policies-response
- name: ListTrafficPolicyInstancesByHostedZoneRequest
  property_count: 4
  slug: amazon-route-53-list-traffic-policy-instances-by-hosted-zone-request
- name: ListTrafficPolicyInstancesByHostedZoneResponse
  property_count: 5
  slug: amazon-route-53-list-traffic-policy-instances-by-hosted-zone-response
- name: ListTrafficPolicyInstancesByPolicyRequest
  property_count: 6
  slug: amazon-route-53-list-traffic-policy-instances-by-policy-request
- name: ListTrafficPolicyInstancesByPolicyResponse
  property_count: 6
  slug: amazon-route-53-list-traffic-policy-instances-by-policy-response
- name: ListTrafficPolicyInstancesRequest
  property_count: 4
  slug: amazon-route-53-list-traffic-policy-instances-request
- name: ListTrafficPolicyInstancesResponse
  property_count: 6
  slug: amazon-route-53-list-traffic-policy-instances-response
- name: ChangeInfo
  property_count: 4
  slug: amazon-route-53-openapi-change-info
- name: ChangeResourceRecordSetsRequest
  property_count: 1
  slug: amazon-route-53-openapi-change-resource-record-sets-request
- name: ChangeResourceRecordSetsResponse
  property_count: 1
  slug: amazon-route-53-openapi-change-resource-record-sets-response
- name: CreateHealthCheckRequest
  property_count: 2
  slug: amazon-route-53-openapi-create-health-check-request
- name: CreateHealthCheckResponse
  property_count: 1
  slug: amazon-route-53-openapi-create-health-check-response
- name: CreateHostedZoneRequest
  property_count: 5
  slug: amazon-route-53-openapi-create-hosted-zone-request
- name: CreateHostedZoneResponse
  property_count: 3
  slug: amazon-route-53-openapi-create-hosted-zone-response
- name: DelegationSet
  property_count: 3
  slug: amazon-route-53-openapi-delegation-set
- name: DeleteHostedZoneResponse
  property_count: 1
  slug: amazon-route-53-openapi-delete-hosted-zone-response
- name: GetHealthCheckResponse
  property_count: 1
  slug: amazon-route-53-openapi-get-health-check-response
- name: GetHostedZoneResponse
  property_count: 2
  slug: amazon-route-53-openapi-get-hosted-zone-response
- name: HealthCheck
  property_count: 5
  slug: amazon-route-53-openapi-health-check
- name: HostedZone
  property_count: 6
  slug: amazon-route-53-openapi-hosted-zone
- name: ListHealthChecksResponse
  property_count: 5
  slug: amazon-route-53-openapi-list-health-checks-response
- name: ListHostedZonesResponse
  property_count: 5
  slug: amazon-route-53-openapi-list-hosted-zones-response
- name: ListResourceRecordSetsResponse
  property_count: 6
  slug: amazon-route-53-openapi-list-resource-record-sets-response
- name: ResourceRecordSet
  property_count: 10
  slug: amazon-route-53-openapi-resource-record-set
- name: RegisterDomainRequest
  property_count: 13
  slug: amazon-route-53-register-domain-request
- name: RejectDomainTransferFromAnotherAwsAccountRequest
  property_count: 1
  slug: amazon-route-53-reject-domain-transfer-from-another-aws-account-request
- name: RejectDomainTransferFromAnotherAwsAccountResponse
  property_count: 1
  slug: amazon-route-53-reject-domain-transfer-from-another-aws-account-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-route-53-tag-resource-request
- name: TransferDomainRequest
  property_count: 15
  slug: amazon-route-53-transfer-domain-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-route-53-untag-resource-request
- name: UpdateDomainContactPrivacyRequest
  property_count: 5
  slug: amazon-route-53-update-domain-contact-privacy-request
- name: UpdateHealthCheckRequest
  property_count: 17
  slug: amazon-route-53-update-health-check-request
- name: UpdateHostedZoneCommentRequest
  property_count: 2
  slug: amazon-route-53-update-hosted-zone-comment-request
- name: UpdateProfileAssociationRequest
  property_count: 3
  slug: amazon-route-53-update-profile-association-request
- name: UpdateProfileAssociationResponse
  property_count: 1
  slug: amazon-route-53-update-profile-association-response
- name: UpdateProfileResourceAssociationRequest
  property_count: 3
  slug: amazon-route-53-update-profile-resource-association-request
- name: UpdateProfileResourceAssociationResponse
  property_count: 1
  slug: amazon-route-53-update-profile-resource-association-response
- name: UpdateTagsForDomainRequest
  property_count: 2
  slug: amazon-route-53-update-tags-for-domain-request
- name: UpdateTrafficPolicyCommentRequest
  property_count: 3
  slug: amazon-route-53-update-traffic-policy-comment-request
json_structures:
- name: Amazon Route 53 Hosted Zone Structure
  property_count: 8
  slug: amazon-route-53-hosted-zone-structure
- name: Amazon Route 53 Openapi Change Info Structure
  property_count: 4
  slug: amazon-route-53-openapi-change-info-structure
- name: Amazon Route 53 Openapi Change Resource Record Sets Request Structure
  property_count: 1
  slug: amazon-route-53-openapi-change-resource-record-sets-request-structure
- name: Amazon Route 53 Openapi Change Resource Record Sets Response Structure
  property_count: 1
  slug: amazon-route-53-openapi-change-resource-record-sets-response-structure
- name: Amazon Route 53 Openapi Create Health Check Request Structure
  property_count: 2
  slug: amazon-route-53-openapi-create-health-check-request-structure
- name: Amazon Route 53 Openapi Create Health Check Response Structure
  property_count: 1
  slug: amazon-route-53-openapi-create-health-check-response-structure
- name: Amazon Route 53 Openapi Create Hosted Zone Request Structure
  property_count: 5
  slug: amazon-route-53-openapi-create-hosted-zone-request-structure
- name: Amazon Route 53 Openapi Create Hosted Zone Response Structure
  property_count: 3
  slug: amazon-route-53-openapi-create-hosted-zone-response-structure
- name: Amazon Route 53 Openapi Delegation Set Structure
  property_count: 3
  slug: amazon-route-53-openapi-delegation-set-structure
- name: Amazon Route 53 Openapi Delete Hosted Zone Response Structure
  property_count: 1
  slug: amazon-route-53-openapi-delete-hosted-zone-response-structure
- name: Amazon Route 53 Openapi Get Health Check Response Structure
  property_count: 1
  slug: amazon-route-53-openapi-get-health-check-response-structure
- name: Amazon Route 53 Openapi Get Hosted Zone Response Structure
  property_count: 2
  slug: amazon-route-53-openapi-get-hosted-zone-response-structure
- name: Amazon Route 53 Openapi Health Check Structure
  property_count: 5
  slug: amazon-route-53-openapi-health-check-structure
- name: Amazon Route 53 Openapi Hosted Zone Structure
  property_count: 6
  slug: amazon-route-53-openapi-hosted-zone-structure
- name: Amazon Route 53 Openapi List Health Checks Response Structure
  property_count: 5
  slug: amazon-route-53-openapi-list-health-checks-response-structure
- name: Amazon Route 53 Openapi List Hosted Zones Response Structure
  property_count: 5
  slug: amazon-route-53-openapi-list-hosted-zones-response-structure
- name: Amazon Route 53 Openapi List Resource Record Sets Response Structure
  property_count: 6
  slug: amazon-route-53-openapi-list-resource-record-sets-response-structure
- name: Amazon Route 53 Openapi Resource Record Set Structure
  property_count: 10
  slug: amazon-route-53-openapi-resource-record-set-structure
jsonld:
- class_count: 14
  name: Amazon Route 53 Context
  property_count: 55
  slug: amazon-route-53-context-context
- class_count: 0
  name: Amazon Route 53 Context
  property_count: 4
  slug: amazon-route-53-context
layout: provider
modified: '2026-05-19'
name: Amazon Route 53
nav: Providers
network: true
overview: 'Amazon Route 53 is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Health Checks API, Hosted Zones API, Resource Record Sets API, and 12 more. Tagged areas include Amazon Web Services, DNS, Domain Registration, Health Checks, and Routing.


  The Amazon Route 53 catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Route 53''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 108 more developer resources.'
plans:
- name: Amazon Route 53 Plans Pricing
  plan_count: 22
  slug: amazon-route-53-plans-pricing
- name: Amazon Route 53 Price Estimates
  plan_count: 0
  slug: amazon-route-53-price-estimates
random_paper: 39
rate_limits:
- limit_count: 19
  name: Amazon Route 53 Rate Limits
  slug: amazon-route-53-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Route 53 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-route-53-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Route 53 API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-route-53-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Route 53 API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 17
  slug: amazon-route-53-spectral-rules
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.32
  coverage:
    artifact_dirs: 45
    catalog_earned: 83.0
    catalog_earned_first_party: 24.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 86.2
    developer_ergonomics: 66.3
    discoverability: 66.1
    operational_transparency: 57.1
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-route-53/amazon-route-53-2026-06-20T171815.png
security:
- kind: authentication
  name: Amazon Route 53 Authentication
  slug: amazon-route-53-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Route 53 Domain Security
  slug: amazon-route-53-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Route 53 Vulnerability Disclosure
  slug: amazon-route-53-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Route 53 Trust Center
  slug: amazon-route-53-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-route-53
tags:
- Amazon Web Services
- DNS
- Domain Registration
- Health Checks
- Routing
website: https://aws.amazon.com/route53/
---
