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
  band: agent-ready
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
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: AWS Elastic Beanstalk Agentic Access
  operation_count: 47
  slug: aws-elastic-beanstalk-agentic-access
  summary_line: 47 operations · 41 acting · 1 human-in-the-loop
api_count: 9
apis:
- description: Query API for creating and managing Elastic Beanstalk applications, versions, environments, configuration templates, and deployments. Requests are authenticated with AWS Signature Version 4 (SigV4) us
  name: AWS Elastic Beanstalk API
  slug: management-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Amazon Elastic Beanstalk AWS Elastic Beanstalk API API from AWS Elastic Beanstalk — 1 operation(s) for amazon elastic beanstalk aws elastic beanstalk api.
  name: AWS Elastic Beanstalk Amazon Elastic Beanstalk AWS Elastic Beanstalk API
  slug: aws-elastic-beanstalk-amazon-elastic-beanstalk-aws-elastic-beanstalk-api-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The Amazon Elastic Beanstalk AWS Elastic Beanstalk #Create… API from AWS Elastic Beanstalk — 1 operation(s) for amazon elastic beanstalk aws elastic beanstalk #create….'
  name: 'AWS Elastic Beanstalk Amazon Elastic Beanstalk AWS Elastic Beanstalk #Create… API'
  slug: aws-elastic-beanstalk-amazon-elastic-beanstalk-aws-elastic-beanstalk-create-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The Amazon Elastic Beanstalk AWS Elastic Beanstalk #Describe… API from AWS Elastic Beanstalk — 1 operation(s) for amazon elastic beanstalk aws elastic beanstalk #describe….'
  name: 'AWS Elastic Beanstalk Amazon Elastic Beanstalk AWS Elastic Beanstalk #Describe… API'
  slug: aws-elastic-beanstalk-amazon-elastic-beanstalk-aws-elastic-beanstalk-describe-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The Amazon Elastic Beanstalk AWS Elastic Beanstalk #Update… API from AWS Elastic Beanstalk — 1 operation(s) for amazon elastic beanstalk aws elastic beanstalk #update….'
  name: 'AWS Elastic Beanstalk Amazon Elastic Beanstalk AWS Elastic Beanstalk #Update… API'
  slug: aws-elastic-beanstalk-amazon-elastic-beanstalk-aws-elastic-beanstalk-update-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Elastic Beanstalk Application Version API from AWS Elastic Beanstalk — 4 operation(s) for elastic beanstalk application version.
  name: AWS Elastic Beanstalk Elastic Beanstalk Application Version API
  slug: aws-elastic-beanstalk-application-version-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Elastic Beanstalk Configuration Template API from AWS Elastic Beanstalk — 3 operation(s) for elastic beanstalk configuration template.
  name: AWS Elastic Beanstalk Elastic Beanstalk Configuration Template API
  slug: aws-elastic-beanstalk-configuration-template-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Elastic Beanstalk Operations API from AWS Elastic Beanstalk — 31 operation(s) for elastic beanstalk operations.
  name: AWS Elastic Beanstalk Elastic Beanstalk Operations API
  slug: aws-elastic-beanstalk-operations-api
- baseURL: https://elasticbeanstalk.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Elastic Beanstalk Platform Version API from AWS Elastic Beanstalk — 4 operation(s) for elastic beanstalk platform version.
  name: AWS Elastic Beanstalk Elastic Beanstalk Platform Version API
  slug: aws-elastic-beanstalk-platform-version-api
artifact_total: 51
collections:
- collection_type: open
  name: AWS Elastic Beanstalk AWS Elastic Beanstalk API API
  slug: open-aws-elastic-beanstalk-aws-elastic-beanstalk-api-api
- collection_type: open
  name: AWS Elastic Beanstalk API
  slug: open-aws-elastic-beanstalk
common:
- group: other
  href: https://artifacts.apis.io/aws-elastic-beanstalk/capabilities/aws-elastic-beanstalk-capability-edges.yml
  title: AWS Elastic Beanstalk Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-elastic-beanstalk-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/aws-elastic-beanstalk/rate-limits/aws-elastic-beanstalk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-elastic-beanstalk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-elastic-beanstalk/plans/aws-elastic-beanstalk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-elastic-beanstalk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/rules/aws-elastic-beanstalk-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-elastic-beanstalk-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/json-ld/aws-elastic-beanstalk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-elastic-beanstalk-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/vocabulary/aws-elastic-beanstalk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-elastic-beanstalk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/data-model/aws-elastic-beanstalk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-elastic-beanstalk-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-elastic-beanstalk/cli/aws-elastic-beanstalk-cli.yml
  title: ''
  type: CLI
  url: cli/aws-elastic-beanstalk-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-elastic-beanstalk/changelog/aws-elastic-beanstalk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-elastic-beanstalk-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-support-policy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/lifecycle/aws-elastic-beanstalk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-elastic-beanstalk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/errors/aws-elastic-beanstalk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-elastic-beanstalk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/errors/aws-elastic-beanstalk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-elastic-beanstalk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-elastic-beanstalk/conformance/aws-elastic-beanstalk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-elastic-beanstalk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-elastic-beanstalk/llms/aws-elastic-beanstalk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-elastic-beanstalk-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-elastic-beanstalk/well-known/aws-elastic-beanstalk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-elastic-beanstalk-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-elastic-beanstalk/well-known/aws-elastic-beanstalk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-elastic-beanstalk-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-elastic-beanstalk/hosts/aws-elastic-beanstalk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-elastic-beanstalk-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-elastic-beanstalk/vendors/aws-elastic-beanstalk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-elastic-beanstalk-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-elastic-beanstalk/packages/aws-elastic-beanstalk-packages.yml
  title: ''
  type: SDKs
  url: packages/aws-elastic-beanstalk-packages.yml
- group: build
  href: https://artifacts.apis.io/aws-elastic-beanstalk/packages/aws-elastic-beanstalk-packages.yml
  title: ''
  type: Packages
  url: packages/aws-elastic-beanstalk-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: agent
  href: https://artifacts.apis.io/aws-elastic-beanstalk/agentic-access/aws-elastic-beanstalk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-elastic-beanstalk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-elastic-beanstalk/security/aws-elastic-beanstalk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-elastic-beanstalk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-elastic-beanstalk/security/aws-elastic-beanstalk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-elastic-beanstalk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-elastic-beanstalk/security/aws-elastic-beanstalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-elastic-beanstalk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-elastic-beanstalk/authentication/aws-elastic-beanstalk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-elastic-beanstalk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/elasticbeanstalk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/elasticbeanstalk/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/elasticbeanstalk/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/feed/
- group: other
  href: https://artifacts.apis.io/aws-elastic-beanstalk/compliance/aws-elastic-beanstalk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-elastic-beanstalk-compliance.yml
created: '2026-05-11'
description: AWS Elastic Beanstalk is a Platform-as-a-Service offering that makes it easy to deploy, scale, and manage web applications and services developed in Java, .NET, PHP, Node.js, Python, Ruby, Go, and Docker on familiar AWS infrastructure. It automatically handles capacity provisioning, load balancing, auto-scaling, and health monitoring. The Elastic Beanstalk API and AWS SDKs provide programmatic access to applications, environments, and deployments using AWS Signature Version 4 authentication.
finops:
- has_sources: true
  method: derived
  name: AWS Elastic Beanstalk Finops
  primary_unit: ''
  service_category: ''
  slug: aws-elastic-beanstalk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-elastic-beanstalk.png
json_schemas:
- name: ApplicationDescriptionMessage
  property_count: 1
  slug: amazon-elastic-beanstalk-application-description-message
- name: ApplicationDescription
  property_count: 8
  slug: amazon-elastic-beanstalk-application-description
- name: ApplicationDescriptionsMessage
  property_count: 1
  slug: amazon-elastic-beanstalk-application-descriptions-message
- name: ApplicationVersionDescriptionMessage
  property_count: 1
  slug: aws-elastic-beanstalk-application-version-description-message
- name: ApplicationVersionDescriptionsMessage
  property_count: 2
  slug: aws-elastic-beanstalk-application-version-descriptions-message
- name: ConfigurationSettingsDescription
  property_count: 10
  slug: aws-elastic-beanstalk-configuration-settings-description
- name: CreateApplicationVersionMessage
  property_count: 10
  slug: aws-elastic-beanstalk-create-application-version-message
- name: CreateConfigurationTemplateMessage
  property_count: 9
  slug: aws-elastic-beanstalk-create-configuration-template-message
- name: CreateEnvironmentMessage
  property_count: 14
  slug: aws-elastic-beanstalk-create-environment-message
- name: CreatePlatformVersionRequest
  property_count: 6
  slug: aws-elastic-beanstalk-create-platform-version-request
- name: CreatePlatformVersionResult
  property_count: 2
  slug: aws-elastic-beanstalk-create-platform-version-result
- name: DeleteApplicationVersionMessage
  property_count: 3
  slug: aws-elastic-beanstalk-delete-application-version-message
- name: DeleteConfigurationTemplateMessage
  property_count: 2
  slug: aws-elastic-beanstalk-delete-configuration-template-message
- name: DeletePlatformVersionRequest
  property_count: 1
  slug: aws-elastic-beanstalk-delete-platform-version-request
- name: DescribeApplicationVersionsMessage
  property_count: 4
  slug: aws-elastic-beanstalk-describe-application-versions-message
- name: DescribeConfigurationOptionsMessage
  property_count: 6
  slug: aws-elastic-beanstalk-describe-configuration-options-message
- name: DescribeEnvironmentsMessage
  property_count: 8
  slug: aws-elastic-beanstalk-describe-environments-message
- name: DescribeEventsMessage
  property_count: 12
  slug: aws-elastic-beanstalk-describe-events-message
- name: DescribePlatformVersionRequest
  property_count: 1
  slug: aws-elastic-beanstalk-describe-platform-version-request
- name: EnvironmentDescription
  property_count: 21
  slug: aws-elastic-beanstalk-environment-description
- name: EnvironmentDescriptionsMessage
  property_count: 2
  slug: aws-elastic-beanstalk-environment-descriptions-message
- name: ListPlatformBranchesRequest
  property_count: 3
  slug: aws-elastic-beanstalk-list-platform-branches-request
- name: ListPlatformVersionsRequest
  property_count: 3
  slug: aws-elastic-beanstalk-list-platform-versions-request
- name: ListPlatformVersionsResult
  property_count: 2
  slug: aws-elastic-beanstalk-list-platform-versions-result
- name: SwapEnvironmentCNAMEsMessage
  property_count: 4
  slug: aws-elastic-beanstalk-swap-environment-cnames-message
- name: TerminateEnvironmentMessage
  property_count: 4
  slug: aws-elastic-beanstalk-terminate-environment-message
- name: UpdateApplicationVersionMessage
  property_count: 3
  slug: aws-elastic-beanstalk-update-application-version-message
- name: UpdateConfigurationTemplateMessage
  property_count: 5
  slug: aws-elastic-beanstalk-update-configuration-template-message
- name: UpdateEnvironmentMessage
  property_count: 12
  slug: aws-elastic-beanstalk-update-environment-message
jsonld:
- class_count: 0
  name: Amazon Elastic Beanstalk Context
  property_count: 3
  slug: amazon-elastic-beanstalk-context
- class_count: 120
  name: Aws Elastic Beanstalk Context
  property_count: 197
  slug: aws-elastic-beanstalk-context
layout: provider
modified: '2026-11-11'
name: AWS Elastic Beanstalk
nav: Providers
network: true
overview: 'AWS Elastic Beanstalk is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Amazon Elastic Beanstalk AWS Elastic Beanstalk API, Amazon Elastic Beanstalk AWS Elastic Beanstalk #Create… API, Amazon Elastic Beanstalk AWS Elastic Beanstalk #Describe… API, and 6 more. Tagged areas include Platform-as-a-Service, Application Deployment, Auto-Scaling, Cloud, and DevOps.


  The AWS Elastic Beanstalk catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  AWS Elastic Beanstalk''s developer surface includes CLI, changelog, support, signup flow, sandbox, getting-started guide, authentication, and 37 more developer resources.'
plans:
- name: AWS Elastic Beanstalk Plans Pricing
  plan_count: 1
  slug: aws-elastic-beanstalk-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: AWS Elastic Beanstalk Rate Limits
  slug: aws-elastic-beanstalk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AWS Elastic Beanstalk API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: aws-elastic-beanstalk-rules
score:
  band: exemplar
  composite: 75.1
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
    base: 72.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.1
  coverage:
    artifact_dirs: 38
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 83.6
    developer_ergonomics: 79.1
    discoverability: 91.1
    operational_transparency: 78.6
  previous_composite: 75.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/aws-elastic-beanstalk/aws-elastic-beanstalk-2026-06-20T172748.png
security:
- kind: authentication
  name: AWS Elastic Beanstalk Authentication
  slug: aws-elastic-beanstalk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS Elastic Beanstalk Domain Security
  slug: aws-elastic-beanstalk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS Elastic Beanstalk Vulnerability Disclosure
  slug: aws-elastic-beanstalk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS Elastic Beanstalk Trust Center
  slug: aws-elastic-beanstalk-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-elastic-beanstalk
tags:
- Platform-as-a-Service
- Application Deployment
- Auto-Scaling
- Cloud
- DevOps
- Amazon Web Services
website: https://aws.amazon.com/elasticbeanstalk/
---
