---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Google Cloud DNS Agentic Access
  operation_count: 51
  slug: google-cloud-dns-agentic-access
  summary_line: 51 operations · 27 acting
api_count: 7
apis:
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: Manage DNS changes
  name: Google Cloud DNS Changes API
  phrasing_intents:
  - id: dns.changes.list
    intent: List DNS changes in a managed zone
    question: What changes have been made to my DNS records?
  - id: dns.changes.create
    intent: Apply DNS record changes
    question: How do I add or remove DNS records in a managed zone?
  - id: dns.changes.get
    intent: Get a DNS change
    question: What are the details of a specific DNS change?
  phrasing_ops: 3
  slug: google-cloud-dns-changes-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: Manage DNS policies
  name: Google Cloud DNS Policies API
  phrasing_intents:
  - id: dns.policies.update
    intent: Replace a DNS policy's configuration
    question: How do I replace a DNS policy's full configuration?
  - id: dns.policies.patch
    intent: Partially update a DNS policy
    question: Can I turn on logging for just one DNS policy?
  - id: dns.policies.get
    intent: Get a DNS policy
    question: What does a given DNS policy contain?
  - id: dns.policies.delete
    intent: Delete a DNS policy
    question: How do I delete a DNS policy?
  - id: dns.policies.list
    intent: List DNS policies in a project
    question: Which DNS policies exist in my project?
  - id: dns.policies.create
    intent: Create a DNS policy
    question: How do I create a new DNS policy?
  phrasing_ops: 6
  slug: google-cloud-dns-policies-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The Cloud Dns Locations API from Google Cloud DNS — 2 operation(s) for cloud dns locations.
  name: Google Cloud DNS Cloud Dns Locations API
  phrasing_intents:
  - id: dns.locations.get
    intent: Get a Cloud DNS location
    question: What details are available for one Cloud DNS location?
  - id: dns.locations.list
    intent: List Cloud DNS locations
    question: Which regions and zones support Cloud DNS?
  phrasing_ops: 2
  slug: google-cloud-dns-locations-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The Cloud Dns Operations API from Google Cloud DNS — 3 operation(s) for cloud dns operations.
  name: Google Cloud DNS Cloud Dns Operations API
  phrasing_intents:
  - id: dns.operations.get
    intent: Get a long-running Cloud DNS operation
    question: How do I check the status of a long-running Cloud DNS operation?
  - id: dns.operations.delete
    intent: Delete a long-running Cloud DNS operation
    question: Can I delete a Cloud DNS operation I'm no longer interested in?
  - id: dns.operations.list
    intent: List long-running Cloud DNS operations
    question: Which long-running operations are in progress for my DNS project?
  - id: dns.operations.cancel
    intent: Cancel a long-running Cloud DNS operation
    question: How do I cancel a DNS change that's still running?
  phrasing_ops: 4
  slug: google-cloud-dns-operations-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The Cloud Dns Projects API from Google Cloud DNS — 1 operation(s) for cloud dns projects.
  name: Google Cloud DNS Cloud Dns Projects API
  phrasing_intents:
  - id: dns.projects.get
    intent: Get a Cloud DNS project
    question: What does a Cloud DNS project look like?
  phrasing_ops: 1
  slug: google-cloud-dns-projects-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The DnsKeys API from Google Cloud DNS — 2 operation(s) for dnskeys.
  name: Google Cloud DNS Dns Keys API
  phrasing_intents:
  - id: dns.dnsKeys.list
    intent: List DNS keys in a managed zone
    question: What DNS keys are published for a managed zone?
  - id: dns.dnsKeys.get
    intent: Get one DNS key
    question: How do I fetch a single DNS key?
  phrasing_ops: 2
  slug: google-cloud-dns-dnskeys-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The ManagedZoneOperations API from Google Cloud DNS — 2 operation(s) for managedzoneoperations.
  name: Google Cloud DNS Managed Zone Operations API
  phrasing_intents:
  - id: dns.managedZoneOperations.get
    intent: Get a managed zone operation
    question: Has a change I made to a managed zone finished?
  - id: dns.managedZoneOperations.list
    intent: List operations on a managed zone
    question: What DNS changes have been made to a managed zone?
  phrasing_ops: 2
  slug: google-cloud-dns-managedzoneoperations-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The ManagedZones API from Google Cloud DNS — 5 operation(s) for managedzones.
  name: Google Cloud DNS Managed Zones API
  phrasing_intents:
  - id: dns.managedZones.patch
    intent: Partially update a managed zone
    question: Can I change just the description of a managed zone without resending everything?
  - id: dns.managedZones.get
    intent: Get a managed zone
    question: What visibility and DNS name does a managed zone have?
  - id: dns.managedZones.delete
    intent: Delete a managed zone
    question: How do I delete a managed zone I no longer use?
  - id: dns.managedZones.update
    intent: Replace a managed zone's configuration
    question: How do I change the DNS name or visibility of a managed zone?
  - id: dns.managedZones.create
    intent: Create a managed zone
    question: How do I create a public managed zone for my domain?
  - id: dns.managedZones.list
    intent: List managed zones
    question: Which managed zones exist in my project?
  - id: dns.managedZones.setIamPolicy
    intent: Set a managed zone's IAM policy
    question: How do I grant a user permission on a managed zone?
  - id: dns.managedZones.testIamPermissions
    intent: Check permissions on a managed zone
    question: Does my service account have permission to update a managed zone?
  phrasing_ops: 9
  slug: google-cloud-dns-managedzones-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The OutboundEndpoints API from Google Cloud DNS — 2 operation(s) for outboundendpoints.
  name: Google Cloud DNS Outbound Endpoints API
  phrasing_intents:
  - id: dns.outboundEndpoints.patch
    intent: Update an outbound endpoint
    question: Can I change the subnetwork an outbound endpoint points to?
  - id: dns.outboundEndpoints.delete
    intent: Delete an outbound endpoint
    question: How do I remove an outbound endpoint I no longer forward DNS through?
  - id: dns.outboundEndpoints.get
    intent: Get an outbound endpoint
    question: What subnetwork and IP does a given outbound endpoint use?
  - id: dns.outboundEndpoints.create
    intent: Create an outbound endpoint
    question: How do I forward DNS queries from a VPC to a private network?
  - id: dns.outboundEndpoints.list
    intent: List outbound endpoints
    question: Which outbound endpoints exist in my project?
  phrasing_ops: 5
  slug: google-cloud-dns-outboundendpoints-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The ResponsePolicies API from Google Cloud DNS — 2 operation(s) for responsepolicies.
  name: Google Cloud DNS Response Policies API
  phrasing_intents:
  - id: dns.responsePolicies.update
    intent: Replace a response policy
    question: How do I change the networks a response policy applies to?
  - id: dns.responsePolicies.get
    intent: Get a response policy
    question: How do I view the networks and clusters a response policy applies to?
  - id: dns.responsePolicies.delete
    intent: Delete a response policy
    question: How do I delete a response policy?
  - id: dns.responsePolicies.patch
    intent: Change a response policy's networks or clusters
    question: Can I add another network to an existing response policy?
  - id: dns.responsePolicies.create
    intent: Create a response policy
    question: How do I create a response policy that applies to certain networks?
  - id: dns.responsePolicies.list
    intent: List response policies
    question: Which response policies exist in my project?
  phrasing_ops: 6
  slug: google-cloud-dns-responsepolicies-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The ResponsePolicyRules API from Google Cloud DNS — 2 operation(s) for responsepolicyrules.
  name: Google Cloud DNS Response Policy Rules API
  phrasing_intents:
  - id: dns.responsePolicyRules.get
    intent: Get a response policy rule
    question: What does a given response policy rule do for my DNS responses?
  - id: dns.responsePolicyRules.patch
    intent: Change part of a response policy rule
    question: Can I change just the behavior of a response policy rule without resending the rest?
  - id: dns.responsePolicyRules.update
    intent: Replace a response policy rule
    question: How do I overwrite a whole response policy rule with new behavior?
  - id: dns.responsePolicyRules.delete
    intent: Delete a response policy rule
    question: How do I remove a rule from a response policy?
  - id: dns.responsePolicyRules.list
    intent: List rules in a response policy
    question: What rules are configured in my response policy?
  - id: dns.responsePolicyRules.create
    intent: Add a rule to a response policy
    question: How do I block queries for a domain with a response policy rule?
  phrasing_ops: 6
  slug: google-cloud-dns-responsepolicyrules-api
- baseURL: https://dns.googleapis.com
  baseurl_source: declared
  description: The Resource Record Sets API from Google Cloud DNS — 2 operation(s) for resource record sets.
  name: Google Cloud DNS Resource Record Sets API
  phrasing_intents:
  - id: dns.resourceRecordSets.create
    intent: Create a DNS resource record
    question: How do I add a new A or CNAME record to my managed zone?
  - id: dns.resourceRecordSets.list
    intent: List DNS resource record sets
    question: Which A, MX or TXT records exist in my managed zone?
  - id: dns.resourceRecordSets.delete
    intent: Delete a DNS record set
    question: How do I remove an A or MX record from a managed zone?
  - id: dns.resourceRecordSets.patch
    intent: Update a DNS resource record
    question: How do I change which IP a CNAME record resolves to?
  - id: dns.resourceRecordSets.get
    intent: Get a DNS record set
    question: What records are defined for a given hostname and type?
  phrasing_ops: 5
  slug: google-cloud-dns-resource-record-sets-api
artifact_total: 60
collections:
- collection_type: postman
  name: Google Cloud DNS Changes API
  slug: postman-google-cloud-dns-changes-api
- collection_type: postman
  name: Google Cloud DNS Changes ManagedZones API
  slug: postman-google-cloud-dns-managedzones-api
- collection_type: postman
  name: Google Cloud DNS Changes Policies API
  slug: postman-google-cloud-dns-policies-api
- collection_type: postman
  name: Google Cloud DNS Changes ResourceRecordSets API
  slug: postman-google-cloud-dns-resourcerecordsets-api
- collection_type: open
  name: Google Cloud DNS API
  slug: open-dns
- collection_type: open
  name: Google Cloud DNS Changes API
  slug: open-google-cloud-dns-changes-api
- collection_type: open
  name: Google Cloud DNS Changes ManagedZones API
  slug: open-google-cloud-dns-managedzones-api
- collection_type: open
  name: Google Cloud DNS Changes Policies API
  slug: open-google-cloud-dns-policies-api
- collection_type: open
  name: Google Cloud DNS Changes ResourceRecordSets API
  slug: open-google-cloud-dns-resourcerecordsets-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/rules/google-cloud-dns-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dns-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/rules/google-cloud-dns-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dns-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/json-ld/google-cloud-dns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-dns-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/vocabulary/google-cloud-dns-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-dns-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/data-model/google-cloud-dns-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-dns-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dns/cli/google-cloud-dns-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-dns-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dns/changelog/google-cloud-dns-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-dns-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/conventions/google-cloud-dns-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-dns-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/lifecycle/google-cloud-dns-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-dns-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/errors/google-cloud-dns-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-dns-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/conformance/google-cloud-dns-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-dns-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-dns/llms/google-cloud-dns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-dns-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-dns/well-known/google-cloud-dns-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-dns-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-dns/well-known/google-cloud-dns-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-dns-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dns/hosts/google-cloud-dns-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-dns-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dns/packages/google-cloud-dns-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-dns-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dns/packages/google-cloud-dns-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-dns-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794446622883506
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dns/finops/google-cloud-dns-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-dns-finops.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dns/rate-limits/google-cloud-dns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-dns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dns/plans/google-cloud-dns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-dns-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-dns/capabilities/google-cloud-dns-capability-edges.yml
  title: Google Cloud DNS Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-dns-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-dns/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-dns/agentic-access/google-cloud-dns-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-dns-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dns/security/google-cloud-dns-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-dns-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dns/security/google-cloud-dns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-dns-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dns/authentication/google-cloud-dns-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-dns-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dns/scopes/google-cloud-dns-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-dns-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/dns
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/dns/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/dns/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/dns/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/dns/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-dns/json-ld/dns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dns-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dns/terms/google-cloud-dns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-dns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dns/eligibility/google-cloud-dns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-dns-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dns/data-license/google-cloud-dns-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-dns-data-license.yml
created: '2026-03-13'
description: Google Cloud DNS is a scalable, reliable, and managed authoritative Domain Name System (DNS) service running on the same infrastructure as Google. It provides low-latency, high-availability DNS serving with 100% uptime SLA, supporting both public and private DNS zones for domain name resolution.
finops:
- has_sources: true
  method: derived
  name: Google Cloud DNS Finops
  primary_unit: 1,000,000 queries
  service_category: ''
  slug: google-cloud-dns-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-dns.png
json_schemas:
- name: Google Cloud DNS Managed Zone
  property_count: 8
  slug: dns-managedzone
- name: DnsKey
  property_count: 11
  slug: google-cloud-dns-dns-key
- name: DnsKeysListResponse
  property_count: 3
  slug: google-cloud-dns-dns-keys-list-response
- name: Empty
  property_count: 0
  slug: google-cloud-dns-empty
- name: GoogleIamV1Policy
  property_count: 4
  slug: google-cloud-dns-google-iam-v1-policy
- name: GoogleIamV1SetIamPolicyRequest
  property_count: 2
  slug: google-cloud-dns-google-iam-v1-set-iam-policy-request
- name: GoogleIamV1TestIamPermissionsRequest
  property_count: 1
  slug: google-cloud-dns-google-iam-v1-test-iam-permissions-request
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-cloud-dns-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-cloud-dns-google-longrunning-operation
- name: ListLocationsResponse
  property_count: 2
  slug: google-cloud-dns-list-locations-response
- name: ListOutboundEndpointsResponse
  property_count: 3
  slug: google-cloud-dns-list-outbound-endpoints-response
- name: Location
  property_count: 5
  slug: google-cloud-dns-location
- name: ManagedZoneOperationsListResponse
  property_count: 3
  slug: google-cloud-dns-managed-zone-operations-list-response
- name: ManagedZone
  property_count: 17
  slug: google-cloud-dns-managed-zone
- name: ManagedZonesListResponse
  property_count: 3
  slug: google-cloud-dns-managed-zones-list-response
- name: Operation
  property_count: 8
  slug: google-cloud-dns-operation
- name: OutboundEndpoint
  property_count: 10
  slug: google-cloud-dns-outbound-endpoint
- name: Project
  property_count: 4
  slug: google-cloud-dns-project
- name: ResponsePoliciesListResponse
  property_count: 2
  slug: google-cloud-dns-response-policies-list-response
- name: ResponsePoliciesPatchResponse
  property_count: 1
  slug: google-cloud-dns-response-policies-patch-response
- name: ResponsePoliciesUpdateResponse
  property_count: 1
  slug: google-cloud-dns-response-policies-update-response
- name: ResponsePolicyRule
  property_count: 5
  slug: google-cloud-dns-response-policy-rule
- name: ResponsePolicyRulesListResponse
  property_count: 2
  slug: google-cloud-dns-response-policy-rules-list-response
- name: ResponsePolicyRulesPatchResponse
  property_count: 1
  slug: google-cloud-dns-response-policy-rules-patch-response
- name: ResponsePolicyRulesUpdateResponse
  property_count: 1
  slug: google-cloud-dns-response-policy-rules-update-response
- name: ResponsePolicy
  property_count: 7
  slug: google-cloud-dns-response-policy
jsonld:
- class_count: 11
  name: Dns Context
  property_count: 3
  slug: dns-context
- class_count: 76
  name: Google Cloud Dns Context
  property_count: 162
  slug: google-cloud-dns-context
layout: provider
modified: '2026-05-19'
name: Google Cloud DNS
nav: Providers
network: true
overview: 'Google Cloud DNS publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Changes API, Policies API, Cloud Dns Locations API, and 9 more. Tagged areas include DNS, Domain Names, Google Cloud, Name Resolution, and Networking.


  The Google Cloud DNS catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud DNS''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 39 more developer resources.'
plans:
- name: Google Cloud DNS Plans Pricing
  plan_count: 14
  slug: google-cloud-dns-plans-pricing
- name: Google Cloud DNS Price Estimates
  plan_count: 0
  slug: google-cloud-dns-price-estimates
random_paper: 27
rate_limits:
- limit_count: 4
  name: Google Cloud DNS Rate Limits
  slug: google-cloud-dns-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud DNS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-dns-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud DNS API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: google-cloud-dns-rules
scopes:
- name: Google Cloud DNS Scopes
  scope_count: 2
  slug: google-cloud-dns-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.25
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 70.9
    discoverability: 89.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-dns/google-cloud-dns-2026-06-20T182106.png
security:
- kind: authentication
  name: Google Cloud DNS Authentication
  slug: google-cloud-dns-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud DNS Domain Security
  slug: google-cloud-dns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud DNS Vulnerability Disclosure
  slug: google-cloud-dns-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-dns
tags:
- DNS
- Domain Names
- Google Cloud
- Name Resolution
- Networking
website: https://www.google.com/
---
