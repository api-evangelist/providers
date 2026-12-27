---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 16.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Amazon Verified Access Agentic Access
  operation_count: 26
  slug: amazon-verified-access-agentic-access
  summary_line: 26 operations · 23 acting
api_count: 26
apis:
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The AttachVerifiedAccessTrustProvider API from Amazon Verified Access — 1 operation(s) for attachverifiedaccesstrustprovider.
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider API
  phrasing_intents:
  - id: AttachVerifiedAccessTrustProvider
    intent: Attach a trust provider to a Verified Access group
    question: How do I attach a trust provider to a Verified Access group?
  phrasing_ops: 1
  slug: amazon-verified-access-attachverifiedaccesstrustprovider-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The CreateVerifiedAccessEndpoint API from Amazon Verified Access — 1 operation(s) for createverifiedaccessendpoint.
  name: Amazon Verified Access CreateVerifiedAccessEndpoint API
  phrasing_intents:
  - id: CreateVerifiedAccessEndpoint
    intent: Create a Verified Access endpoint
    question: How do I set up a Verified Access endpoint for my network?
  phrasing_ops: 1
  slug: amazon-verified-access-createverifiedaccessendpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The CreateVerifiedAccessGroup API from Amazon Verified Access — 1 operation(s) for createverifiedaccessgroup.
  name: Amazon Verified Access CreateVerifiedAccessGroup API
  phrasing_intents:
  - id: CreateVerifiedAccessGroup
    intent: Create a Verified Access group
    question: How do I create a Verified Access group for my application?
  phrasing_ops: 1
  slug: amazon-verified-access-createverifiedaccessgroup-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The CreateVerifiedAccessInstance API from Amazon Verified Access — 1 operation(s) for createverifiedaccessinstance.
  name: Amazon Verified Access CreateVerifiedAccessInstance API
  phrasing_intents:
  - id: CreateVerifiedAccessInstance
    intent: Create a Verified Access instance
    question: How do I set up Verified Access for my EC2 instances?
  phrasing_ops: 1
  slug: amazon-verified-access-createverifiedaccessinstance-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The CreateVerifiedAccessTrustProvider API from Amazon Verified Access — 1 operation(s) for createverifiedaccesstrustprovider.
  name: Amazon Verified Access CreateVerifiedAccessTrustProvider API
  phrasing_intents:
  - id: CreateVerifiedAccessTrustProvider
    intent: Create a Verified Access trust provider
    question: How do I create a trust provider for Verified Access?
  phrasing_ops: 1
  slug: amazon-verified-access-createverifiedaccesstrustprovider-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DeleteVerifiedAccessEndpoint API from Amazon Verified Access — 1 operation(s) for deleteverifiedaccessendpoint.
  name: Amazon Verified Access DeleteVerifiedAccessEndpoint API
  phrasing_intents:
  - id: DeleteVerifiedAccessEndpoint
    intent: Delete a Verified Access endpoint
    question: How do I remove a Verified Access endpoint from my account?
  phrasing_ops: 1
  slug: amazon-verified-access-deleteverifiedaccessendpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DeleteVerifiedAccessGroup API from Amazon Verified Access — 1 operation(s) for deleteverifiedaccessgroup.
  name: Amazon Verified Access DeleteVerifiedAccessGroup API
  phrasing_intents:
  - id: DeleteVerifiedAccessGroup
    intent: Delete a Verified Access group
    question: How do I delete a Verified Access group?
  phrasing_ops: 1
  slug: amazon-verified-access-deleteverifiedaccessgroup-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DeleteVerifiedAccessInstance API from Amazon Verified Access — 1 operation(s) for deleteverifiedaccessinstance.
  name: Amazon Verified Access DeleteVerifiedAccessInstance API
  phrasing_intents:
  - id: DeleteVerifiedAccessInstance
    intent: Delete a Verified Access instance
    question: How do I delete a Verified Access instance?
  phrasing_ops: 1
  slug: amazon-verified-access-deleteverifiedaccessinstance-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DeleteVerifiedAccessTrustProvider API from Amazon Verified Access — 1 operation(s) for deleteverifiedaccesstrustprovider.
  name: Amazon Verified Access DeleteVerifiedAccessTrustProvider API
  phrasing_intents:
  - id: DeleteVerifiedAccessTrustProvider
    intent: Delete a Verified Access trust provider
    question: How do I remove a Verified Access trust provider?
  phrasing_ops: 1
  slug: amazon-verified-access-deleteverifiedaccesstrustprovider-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DescribeVerifiedAccessEndpoints API from Amazon Verified Access — 1 operation(s) for describeverifiedaccessendpoints.
  name: Amazon Verified Access DescribeVerifiedAccessEndpoints API
  phrasing_intents:
  - id: DescribeVerifiedAccessEndpoints
    intent: Describe Verified Access endpoints
    question: What are the details of my Verified Access endpoints?
  phrasing_ops: 1
  slug: amazon-verified-access-describeverifiedaccessendpoints-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DescribeVerifiedAccessGroups API from Amazon Verified Access — 1 operation(s) for describeverifiedaccessgroups.
  name: Amazon Verified Access DescribeVerifiedAccessGroups API
  phrasing_intents:
  - id: DescribeVerifiedAccessGroups
    intent: Describe Verified Access groups
    question: What are the settings of my Verified Access groups?
  phrasing_ops: 1
  slug: amazon-verified-access-describeverifiedaccessgroups-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DescribeVerifiedAccessInstanceLoggingConfigurations API from Amazon Verified Access — 1 operation(s) for describeverifiedaccessinstanceloggingconfigurations.
  name: Amazon Verified Access DescribeVerifiedAccessInstanceLoggingConfigurations API
  phrasing_intents:
  - id: DescribeVerifiedAccessInstanceLoggingConfigurations
    intent: Describe Verified Access instance logging
    question: How do I see the logging configuration of a Verified Access instance?
  phrasing_ops: 1
  slug: amazon-verified-access-describeverifiedaccessinstanceloggingconfigurations-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DescribeVerifiedAccessInstances API from Amazon Verified Access — 1 operation(s) for describeverifiedaccessinstances.
  name: Amazon Verified Access DescribeVerifiedAccessInstances API
  phrasing_intents:
  - id: DescribeVerifiedAccessInstances
    intent: Describe Verified Access instances
    question: What instances of Verified Access are configured for my Verified Access groups?
  phrasing_ops: 1
  slug: amazon-verified-access-describeverifiedaccessinstances-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DescribeVerifiedAccessTrustProviders API from Amazon Verified Access — 1 operation(s) for describeverifiedaccesstrustproviders.
  name: Amazon Verified Access DescribeVerifiedAccessTrustProviders API
  phrasing_intents:
  - id: DescribeVerifiedAccessTrustProviders
    intent: Describe Verified Access trust providers
    question: What trust providers are configured for Verified Access?
  phrasing_ops: 1
  slug: amazon-verified-access-describeverifiedaccesstrustproviders-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The DetachVerifiedAccessTrustProvider API from Amazon Verified Access — 1 operation(s) for detachverifiedaccesstrustprovider.
  name: Amazon Verified Access DetachVerifiedAccessTrustProvider API
  phrasing_intents:
  - id: DetachVerifiedAccessTrustProvider
    intent: Detach a Verified Access trust provider
    question: How do I detach a Verified Access trust provider from a network?
  phrasing_ops: 1
  slug: amazon-verified-access-detachverifiedaccesstrustprovider-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ExportVerifiedAccessInstanceClientConfiguration API from Amazon Verified Access — 1 operation(s) for exportverifiedaccessinstanceclientconfiguration.
  name: Amazon Verified Access ExportVerifiedAccessInstanceClientConfiguration API
  phrasing_intents:
  - id: ExportVerifiedAccessInstanceClientConfiguration
    intent: Export a Verified Access client configuration
    question: How do I download the client configuration for a Verified Access instance?
  phrasing_ops: 1
  slug: amazon-verified-access-exportverifiedaccessinstanceclientconfiguration-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The GetVerifiedAccessEndpointPolicy API from Amazon Verified Access — 1 operation(s) for getverifiedaccessendpointpolicy.
  name: Amazon Verified Access GetVerifiedAccessEndpointPolicy API
  phrasing_intents:
  - id: GetVerifiedAccessEndpointPolicy
    intent: Get a Verified Access endpoint's policy
    question: What policy is attached to a Verified Access endpoint?
  phrasing_ops: 1
  slug: amazon-verified-access-getverifiedaccessendpointpolicy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The GetVerifiedAccessEndpointTargets API from Amazon Verified Access — 1 operation(s) for getverifiedaccessendpointtargets.
  name: Amazon Verified Access GetVerifiedAccessEndpointTargets API
  phrasing_intents:
  - id: GetVerifiedAccessEndpointTargets
    intent: List targets of a Verified Access endpoint
    question: Which verified access endpoints are attached to a Verified Access endpoint?
  phrasing_ops: 1
  slug: amazon-verified-access-getverifiedaccessendpointtargets-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The GetVerifiedAccessGroupPolicy API from Amazon Verified Access — 1 operation(s) for getverifiedaccessgrouppolicy.
  name: Amazon Verified Access GetVerifiedAccessGroupPolicy API
  phrasing_intents:
  - id: GetVerifiedAccessGroupPolicy
    intent: Get a Verified Access group policy
    question: What does a Verified Access group policy contain?
  phrasing_ops: 1
  slug: amazon-verified-access-getverifiedaccessgrouppolicy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessEndpoint API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessendpoint.
  name: Amazon Verified Access ModifyVerifiedAccessEndpoint API
  phrasing_intents:
  - id: ModifyVerifiedAccessEndpoint
    intent: Modify a Verified Access endpoint
    question: How do I change the settings of a Verified Access endpoint?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessendpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessEndpointPolicy API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessendpointpolicy.
  name: Amazon Verified Access ModifyVerifiedAccessEndpointPolicy API
  phrasing_intents:
  - id: ModifyVerifiedAccessEndpointPolicy
    intent: Update a Verified Access endpoint's policy
    question: How do I change the policy on a Verified Access endpoint?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessendpointpolicy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessGroup API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessgroup.
  name: Amazon Verified Access ModifyVerifiedAccessGroup API
  phrasing_intents:
  - id: ModifyVerifiedAccessGroup
    intent: Modify a Verified Access group
    question: Can I change the settings of a Verified Access group?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessgroup-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessGroupPolicy API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessgrouppolicy.
  name: Amazon Verified Access ModifyVerifiedAccessGroupPolicy API
  phrasing_intents:
  - id: ModifyVerifiedAccessGroupPolicy
    intent: Modify a Verified Access group policy
    question: How do I change the policy attached to a Verified Access group?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessgrouppolicy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessInstance API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessinstance.
  name: Amazon Verified Access ModifyVerifiedAccessInstance API
  phrasing_intents:
  - id: ModifyVerifiedAccessInstance
    intent: Modify a Verified Access instance
    question: How do I change the settings of an existing Verified Access instance?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessinstance-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessInstanceLoggingConfiguration API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccessinstanceloggingconfiguration.
  name: Amazon Verified Access ModifyVerifiedAccessInstanceLoggingConfiguration API
  phrasing_intents:
  - id: ModifyVerifiedAccessInstanceLoggingConfiguration
    intent: Change Verified Access instance logging
    question: How do I turn on or change logging for a Verified Access instance?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccessinstanceloggingconfiguration-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The ModifyVerifiedAccessTrustProvider API from Amazon Verified Access — 1 operation(s) for modifyverifiedaccesstrustprovider.
  name: Amazon Verified Access ModifyVerifiedAccessTrustProvider API
  phrasing_intents:
  - id: ModifyVerifiedAccessTrustProvider
    intent: Modify a Verified Access trust provider
    question: How do I change the settings of a Verified Access trust provider?
  phrasing_ops: 1
  slug: amazon-verified-access-modifyverifiedaccesstrustprovider-api
artifact_total: 67
collections:
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider API
  slug: open-amazon-verified-access-attachverifiedaccesstrustprovider-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider CreateVerifiedAccessEndpoint API
  slug: open-amazon-verified-access-createverifiedaccessendpoint-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider CreateVerifiedAccessGroup API
  slug: open-amazon-verified-access-createverifiedaccessgroup-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider CreateVerifiedAccessInstance API
  slug: open-amazon-verified-access-createverifiedaccessinstance-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider CreateVerifiedAccessTrustProvider API
  slug: open-amazon-verified-access-createverifiedaccesstrustprovider-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DeleteVerifiedAccessEndpoint API
  slug: open-amazon-verified-access-deleteverifiedaccessendpoint-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DeleteVerifiedAccessGroup API
  slug: open-amazon-verified-access-deleteverifiedaccessgroup-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DeleteVerifiedAccessInstance API
  slug: open-amazon-verified-access-deleteverifiedaccessinstance-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DeleteVerifiedAccessTrustProvider API
  slug: open-amazon-verified-access-deleteverifiedaccesstrustprovider-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DescribeVerifiedAccessEndpoints API
  slug: open-amazon-verified-access-describeverifiedaccessendpoints-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DescribeVerifiedAccessGroups API
  slug: open-amazon-verified-access-describeverifiedaccessgroups-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DescribeVerifiedAccessInstanceLoggingConfigurations API
  slug: open-amazon-verified-access-describeverifiedaccessinstanceloggingconfigurations-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DescribeVerifiedAccessInstances API
  slug: open-amazon-verified-access-describeverifiedaccessinstances-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DescribeVerifiedAccessTrustProviders API
  slug: open-amazon-verified-access-describeverifiedaccesstrustproviders-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider DetachVerifiedAccessTrustProvider API
  slug: open-amazon-verified-access-detachverifiedaccesstrustprovider-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ExportVerifiedAccessInstanceClientConfiguration API
  slug: open-amazon-verified-access-exportverifiedaccessinstanceclientconfiguration-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider GetVerifiedAccessEndpointPolicy API
  slug: open-amazon-verified-access-getverifiedaccessendpointpolicy-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider GetVerifiedAccessEndpointTargets API
  slug: open-amazon-verified-access-getverifiedaccessendpointtargets-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider GetVerifiedAccessGroupPolicy API
  slug: open-amazon-verified-access-getverifiedaccessgrouppolicy-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessEndpoint API
  slug: open-amazon-verified-access-modifyverifiedaccessendpoint-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessEndpointPolicy API
  slug: open-amazon-verified-access-modifyverifiedaccessendpointpolicy-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessGroup API
  slug: open-amazon-verified-access-modifyverifiedaccessgroup-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessGroupPolicy API
  slug: open-amazon-verified-access-modifyverifiedaccessgrouppolicy-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessInstance API
  slug: open-amazon-verified-access-modifyverifiedaccessinstance-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessInstanceLoggingConfiguration API
  slug: open-amazon-verified-access-modifyverifiedaccessinstanceloggingconfiguration-api
- collection_type: open
  name: Amazon Verified Access AttachVerifiedAccessTrustProvider ModifyVerifiedAccessTrustProvider API
  slug: open-amazon-verified-access-modifyverifiedaccesstrustprovider-api
- collection_type: open
  name: Amazon Verified Access
  slug: open-amazon-verified-access
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-verified-access/rules/amazon-verified-access-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-verified-access-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-access/rules/amazon-verified-access-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-verified-access-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-access/json-ld/amazon-verified-access-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-verified-access-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-verified-access/vocabulary/amazon-verified-access-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-verified-access-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/amazon-verified-access/changelog/amazon-verified-access-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-verified-access-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-verified-access/conformance/amazon-verified-access-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-verified-access-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-verified-access/llms/amazon-verified-access-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-verified-access-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-verified-access/well-known/amazon-verified-access-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-verified-access-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-verified-access/well-known/amazon-verified-access-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-verified-access-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-access/hosts/amazon-verified-access-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-verified-access-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-access/vendors/amazon-verified-access-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-verified-access-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-access/plans/amazon-verified-access-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-verified-access-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-verified-access/rate-limits/amazon-verified-access-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-verified-access-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-access/finops/amazon-verified-access-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-verified-access-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-access/capabilities/amazon-verified-access-capability-edges.yml
  title: Amazon Verified Access Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-verified-access-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-verified-access/agentic-access/amazon-verified-access-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-verified-access-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-access/security/amazon-verified-access-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-verified-access-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-access/security/amazon-verified-access-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-verified-access-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-access/security/amazon-verified-access-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-verified-access-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/verified-access/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/verified-access/latest/ug/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-access/terms/amazon-verified-access-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-verified-access-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-access/compliance/amazon-verified-access-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-verified-access-compliance.yml
created: '2026-03-16'
description: AWS Verified Access provides secure access to corporate applications without requiring a VPN. It evaluates each application request in real time using security signals like identity, device posture, and contextual data to grant granular access only to users who meet the specified requirements.
examples:
- key_count: 2
  name: Amazon Verified Access Example
  slug: amazon-verified-access-example
features:
- description: Automate operational tasks with Amazon Verified Access.
  name: Automation
- description: Programmatic access to Amazon Verified Access resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Verified Access Finops
  primary_unit: app-hour
  service_category: ''
  slug: amazon-verified-access-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-verified-access.png
jsonld:
- class_count: 0
  name: Amazon Verified Access Context
  property_count: 0
  slug: amazon-verified-access-context
layout: provider
modified: '2026-11-11'
name: Amazon Verified Access
nav: Providers
network: true
overview: 'Amazon Verified Access is listed with 26 APIs on the [APIs.io](https://apis.io/) network, including AttachVerifiedAccessTrustProvider API, CreateVerifiedAccessEndpoint API, CreateVerifiedAccessGroup API, and 23 more. Tagged areas include Identity and Access Management, Amazon Web Services, Security, and Zero Trust.


  The Amazon Verified Access catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Verified Access'' developer surface includes sandbox, changelog, developer portal, documentation, support, signup flow, and 30 more developer resources.'
plans:
- name: Amazon Verified Access Plans Pricing
  plan_count: 4
  slug: amazon-verified-access-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 9
  name: Amazon Verified Access Rate Limits
  slug: amazon-verified-access-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Amazon Verified Access API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: amazon-verified-access-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Verified Access API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-verified-access-spectral-rules
score:
  band: strong
  composite: 64.1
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
    base: 61.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.0
    catalog_earned_first_party: 24.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 51.0
    developer_ergonomics: 48.8
    discoverability: 82.1
    operational_transparency: 71.4
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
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
screenshot: https://apis.io/screenshots/amazon-verified-access/amazon-verified-access-2026-06-20T171841.png
security:
- kind: domain-security
  name: Amazon Verified Access Domain Security
  slug: amazon-verified-access-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Verified Access Vulnerability Disclosure
  slug: amazon-verified-access-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Verified Access Trust Center
  slug: amazon-verified-access-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-verified-access
tags:
- Identity and Access Management
- Amazon Web Services
- Security
- Zero Trust
use_cases:
- description: Use Amazon Verified Access to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/verified-access/
---
