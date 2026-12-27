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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Amazon Cloud Map Agentic Access
  operation_count: 30
  slug: amazon-cloud-map-agentic-access
  summary_line: 30 operations · 19 acting
api_count: 5
apis:
- baseURL: https://servicediscovery.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for registering and discovering service instances
  name: Amazon Cloud Map Instances API
  phrasing_intents:
  - id: DeregisterInstance
    intent: Deregister a Cloud Map instance
    question: How do I stop Cloud Map from publishing DNS records for an instance?
  - id: GetInstance
    intent: Get a Cloud Map instance
    question: What attributes are set on a registered Cloud Map instance?
  - id: ListInstances
    intent: List instances of a Cloud Map service
    question: Which instances have been registered for a service?
  - id: RegisterInstance
    intent: Register a Cloud Map instance
    question: How do I register an instance so Cloud Map publishes DNS records for it?
  - id: DiscoverInstances
    intent: Discover instances of a Cloud Map service
    question: How can I find healthy instances of a service to send traffic to?
  phrasing_ops: 5
  slug: amazon-cloud-map-instances-api
- baseURL: https://servicediscovery.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing service discovery namespaces
  name: Amazon Cloud Map Namespaces API
  phrasing_intents:
  - id: DeleteNamespace
    intent: Delete a Cloud Map namespace
    question: How do I delete a namespace from my account?
  - id: GetNamespace
    intent: Get a Cloud Map namespace
    question: What type and settings does a namespace have?
  - id: ListNamespaces
    intent: List Cloud Map namespaces
    question: Which namespaces have I created or been shared with?
  phrasing_ops: 3
  slug: amazon-cloud-map-namespaces-api
- baseURL: https://servicediscovery.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing services within namespaces
  name: Amazon Cloud Map Services API
  phrasing_intents:
  - id: CreateService
    intent: Create a Cloud Map service
    question: How do I define a new service in Cloud Map with DNS records?
  - id: DeleteService
    intent: Delete a Cloud Map service
    question: How do I remove a service from Cloud Map?
  - id: GetService
    intent: Get a Cloud Map service's settings
    question: What are the current settings of a Cloud Map service?
  - id: ListServices
    intent: List Cloud Map services
    question: Which services are registered in my Cloud Map namespaces?
  - id: UpdateService
    intent: Update a Cloud Map service
    question: How do I change the TTL of a service's DNS records?
  phrasing_ops: 5
  slug: amazon-cloud-map-services-api
- baseURL: https://servicediscovery.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Map Operations API from Amazon Cloud Map — 14 operation(s) for cloud map operations.
  name: Amazon Cloud Map Cloud Map Operations API
  phrasing_intents:
  - id: DiscoverInstances
    intent: Discover instances in a namespace
    question: How do I find the instances registered in a Cloud Map namespace and service?
  - id: DiscoverInstancesRevision
    intent: Get the revision of an instance
    question: What is the current revision number for a service instance?
  - id: GetOperation
    intent: Get a Cloud Map operation
    question: How do I check the status of a long-running Cloud Map operation?
  - id: ListOperations
    intent: List Cloud Map operations
    question: Which Cloud Map operations have I run recently?
  - id: CreateHttpNamespace
    intent: Create an HTTP namespace
    question: How do I create an HTTP namespace for service discovery?
  - id: UpdateHttpNamespace
    intent: Update an HTTP namespace
    question: How do I rename or update an existing HTTP namespace?
  - id: CreatePrivateDnsNamespace
    intent: Create a private DNS namespace
    question: How do I create a private DNS namespace visible only inside a VPC?
  - id: UpdatePrivateDnsNamespace
    intent: Update a private DNS namespace
    question: How do I change the properties of an existing private DNS namespace?
  phrasing_ops: 15
  slug: amazon-cloud-map-operations-api
- baseURL: https://servicediscovery.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Map Service Attribute API from Amazon Cloud Map — 3 operation(s) for cloud map service attribute.
  name: Amazon Cloud Map Cloud Map Service Attribute API
  phrasing_intents:
  - id: DeleteServiceAttributes
    intent: Delete attributes from a service
    question: How do I remove specific attributes from a Cloud Map service?
  - id: GetServiceAttributes
    intent: Get the attributes of a service
    question: What attributes are set on a Cloud Map service?
  - id: UpdateServiceAttributes
    intent: Set attributes on a service
    question: How do I add attributes to a Cloud Map service?
  phrasing_ops: 3
  slug: amazon-cloud-map-service-attribute-api
artifact_total: 92
collections:
- collection_type: open
  name: Amazon Cloud Map Instances API
  slug: open-amazon-cloud-map-instances-api
- collection_type: open
  name: Amazon Cloud Map Instances Namespaces API
  slug: open-amazon-cloud-map-namespaces-api
- collection_type: open
  name: Amazon Cloud Map Instances Services API
  slug: open-amazon-cloud-map-services-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-map/finops/amazon-cloud-map-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloud-map-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloud-map/rate-limits/amazon-cloud-map-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloud-map-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/rules/amazon-cloud-map-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-map-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/rules/amazon-cloud-map-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-map-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/rules/amazon-cloud-map-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-map-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/vocabulary/amazon-cloud-map-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloud-map-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/data-model/amazon-cloud-map-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloud-map-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-map/cli/amazon-cloud-map-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cloud-map-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/general/latest/gr/aws-service-deprecation.html
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/hosts/amazon-cloud-map-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloud-map-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/vendors/amazon-cloud-map-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloud-map-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-map/packages/amazon-cloud-map-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloud-map-packages.yml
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
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-map/plans/amazon-cloud-map-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloud-map-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cloud-map/overview
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-map/mcp/amazon-cloud-map-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-cloud-map-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/overlays/amazon-cloud-map-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cloud-map-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-map/agentic-access/amazon-cloud-map-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloud-map-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-map/security/amazon-cloud-map-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloud-map-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-map/security/amazon-cloud-map-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloud-map-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-map/security/amazon-cloud-map-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloud-map-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-map/authentication/amazon-cloud-map-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloud-map-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloud-map/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloud-map/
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
  url: https://aws.amazon.com/blogs/compute/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudmap/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-cloud-map
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/rules/amazon-cloud-map-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloud-map-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/vocabulary/amazon-cloud-map-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloud-map-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-map/packages/amazon-cloud-map-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloud-map-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-map/well-known/amazon-cloud-map-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloud-map-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-map/well-known/amazon-cloud-map-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloud-map-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-map/llms/amazon-cloud-map-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloud-map-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/conformance/amazon-cloud-map-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cloud-map-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-map/lifecycle/amazon-cloud-map-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cloud-map-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-map/terms/amazon-cloud-map-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloud-map-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/privacy/amazon-cloud-map-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloud-map-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/compliance/amazon-cloud-map-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloud-map-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-map/eligibility/amazon-cloud-map-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloud-map-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-map/data-license/amazon-cloud-map-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-cloud-map-data-license.yml
created: '2026-03-16'
description: Amazon Cloud Map is a cloud resource discovery service that maintains an updated registry of application resources and their locations. Define custom names for application resources and use Cloud Map to dynamically discover service dependencies with integrated health checking and automatic updates.
examples:
- key_count: 5
  name: Cloud Map Create Service Request Example
  slug: cloud-map-create-service-request-example
- key_count: 1
  name: Cloud Map Create Service Response Example
  slug: cloud-map-create-service-response-example
- key_count: 4
  name: Cloud Map Discover Instances Request Example
  slug: cloud-map-discover-instances-request-example
- key_count: 1
  name: Cloud Map Discover Instances Response Example
  slug: cloud-map-discover-instances-response-example
- key_count: 5
  name: Cloud Map Http Instance Summary Example
  slug: cloud-map-http-instance-summary-example
- key_count: 2
  name: Cloud Map Instance Example
  slug: cloud-map-instance-example
- key_count: 2
  name: Cloud Map List Instances Response Example
  slug: cloud-map-list-instances-response-example
- key_count: 2
  name: Cloud Map List Namespaces Response Example
  slug: cloud-map-list-namespaces-response-example
- key_count: 2
  name: Cloud Map List Services Response Example
  slug: cloud-map-list-services-response-example
- key_count: 6
  name: Cloud Map Namespace Example
  slug: cloud-map-namespace-example
- key_count: 3
  name: Cloud Map Register Instance Request Example
  slug: cloud-map-register-instance-request-example
- key_count: 1
  name: Cloud Map Register Instance Response Example
  slug: cloud-map-register-instance-response-example
- key_count: 6
  name: Cloud Map Service Example
  slug: cloud-map-service-example
features:
- description: Maintain an up-to-date registry of application resources with custom naming.
  name: Service Registry
- description: Continuously monitor health of every IP-based component and route only to healthy endpoints.
  name: Health Monitoring
- description: Automatically update service registries as services scale up or down.
  name: Dynamic Discovery
- description: Define custom names for application resources rather than hardcoding IP addresses.
  name: Custom Names
- description: Maintain service registries across different deployment environments, regions, and application versions.
  name: Multi-Environment Support
finops:
- has_sources: true
  method: derived
  name: Amazon Cloud Map Finops
  primary_unit: registered resource
  service_category: ''
  slug: amazon-cloud-map-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloud-map.png
integrations:
- description: Automatically register ECS task IPs in Cloud Map as containers launch.
  name: Amazon ECS
- description: Integrate Kubernetes service discovery with Cloud Map for hybrid environments.
  name: Amazon EKS
- description: DNS-based service discovery backed by Route 53 private hosted zones.
  name: Amazon Route 53
- description: Use Cloud Map as the service registry for App Mesh virtual services.
  name: AWS App Mesh
- description: Control access to Cloud Map namespaces with IAM policies.
  name: AWS IAM
json_schemas:
- name: CreateHttpNamespaceRequest
  property_count: 4
  slug: amazon-cloud-map-create-http-namespace-request
- name: CreatePrivateDnsNamespaceRequest
  property_count: 6
  slug: amazon-cloud-map-create-private-dns-namespace-request
- name: CreatePublicDnsNamespaceRequest
  property_count: 5
  slug: amazon-cloud-map-create-public-dns-namespace-request
- name: DeleteServiceAttributesRequest
  property_count: 2
  slug: amazon-cloud-map-delete-service-attributes-request
- name: DeleteServiceAttributesResponse
  property_count: 0
  slug: amazon-cloud-map-delete-service-attributes-response
- name: DeregisterInstanceRequest
  property_count: 2
  slug: amazon-cloud-map-deregister-instance-request
- name: DiscoverInstancesRequest
  property_count: 7
  slug: amazon-cloud-map-discover-instances-request
- name: DiscoverInstancesRevisionRequest
  property_count: 3
  slug: amazon-cloud-map-discover-instances-revision-request
- name: GetInstanceRequest
  property_count: 2
  slug: amazon-cloud-map-get-instance-request
- name: GetInstancesHealthStatusRequest
  property_count: 4
  slug: amazon-cloud-map-get-instances-health-status-request
- name: GetServiceAttributesRequest
  property_count: 1
  slug: amazon-cloud-map-get-service-attributes-request
- name: GetServiceAttributesResponse
  property_count: 1
  slug: amazon-cloud-map-get-service-attributes-response
- name: ListInstancesRequest
  property_count: 3
  slug: amazon-cloud-map-list-instances-request
- name: ListInstancesResponse
  property_count: 3
  slug: amazon-cloud-map-list-instances-response
- name: ListOperationsRequest
  property_count: 3
  slug: amazon-cloud-map-list-operations-request
- name: RegisterInstanceRequest
  property_count: 4
  slug: amazon-cloud-map-register-instance-request
- name: UpdateServiceAttributesRequest
  property_count: 2
  slug: amazon-cloud-map-update-service-attributes-request
- name: UpdateServiceAttributesResponse
  property_count: 0
  slug: amazon-cloud-map-update-service-attributes-response
- name: CreateServiceRequest
  property_count: 5
  slug: cloud-map-create-service-request
- name: CreateServiceResponse
  property_count: 1
  slug: cloud-map-create-service-response
- name: DiscoverInstancesRequest
  property_count: 4
  slug: cloud-map-discover-instances-request
- name: DiscoverInstancesResponse
  property_count: 1
  slug: cloud-map-discover-instances-response
- name: HttpInstanceSummary
  property_count: 5
  slug: cloud-map-http-instance-summary
- name: Instance
  property_count: 2
  slug: cloud-map-instance
- name: ListInstancesResponse
  property_count: 2
  slug: cloud-map-list-instances-response
- name: ListNamespacesResponse
  property_count: 2
  slug: cloud-map-list-namespaces-response
- name: ListServicesResponse
  property_count: 2
  slug: cloud-map-list-services-response
- name: Namespace
  property_count: 6
  slug: cloud-map-namespace
- name: RegisterInstanceRequest
  property_count: 3
  slug: cloud-map-register-instance-request
- name: RegisterInstanceResponse
  property_count: 1
  slug: cloud-map-register-instance-response
- name: Service
  property_count: 6
  slug: cloud-map-service
json_structures:
- name: Cloud Map Create Service Request Structure
  property_count: 5
  slug: cloud-map-create-service-request-structure
- name: Cloud Map Create Service Response Structure
  property_count: 1
  slug: cloud-map-create-service-response-structure
- name: Cloud Map Discover Instances Request Structure
  property_count: 4
  slug: cloud-map-discover-instances-request-structure
- name: Cloud Map Discover Instances Response Structure
  property_count: 1
  slug: cloud-map-discover-instances-response-structure
- name: Cloud Map Http Instance Summary Structure
  property_count: 5
  slug: cloud-map-http-instance-summary-structure
- name: Cloud Map Instance Structure
  property_count: 2
  slug: cloud-map-instance-structure
- name: Cloud Map List Instances Response Structure
  property_count: 2
  slug: cloud-map-list-instances-response-structure
- name: Cloud Map List Namespaces Response Structure
  property_count: 2
  slug: cloud-map-list-namespaces-response-structure
- name: Cloud Map List Services Response Structure
  property_count: 2
  slug: cloud-map-list-services-response-structure
- name: Cloud Map Namespace Structure
  property_count: 6
  slug: cloud-map-namespace-structure
- name: Cloud Map Register Instance Request Structure
  property_count: 3
  slug: cloud-map-register-instance-request-structure
- name: Cloud Map Register Instance Response Structure
  property_count: 1
  slug: cloud-map-register-instance-response-structure
- name: Cloud Map Service Structure
  property_count: 6
  slug: cloud-map-service-structure
jsonld:
- class_count: 15
  name: Amazon Cloud Map Context
  property_count: 20
  slug: amazon-cloud-map-context
layout: provider
modified: '2026-06-20'
name: Amazon Cloud Map
nav: Providers
network: true
overview: 'Amazon Cloud Map is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Instances API, Namespaces API, Services API, and 2 more. Tagged areas include Amazon Web Services, Cloud Map, Service Discovery, Microservices, and DNS.


  The Amazon Cloud Map catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Cloud Map''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 45 more developer resources.'
plans:
- name: Amazon Cloud Map Plans Pricing
  plan_count: 2
  slug: amazon-cloud-map-plans-pricing
- name: Amazon Cloud Map Price Estimates
  plan_count: 0
  slug: amazon-cloud-map-price-estimates
random_paper: 29
rate_limits:
- limit_count: 7
  name: Amazon Cloud Map Rate Limits
  slug: amazon-cloud-map-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Cloud Map — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cloud-map-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Cloud Map API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-cloud-map-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Cloud Map API Rules
  rule_count: 26
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 12
  slug: amazon-cloud-map-spectral-rules
score:
  band: exemplar
  composite: 78.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 75.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.66
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 84.2
    developer_ergonomics: 80.2
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 78.7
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-cloud-map/amazon-cloud-map-2026-07-25T195942.png
security:
- kind: authentication
  name: Amazon Cloud Map Authentication
  slug: amazon-cloud-map-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Cloud Map Domain Security
  slug: amazon-cloud-map-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Cloud Map Vulnerability Disclosure
  slug: amazon-cloud-map-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Cloud Map Trust Center
  slug: amazon-cloud-map-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloud-map
tags:
- Amazon Web Services
- Cloud Map
- Service Discovery
- Microservices
- DNS
use_cases:
- description: Enable services to locate dependencies in dynamic container environments with ECS and EKS.
  name: Microservice Discovery
- description: Ensure traffic routes only to verified healthy service endpoints.
  name: Health-Based Routing
- description: Automatically register and deregister services during CI/CD pipeline deployments.
  name: CI/CD Integration
- description: Discover services across multiple AWS regions with a unified namespace.
  name: Multi-Region Service Mesh
website: https://aws.amazon.com/cloud-map/
---
