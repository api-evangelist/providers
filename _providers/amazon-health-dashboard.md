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
    openapi_examples: partial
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Amazon Health Dashboard Agentic Access
  operation_count: 15
  slug: amazon-health-dashboard-agentic-access
  summary_line: 15 operations · 15 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://health.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AWS Health APIs And Notifications API from Amazon Health Dashboard — 13 operation(s) for aws health apis and notifications.
  name: Amazon Health Dashboard AWS Health APIs And Notifications API
  phrasing_intents:
  - id: DescribeAffectedAccountsForOrganization
    intent: List accounts affected by an event
    question: Which accounts in my organization are affected by a given event?
  - id: DescribeAffectedEntities
    intent: List resources affected by events
    question: Which resources are affected by the events I'm filtering?
  - id: DescribeAffectedEntitiesForOrganization
    intent: List affected resources across the organization
    question: Can I see which resources across my organization accounts are affected by events?
  - id: DescribeEntityAggregates
    intent: Count affected entities per event
    question: How many resources are affected by each of these events?
  - id: DescribeEventAggregates
    intent: Count events by category
    question: How many events are of each type across my organization?
  - id: DescribeEventDetails
    intent: Get detailed descriptions of events
    question: What is the full description of a Health event?
  - id: DescribeEventDetailsForOrganization
    intent: Get event details across the organization
    question: Can I get detailed event descriptions for several accounts in my organization?
  - id: DescribeEvents
    intent: List events meeting filters
    question: Which events match my filter criteria?
  phrasing_ops: 13
  slug: amazon-health-dashboard-aws-health-apis-and-notifications-api
- baseURL: https://health.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Health Dashboard Operations API from Amazon Health Dashboard — 2 operation(s) for health dashboard operations.
  name: Amazon Health Dashboard Health Dashboard Operations API
  phrasing_intents:
  - id: DescribeEntityAggregatesForOrganization
    intent: Get affected entity aggregates for events
    question: How many entities across my organization are affected by each of several events?
  - id: DescribeServiceLifecycle
    intent: Get service lifecycle information
    question: When does a service reach end of life and what version should I upgrade to?
  phrasing_ops: 2
  slug: amazon-health-dashboard-operations-api
artifact_total: 297
collections:
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization AP'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedaccountsfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedEntities API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedentities-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedEntitiesForOrganization AP'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedentitiesfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEntityAggregates API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeentityaggregates-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventAggregates API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventaggregates-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventDetails API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventdetails-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventDetailsForOrganization API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventdetailsfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEvents API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeevents-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventsForOrganization API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventsfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventTypes API'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventtypes-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeHealthServiceStatusForOrganization'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-describehealthservicestatusfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DisableHealthServiceAccessForOrganization'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-disablehealthserviceaccessfororganization-api
- collection_type: postman
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.EnableHealthServiceAccessForOrganization A'
  slug: postman-amazon-health-dashboard-x-amz-target-awshealth-20160804-enablehealthserviceaccessfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedaccountsfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedEntities API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedentities-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedEntitiesForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeaffectedentitiesfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEntityAggregates API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeentityaggregates-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventAggregates API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventaggregates-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventDetails API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventdetails-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventDetailsForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventdetailsfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEvents API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeevents-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventsForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventsfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeEventTypes API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describeeventtypes-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeHealthServiceStatusForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-describehealthservicestatusfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DisableHealthServiceAccessForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-disablehealthserviceaccessfororganization-api
- collection_type: open
  name: 'AWS Health APIs and Notifications #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.DescribeAffectedAccountsForOrganization #X Amz Target=AWSHealth 20160804.EnableHealthServiceAccessForOrganization API'
  slug: open-amazon-health-dashboard-x-amz-target-awshealth-20160804-enablehealthserviceaccessfororganization-api
common:
- group: other
  href: https://artifacts.apis.io/amazon-health-dashboard/capabilities/amazon-health-dashboard-capability-edges.yml
  title: Amazon Health Dashboard Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-health-dashboard-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/rules/amazon-health-dashboard-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-health-dashboard-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/rules/amazon-health-dashboard-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-health-dashboard-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/rules/amazon-health-dashboard-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-health-dashboard-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/vocabulary/amazon-health-dashboard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-health-dashboard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/data-model/amazon-health-dashboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-health-dashboard-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-health-dashboard/cli/amazon-health-dashboard-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-health-dashboard-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/conventions/amazon-health-dashboard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-health-dashboard-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/errors/amazon-health-dashboard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-health-dashboard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/conformance/amazon-health-dashboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-health-dashboard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-health-dashboard/llms/amazon-health-dashboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-health-dashboard-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-health-dashboard/well-known/amazon-health-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-health-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-health-dashboard/well-known/amazon-health-dashboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-health-dashboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-health-dashboard/hosts/amazon-health-dashboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-health-dashboard-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-health-dashboard/vendors/amazon-health-dashboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-health-dashboard-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-health-dashboard/packages/amazon-health-dashboard-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-health-dashboard-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-health-dashboard/packages/amazon-health-dashboard-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-health-dashboard-packages.yml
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
- group: auth
  href: https://artifacts.apis.io/amazon-health-dashboard/security/amazon-health-dashboard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-health-dashboard-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-health-dashboard/plans/amazon-health-dashboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-health-dashboard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-health-dashboard/rate-limits/amazon-health-dashboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-health-dashboard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-health-dashboard/finops/amazon-health-dashboard-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-health-dashboard-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/premiumsupport/technology/aws-health/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-health-dashboard/overview
- group: agent
  href: https://artifacts.apis.io/amazon-health-dashboard/agentic-access/amazon-health-dashboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-health-dashboard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-health-dashboard/security/amazon-health-dashboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-health-dashboard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-health-dashboard/security/amazon-health-dashboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-health-dashboard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-health-dashboard/authentication/amazon-health-dashboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-health-dashboard-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://health.aws.amazon.com/health/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/health/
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
  url: https://aws.amazon.com/blogs/mt/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/health/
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
  href: https://artifacts.apis.io/amazon-health-dashboard/rules/amazon-health-dashboard-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-health-dashboard-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-health-dashboard/vocabulary/amazon-health-dashboard-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-health-dashboard-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-health-dashboard/terms/amazon-health-dashboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-health-dashboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-health-dashboard/privacy/amazon-health-dashboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-health-dashboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-health-dashboard/eligibility/amazon-health-dashboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-health-dashboard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-health-dashboard/ai-preferences/amazon-health-dashboard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-health-dashboard-ai-preferences.yml
created: '2026-03-16'
description: AWS Health Dashboard provides ongoing visibility into the status of your AWS services, and alerts and remediation guidance when AWS is experiencing events that may affect your operations. It delivers personalized information about events that might affect your specific AWS resources and accounts.
examples:
- key_count: 6
  name: Health Affected Entity Example
  slug: health-affected-entity-example
- key_count: 2
  name: Health Date Time Range Example
  slug: health-date-time-range-example
- key_count: 3
  name: Health Describe Affected Accounts For Organization Request Example
  slug: health-describe-affected-accounts-for-organization-request-example
- key_count: 3
  name: Health Describe Affected Accounts For Organization Response Example
  slug: health-describe-affected-accounts-for-organization-response-example
- key_count: 4
  name: Health Describe Affected Entities For Organization Request Example
  slug: health-describe-affected-entities-for-organization-request-example
- key_count: 3
  name: Health Describe Affected Entities For Organization Response Example
  slug: health-describe-affected-entities-for-organization-response-example
- key_count: 4
  name: Health Describe Affected Entities Request Example
  slug: health-describe-affected-entities-request-example
- key_count: 2
  name: Health Describe Affected Entities Response Example
  slug: health-describe-affected-entities-response-example
- key_count: 1
  name: Health Describe Entity Aggregates Request Example
  slug: health-describe-entity-aggregates-request-example
- key_count: 1
  name: Health Describe Entity Aggregates Response Example
  slug: health-describe-entity-aggregates-response-example
- key_count: 4
  name: Health Describe Event Aggregates Request Example
  slug: health-describe-event-aggregates-request-example
- key_count: 2
  name: Health Describe Event Aggregates Response Example
  slug: health-describe-event-aggregates-response-example
- key_count: 2
  name: Health Describe Event Details For Organization Request Example
  slug: health-describe-event-details-for-organization-request-example
- key_count: 2
  name: Health Describe Event Details For Organization Response Example
  slug: health-describe-event-details-for-organization-response-example
- key_count: 2
  name: Health Describe Event Details Request Example
  slug: health-describe-event-details-request-example
- key_count: 2
  name: Health Describe Event Details Response Example
  slug: health-describe-event-details-response-example
- key_count: 4
  name: Health Describe Event Types Request Example
  slug: health-describe-event-types-request-example
- key_count: 2
  name: Health Describe Event Types Response Example
  slug: health-describe-event-types-response-example
- key_count: 4
  name: Health Describe Events For Organization Request Example
  slug: health-describe-events-for-organization-request-example
- key_count: 2
  name: Health Describe Events For Organization Response Example
  slug: health-describe-events-for-organization-response-example
- key_count: 4
  name: Health Describe Events Request Example
  slug: health-describe-events-request-example
- key_count: 2
  name: Health Describe Events Response Example
  slug: health-describe-events-response-example
- key_count: 1
  name: Health Describe Health Service Status For Organization Response Example
  slug: health-describe-health-service-status-for-organization-response-example
- key_count: 2
  name: Health Entity Aggregate Example
  slug: health-entity-aggregate-example
- key_count: 6
  name: Health Entity Filter Example
  slug: health-entity-filter-example
- key_count: 2
  name: Health Event Account Filter Example
  slug: health-event-account-filter-example
- key_count: 2
  name: Health Event Aggregate Example
  slug: health-event-aggregate-example
- key_count: 1
  name: Health Event Description Example
  slug: health-event-description-example
- key_count: 3
  name: Health Event Details Error Item Example
  slug: health-event-details-error-item-example
- key_count: 3
  name: Health Event Details Example
  slug: health-event-details-example
- key_count: 6
  name: Health Event Example
  slug: health-event-example
- key_count: 6
  name: Health Event Filter Example
  slug: health-event-filter-example
- key_count: 0
  name: Health Event Metadata Example
  slug: health-event-metadata-example
- key_count: 3
  name: Health Event Type Filter Example
  slug: health-event-type-filter-example
- key_count: 4
  name: Health Organization Affected Entities Error Item Example
  slug: health-organization-affected-entities-error-item-example
- key_count: 4
  name: Health Organization Event Details Error Item Example
  slug: health-organization-event-details-error-item-example
- key_count: 4
  name: Health Organization Event Details Example
  slug: health-organization-event-details-example
- key_count: 6
  name: Health Organization Event Example
  slug: health-organization-event-example
- key_count: 6
  name: Health Organization Event Filter Example
  slug: health-organization-event-filter-example
- key_count: 0
  name: Health Tag Set Example
  slug: health-tag-set-example
features:
- description: Receive alerts specifically tailored to the AWS services and resources you use in your accounts.
  name: Personalized Health Notifications
- description: Get advance notice of AWS planned maintenance, deprecations, and service changes before they occur.
  name: Proactive Event Notifications
- description: Each health event includes specific guidance on what actions to take to minimize impact.
  name: Remediation Guidance
- description: View health events across all accounts in an AWS Organization from a single management account.
  name: Organization-Wide Visibility
- description: Identify exactly which of your specific EC2 instances, RDS databases, or other resources are impacted.
  name: Affected Resource Identification
- description: Access up to 90 days of event history for your account.
  name: Event History
finops:
- has_sources: true
  method: derived
  name: Amazon Health Dashboard Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-health-dashboard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-health-dashboard.png
integrations:
- description: Receive health events as EventBridge events and trigger automated Lambda responses.
  name: Amazon EventBridge
- description: View health events across all member accounts in an organization.
  name: AWS Organizations
- description: Health events link directly to AWS Support cases for faster resolution.
  name: AWS Support
- description: Create CloudWatch alarms based on health event metrics.
  name: Amazon CloudWatch
- description: Receive health notifications in Slack or Chime via AWS Chatbot.
  name: AWS Chatbot
json_schemas:
- name: DescribeEntityAggregatesForOrganizationRequest
  property_count: 2
  slug: amazon-health-dashboard-describe-entity-aggregates-for-organization-request
- name: DescribeEntityAggregatesForOrganizationResponse
  property_count: 1
  slug: amazon-health-dashboard-describe-entity-aggregates-for-organization-response
- name: DescribeServiceLifecycleRequest
  property_count: 3
  slug: amazon-health-dashboard-describe-service-lifecycle-request
- name: DescribeServiceLifecycleResponse
  property_count: 2
  slug: amazon-health-dashboard-describe-service-lifecycle-response
- name: accountId
  property_count: 0
  slug: health-account-id
- name: affectedAccountsList
  property_count: 0
  slug: health-affected-accounts-list
- name: AffectedEntity
  property_count: 8
  slug: health-affected-entity
- name: aggregateValue
  property_count: 0
  slug: health-aggregate-value
- name: availabilityZone
  property_count: 0
  slug: health-availability-zone
- name: availabilityZones
  property_count: 0
  slug: health-availability-zones
- name: awsAccountIdsList
  property_count: 0
  slug: health-aws-account-ids-list
- name: ConcurrentModificationException
  property_count: 0
  slug: health-concurrent-modification-exception
- name: count
  property_count: 0
  slug: health-count
- name: dateTimeRangeList
  property_count: 0
  slug: health-date-time-range-list
- name: DateTimeRange
  property_count: 2
  slug: health-date-time-range
- name: DescribeAffectedAccountsForOrganizationRequest
  property_count: 3
  slug: health-describe-affected-accounts-for-organization-request
- name: DescribeAffectedAccountsForOrganizationResponse
  property_count: 3
  slug: health-describe-affected-accounts-for-organization-response
- name: DescribeAffectedEntitiesForOrganizationFailedSet
  property_count: 0
  slug: health-describe-affected-entities-for-organization-failed-set
- name: DescribeAffectedEntitiesForOrganizationRequest
  property_count: 4
  slug: health-describe-affected-entities-for-organization-request
- name: DescribeAffectedEntitiesForOrganizationResponse
  property_count: 3
  slug: health-describe-affected-entities-for-organization-response
- name: DescribeAffectedEntitiesRequest
  property_count: 4
  slug: health-describe-affected-entities-request
- name: DescribeAffectedEntitiesResponse
  property_count: 2
  slug: health-describe-affected-entities-response
- name: DescribeEntityAggregatesRequest
  property_count: 1
  slug: health-describe-entity-aggregates-request
- name: DescribeEntityAggregatesResponse
  property_count: 1
  slug: health-describe-entity-aggregates-response
- name: DescribeEventAggregatesRequest
  property_count: 4
  slug: health-describe-event-aggregates-request
- name: DescribeEventAggregatesResponse
  property_count: 2
  slug: health-describe-event-aggregates-response
- name: DescribeEventDetailsFailedSet
  property_count: 0
  slug: health-describe-event-details-failed-set
- name: DescribeEventDetailsForOrganizationFailedSet
  property_count: 0
  slug: health-describe-event-details-for-organization-failed-set
- name: DescribeEventDetailsForOrganizationRequest
  property_count: 2
  slug: health-describe-event-details-for-organization-request
- name: DescribeEventDetailsForOrganizationResponse
  property_count: 2
  slug: health-describe-event-details-for-organization-response
- name: DescribeEventDetailsForOrganizationSuccessfulSet
  property_count: 0
  slug: health-describe-event-details-for-organization-successful-set
- name: DescribeEventDetailsRequest
  property_count: 2
  slug: health-describe-event-details-request
- name: DescribeEventDetailsResponse
  property_count: 2
  slug: health-describe-event-details-response
- name: DescribeEventDetailsSuccessfulSet
  property_count: 0
  slug: health-describe-event-details-successful-set
- name: DescribeEventTypesRequest
  property_count: 4
  slug: health-describe-event-types-request
- name: DescribeEventTypesResponse
  property_count: 2
  slug: health-describe-event-types-response
- name: DescribeEventsForOrganizationRequest
  property_count: 4
  slug: health-describe-events-for-organization-request
- name: DescribeEventsForOrganizationResponse
  property_count: 2
  slug: health-describe-events-for-organization-response
- name: DescribeEventsRequest
  property_count: 4
  slug: health-describe-events-request
- name: DescribeEventsResponse
  property_count: 2
  slug: health-describe-events-response
- name: DescribeHealthServiceStatusForOrganizationResponse
  property_count: 1
  slug: health-describe-health-service-status-for-organization-response
- name: EntityAggregateList
  property_count: 0
  slug: health-entity-aggregate-list
- name: EntityAggregate
  property_count: 2
  slug: health-entity-aggregate
- name: entityArnList
  property_count: 0
  slug: health-entity-arn-list
- name: entityArn
  property_count: 0
  slug: health-entity-arn
- name: EntityFilter
  property_count: 6
  slug: health-entity-filter
- name: EntityList
  property_count: 0
  slug: health-entity-list
- name: entityStatusCodeList
  property_count: 0
  slug: health-entity-status-code-list
- name: entityStatusCode
  property_count: 0
  slug: health-entity-status-code
- name: entityUrl
  property_count: 0
  slug: health-entity-url
- name: entityValueList
  property_count: 0
  slug: health-entity-value-list
- name: entityValue
  property_count: 0
  slug: health-entity-value
- name: EventAccountFilter
  property_count: 2
  slug: health-event-account-filter
- name: eventAggregateField
  property_count: 0
  slug: health-event-aggregate-field
- name: EventAggregateList
  property_count: 0
  slug: health-event-aggregate-list
- name: EventAggregate
  property_count: 2
  slug: health-event-aggregate
- name: eventArnList
  property_count: 0
  slug: health-event-arn-list
- name: eventArn
  property_count: 0
  slug: health-event-arn
- name: EventArnsList
  property_count: 0
  slug: health-event-arns-list
- name: EventDescription
  property_count: 1
  slug: health-event-description
- name: EventDetailsErrorItem
  property_count: 3
  slug: health-event-details-error-item
- name: EventDetails
  property_count: 3
  slug: health-event-details
- name: EventFilter
  property_count: 13
  slug: health-event-filter
- name: EventList
  property_count: 0
  slug: health-event-list
- name: eventMetadata
  property_count: 0
  slug: health-event-metadata
- name: Event
  property_count: 11
  slug: health-event
- name: eventScopeCode
  property_count: 0
  slug: health-event-scope-code
- name: eventStatusCodeList
  property_count: 0
  slug: health-event-status-code-list
- name: eventStatusCode
  property_count: 0
  slug: health-event-status-code
- name: EventTypeCategoryList
  property_count: 0
  slug: health-event-type-category-list
- name: eventTypeCategory
  property_count: 0
  slug: health-event-type-category
- name: EventTypeCodeList
  property_count: 0
  slug: health-event-type-code-list
- name: eventTypeCode
  property_count: 0
  slug: health-event-type-code
- name: EventTypeFilter
  property_count: 3
  slug: health-event-type-filter
- name: eventTypeList
  property_count: 0
  slug: health-event-type-list
- name: eventType
  property_count: 0
  slug: health-event-type
- name: healthServiceAccessStatusForOrganization
  property_count: 0
  slug: health-health-service-access-status-for-organization
- name: InvalidPaginationToken
  property_count: 0
  slug: health-invalid-pagination-token
- name: locale
  property_count: 0
  slug: health-locale
- name: maxResultsLowerRange
  property_count: 0
  slug: health-max-results-lower-range
- name: maxResults
  property_count: 0
  slug: health-max-results
- name: metadataKey
  property_count: 0
  slug: health-metadata-key
- name: metadataValue
  property_count: 0
  slug: health-metadata-value
- name: nextToken
  property_count: 0
  slug: health-next-token
- name: OrganizationAffectedEntitiesErrorItem
  property_count: 4
  slug: health-organization-affected-entities-error-item
- name: OrganizationEntityFiltersList
  property_count: 0
  slug: health-organization-entity-filters-list
- name: OrganizationEventDetailFiltersList
  property_count: 0
  slug: health-organization-event-detail-filters-list
- name: OrganizationEventDetailsErrorItem
  property_count: 4
  slug: health-organization-event-details-error-item
- name: OrganizationEventDetails
  property_count: 4
  slug: health-organization-event-details
- name: OrganizationEventFilter
  property_count: 11
  slug: health-organization-event-filter
- name: OrganizationEventList
  property_count: 0
  slug: health-organization-event-list
- name: OrganizationEvent
  property_count: 10
  slug: health-organization-event
- name: regionList
  property_count: 0
  slug: health-region-list
- name: region
  property_count: 0
  slug: health-region
- name: serviceList
  property_count: 0
  slug: health-service-list
- name: service
  property_count: 0
  slug: health-service
- name: string
  property_count: 0
  slug: health-string
- name: tagFilter
  property_count: 0
  slug: health-tag-filter
- name: tagKey
  property_count: 0
  slug: health-tag-key
- name: tagSet
  property_count: 0
  slug: health-tag-set
- name: tagValue
  property_count: 0
  slug: health-tag-value
- name: timestamp
  property_count: 0
  slug: health-timestamp
- name: UnsupportedLocale
  property_count: 0
  slug: health-unsupported-locale
json_structures:
- name: Health Account Id Structure
  property_count: 0
  slug: health-account-id-structure
- name: Health Affected Accounts List Structure
  property_count: 0
  slug: health-affected-accounts-list-structure
- name: Health Affected Entity Structure
  property_count: 8
  slug: health-affected-entity-structure
- name: Health Aggregate Value Structure
  property_count: 0
  slug: health-aggregate-value-structure
- name: Health Availability Zone Structure
  property_count: 0
  slug: health-availability-zone-structure
- name: Health Availability Zones Structure
  property_count: 0
  slug: health-availability-zones-structure
- name: Health Aws Account Ids List Structure
  property_count: 0
  slug: health-aws-account-ids-list-structure
- name: Health Concurrent Modification Exception Structure
  property_count: 0
  slug: health-concurrent-modification-exception-structure
- name: Health Count Structure
  property_count: 0
  slug: health-count-structure
- name: Health Date Time Range List Structure
  property_count: 0
  slug: health-date-time-range-list-structure
- name: Health Date Time Range Structure
  property_count: 2
  slug: health-date-time-range-structure
- name: Health Describe Affected Accounts For Organization Request Structure
  property_count: 3
  slug: health-describe-affected-accounts-for-organization-request-structure
- name: Health Describe Affected Accounts For Organization Response Structure
  property_count: 3
  slug: health-describe-affected-accounts-for-organization-response-structure
- name: Health Describe Affected Entities For Organization Failed Set Structure
  property_count: 0
  slug: health-describe-affected-entities-for-organization-failed-set-structure
- name: Health Describe Affected Entities For Organization Request Structure
  property_count: 4
  slug: health-describe-affected-entities-for-organization-request-structure
- name: Health Describe Affected Entities For Organization Response Structure
  property_count: 3
  slug: health-describe-affected-entities-for-organization-response-structure
- name: Health Describe Affected Entities Request Structure
  property_count: 4
  slug: health-describe-affected-entities-request-structure
- name: Health Describe Affected Entities Response Structure
  property_count: 2
  slug: health-describe-affected-entities-response-structure
- name: Health Describe Entity Aggregates Request Structure
  property_count: 1
  slug: health-describe-entity-aggregates-request-structure
- name: Health Describe Entity Aggregates Response Structure
  property_count: 1
  slug: health-describe-entity-aggregates-response-structure
- name: Health Describe Event Aggregates Request Structure
  property_count: 4
  slug: health-describe-event-aggregates-request-structure
- name: Health Describe Event Aggregates Response Structure
  property_count: 2
  slug: health-describe-event-aggregates-response-structure
- name: Health Describe Event Details Failed Set Structure
  property_count: 0
  slug: health-describe-event-details-failed-set-structure
- name: Health Describe Event Details For Organization Failed Set Structure
  property_count: 0
  slug: health-describe-event-details-for-organization-failed-set-structure
- name: Health Describe Event Details For Organization Request Structure
  property_count: 2
  slug: health-describe-event-details-for-organization-request-structure
- name: Health Describe Event Details For Organization Response Structure
  property_count: 2
  slug: health-describe-event-details-for-organization-response-structure
- name: Health Describe Event Details For Organization Successful Set Structure
  property_count: 0
  slug: health-describe-event-details-for-organization-successful-set-structure
- name: Health Describe Event Details Request Structure
  property_count: 2
  slug: health-describe-event-details-request-structure
- name: Health Describe Event Details Response Structure
  property_count: 2
  slug: health-describe-event-details-response-structure
- name: Health Describe Event Details Successful Set Structure
  property_count: 0
  slug: health-describe-event-details-successful-set-structure
- name: Health Describe Event Types Request Structure
  property_count: 4
  slug: health-describe-event-types-request-structure
- name: Health Describe Event Types Response Structure
  property_count: 2
  slug: health-describe-event-types-response-structure
- name: Health Describe Events For Organization Request Structure
  property_count: 4
  slug: health-describe-events-for-organization-request-structure
- name: Health Describe Events For Organization Response Structure
  property_count: 2
  slug: health-describe-events-for-organization-response-structure
- name: Health Describe Events Request Structure
  property_count: 4
  slug: health-describe-events-request-structure
- name: Health Describe Events Response Structure
  property_count: 2
  slug: health-describe-events-response-structure
- name: Health Describe Health Service Status For Organization Response Structure
  property_count: 1
  slug: health-describe-health-service-status-for-organization-response-structure
- name: Health Entity Aggregate List Structure
  property_count: 0
  slug: health-entity-aggregate-list-structure
- name: Health Entity Aggregate Structure
  property_count: 2
  slug: health-entity-aggregate-structure
- name: Health Entity Arn List Structure
  property_count: 0
  slug: health-entity-arn-list-structure
- name: Health Entity Arn Structure
  property_count: 0
  slug: health-entity-arn-structure
- name: Health Entity Filter Structure
  property_count: 6
  slug: health-entity-filter-structure
- name: Health Entity List Structure
  property_count: 0
  slug: health-entity-list-structure
- name: Health Entity Status Code List Structure
  property_count: 0
  slug: health-entity-status-code-list-structure
- name: Health Entity Status Code Structure
  property_count: 0
  slug: health-entity-status-code-structure
- name: Health Entity Url Structure
  property_count: 0
  slug: health-entity-url-structure
- name: Health Entity Value List Structure
  property_count: 0
  slug: health-entity-value-list-structure
- name: Health Entity Value Structure
  property_count: 0
  slug: health-entity-value-structure
- name: Health Event Account Filter Structure
  property_count: 2
  slug: health-event-account-filter-structure
- name: Health Event Aggregate Field Structure
  property_count: 0
  slug: health-event-aggregate-field-structure
- name: Health Event Aggregate List Structure
  property_count: 0
  slug: health-event-aggregate-list-structure
- name: Health Event Aggregate Structure
  property_count: 2
  slug: health-event-aggregate-structure
- name: Health Event Arn List Structure
  property_count: 0
  slug: health-event-arn-list-structure
- name: Health Event Arn Structure
  property_count: 0
  slug: health-event-arn-structure
- name: Health Event Arns List Structure
  property_count: 0
  slug: health-event-arns-list-structure
- name: Health Event Description Structure
  property_count: 1
  slug: health-event-description-structure
- name: Health Event Details Error Item Structure
  property_count: 3
  slug: health-event-details-error-item-structure
- name: Health Event Details Structure
  property_count: 3
  slug: health-event-details-structure
- name: Health Event Filter Structure
  property_count: 13
  slug: health-event-filter-structure
- name: Health Event List Structure
  property_count: 0
  slug: health-event-list-structure
- name: Health Event Metadata Structure
  property_count: 0
  slug: health-event-metadata-structure
- name: Health Event Scope Code Structure
  property_count: 0
  slug: health-event-scope-code-structure
- name: Health Event Status Code List Structure
  property_count: 0
  slug: health-event-status-code-list-structure
- name: Health Event Status Code Structure
  property_count: 0
  slug: health-event-status-code-structure
- name: Health Event Structure
  property_count: 11
  slug: health-event-structure
- name: Health Event Type Category List Structure
  property_count: 0
  slug: health-event-type-category-list-structure
- name: Health Event Type Category Structure
  property_count: 0
  slug: health-event-type-category-structure
- name: Health Event Type Code List Structure
  property_count: 0
  slug: health-event-type-code-list-structure
- name: Health Event Type Code Structure
  property_count: 0
  slug: health-event-type-code-structure
- name: Health Event Type Filter Structure
  property_count: 3
  slug: health-event-type-filter-structure
- name: Health Event Type List Structure
  property_count: 0
  slug: health-event-type-list-structure
- name: Health Event Type Structure
  property_count: 0
  slug: health-event-type-structure
- name: Health Health Service Access Status For Organization Structure
  property_count: 0
  slug: health-health-service-access-status-for-organization-structure
- name: Health Invalid Pagination Token Structure
  property_count: 0
  slug: health-invalid-pagination-token-structure
- name: Health Locale Structure
  property_count: 0
  slug: health-locale-structure
- name: Health Max Results Lower Range Structure
  property_count: 0
  slug: health-max-results-lower-range-structure
- name: Health Max Results Structure
  property_count: 0
  slug: health-max-results-structure
- name: Health Metadata Key Structure
  property_count: 0
  slug: health-metadata-key-structure
- name: Health Metadata Value Structure
  property_count: 0
  slug: health-metadata-value-structure
- name: Health Next Token Structure
  property_count: 0
  slug: health-next-token-structure
- name: Health Organization Affected Entities Error Item Structure
  property_count: 4
  slug: health-organization-affected-entities-error-item-structure
- name: Health Organization Entity Filters List Structure
  property_count: 0
  slug: health-organization-entity-filters-list-structure
- name: Health Organization Event Detail Filters List Structure
  property_count: 0
  slug: health-organization-event-detail-filters-list-structure
- name: Health Organization Event Details Error Item Structure
  property_count: 4
  slug: health-organization-event-details-error-item-structure
- name: Health Organization Event Details Structure
  property_count: 4
  slug: health-organization-event-details-structure
- name: Health Organization Event Filter Structure
  property_count: 11
  slug: health-organization-event-filter-structure
- name: Health Organization Event List Structure
  property_count: 0
  slug: health-organization-event-list-structure
- name: Health Organization Event Structure
  property_count: 10
  slug: health-organization-event-structure
- name: Health Region List Structure
  property_count: 0
  slug: health-region-list-structure
- name: Health Region Structure
  property_count: 0
  slug: health-region-structure
- name: Health Service List Structure
  property_count: 0
  slug: health-service-list-structure
- name: Health Service Structure
  property_count: 0
  slug: health-service-structure
- name: Health String Structure
  property_count: 0
  slug: health-string-structure
- name: Health Tag Filter Structure
  property_count: 0
  slug: health-tag-filter-structure
- name: Health Tag Key Structure
  property_count: 0
  slug: health-tag-key-structure
- name: Health Tag Set Structure
  property_count: 0
  slug: health-tag-set-structure
- name: Health Tag Value Structure
  property_count: 0
  slug: health-tag-value-structure
- name: Health Timestamp Structure
  property_count: 0
  slug: health-timestamp-structure
- name: Health Unsupported Locale Structure
  property_count: 0
  slug: health-unsupported-locale-structure
jsonld:
- class_count: 39
  name: Amazon Health Dashboard Context
  property_count: 57
  slug: amazon-health-dashboard-context
layout: provider
modified: '2026-09-16'
name: Amazon Health Dashboard
nav: Providers
network: true
overview: 'Amazon Health Dashboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network: AWS Health APIs And Notifications API and Health Dashboard Operations API. Tagged areas include Amazon Web Services, Health Monitoring, Notification, and Service Status.


  The Amazon Health Dashboard catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Health Dashboard''s developer surface includes getting-started guide, CLI, signup flow, authentication, developer portal, documentation, support, and 42 more developer resources.'
plans:
- name: Amazon Health Dashboard Plans Pricing
  plan_count: 3
  slug: amazon-health-dashboard-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Amazon Health Dashboard Rate Limits
  slug: amazon-health-dashboard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Health Dashboard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-health-dashboard-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Health Dashboard API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: amazon-health-dashboard-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Amazon Health Dashboard API Rules
  rule_count: 15
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 8
  slug: amazon-health-dashboard-spectral-rules
score:
  band: exemplar
  composite: 72.6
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
    base: 70.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 82.2
    developer_ergonomics: 83.3
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 72.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/amazon-health-dashboard/amazon-health-dashboard-2026-06-20T171659.png
security:
- kind: authentication
  name: Amazon Health Dashboard Authentication
  slug: amazon-health-dashboard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Health Dashboard Domain Security
  slug: amazon-health-dashboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Health Dashboard Vulnerability Disclosure
  slug: amazon-health-dashboard-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Health Dashboard Trust Center
  slug: amazon-health-dashboard-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-health-dashboard
tags:
- Amazon Web Services
- Health Monitoring
- Notification
- Service Status
use_cases:
- description: Monitor AWS service health in real-time to detect and respond to events affecting workloads.
  name: Operations Monitoring
- description: Trigger automated runbooks when health events affect specific resources using EventBridge.
  name: Automated Incident Response
- description: Track planned maintenance and scheduled changes to coordinate deployments.
  name: Change Management
- description: Maintain records of AWS service events for compliance and audit purposes.
  name: Compliance Reporting
website: https://aws.amazon.com/premiumsupport/technology/aws-health/
---
