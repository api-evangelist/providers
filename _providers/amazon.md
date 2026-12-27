---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Amazon Agentic Access
  operation_count: 27
  slug: amazon-agentic-access
  summary_line: 27 operations · 16 acting
api_count: 2
apis:
- description: The Amazon Creators API provides programmatic access to Amazon product data for publishers, influencers, and affiliate partners. It is the recommended replacement for the Product Advertising API and r
  name: Amazon Creators API
  slug: creators-api
- description: The Alexa Skills Kit (ASK) REST APIs enable developers to create, manage, test, and deploy custom voice skills for Alexa-enabled devices including skill manifest management, interaction model building
  name: Amazon Alexa Skills Kit API
  slug: alexa-skills-kit-api
- description: The Amazon Appstore Developer APIs provide tools for managing app submissions, testing, and monetization through in-app purchases on the Amazon Appstore for Android and Fire OS applications.
  name: Amazon Appstore API
  slug: appstore-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Ad group management operations
  name: Amazon Ad Groups API
  phrasing_intents:
  - id: listAdGroups
    intent: List ad groups
    question: Which ad groups are running under a campaign?
  - id: createAdGroups
    intent: Create ad groups for a campaign
    question: How do I create ad groups for a campaign?
  phrasing_ops: 2
  slug: amazon-ad-groups-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Campaign management operations
  name: Amazon Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List Sponsored Products campaigns
    question: Which Sponsored Products campaigns does my profile have?
  - id: createCampaigns
    intent: Create Sponsored Products campaigns
    question: How do I create a new Sponsored Products campaign?
  - id: updateCampaigns
    intent: Update Sponsored Products campaigns
    question: How do I pause or edit several Sponsored Products campaigns at once?
  - id: getCampaign
    intent: Get a Sponsored Products campaign
    question: What are the settings of one Sponsored Products campaign?
  - id: archiveCampaign
    intent: Archive a Sponsored Products campaign
    question: How do I archive a Sponsored Products campaign?
  phrasing_ops: 5
  slug: amazon-campaigns-api
- baseURL: https://pay-api.amazon.com/live/v2
  baseurl_source: declared
  description: Manage buyer charge authorizations
  name: Amazon Charge Permissions API
  phrasing_intents:
  - id: getChargePermission
    intent: Get a charge permission
    question: What is the status of a charge permission I saved for a customer?
  - id: updateChargePermission
    intent: Update a charge permission
    question: Can I change the merchant metadata on a charge permission?
  - id: closeChargePermission
    intent: Close a charge permission
    question: How do I stop a customer's charge permission from being charged again?
  phrasing_ops: 3
  slug: amazon-charge-permissions-api
- baseURL: https://pay-api.amazon.com/live/v2
  baseurl_source: declared
  description: Create and manage payment charges
  name: Amazon Charges API
  phrasing_intents:
  - id: createCharge
    intent: Charge a customer's payment
    question: How do I charge a customer's card through Amazon Pay?
  - id: getCharge
    intent: Get a charge's details
    question: What amount and status does a charge have?
  - id: captureCharge
    intent: Capture an authorized charge
    question: How do I capture a charge that was authorized but not yet captured?
  - id: cancelCharge
    intent: Cancel an authorized charge
    question: How do I cancel a charge that hasn't been captured yet?
  phrasing_ops: 4
  slug: amazon-charges-api
- baseURL: https://pay-api.amazon.com/live/v2
  baseurl_source: declared
  description: Manage buyer checkout sessions
  name: Amazon Checkout Sessions API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Start a checkout session
    question: How do I start a checkout session for a buyer to pay?
  - id: getCheckoutSession
    intent: Get a checkout session
    question: What are the details of a checkout session I created?
  - id: updateCheckoutSession
    intent: Update a checkout session
    question: Can I change the shipping address on a checkout session?
  - id: completeCheckoutSession
    intent: Complete a checkout session and charge
    question: How do I charge a buyer once their checkout session is complete?
  phrasing_ops: 4
  slug: amazon-checkout-sessions-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Keyword management operations
  name: Amazon Keywords API
  phrasing_intents:
  - id: listKeywords
    intent: List keywords for a campaign
    question: Which keywords are running in my Sponsored Products campaigns?
  - id: createKeywords
    intent: Add keywords to a campaign
    question: How do I add keywords to a Sponsored Products campaign?
  phrasing_ops: 2
  slug: amazon-keywords-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Account profile management
  name: Amazon Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List advertising profiles
    question: Which advertising profiles belong to my account?
  phrasing_ops: 1
  slug: amazon-profiles-api
- baseURL: https://pay-api.amazon.com/live/v2
  baseurl_source: declared
  description: Process refunds on captured charges
  name: Amazon Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a captured charge
    question: How do I refund a customer's captured charge?
  - id: getRefund
    intent: Get a refund's details
    question: What is the status of a refund I issued?
  phrasing_ops: 2
  slug: amazon-refunds-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Request Amazon Ads (Sponsored Products) performance reports by record type and poll report status. The Selling Partner API Reports operations are profiled separately in the amazon-seller-central repo.
  name: Amazon Ads Reports API
  phrasing_intents:
  - id: requestReport
    intent: Request a performance report
    question: How do I get a performance report for a record type?
  - id: getReport
    intent: Get a report's status and download link
    question: Has my report finished processing?
  phrasing_ops: 2
  slug: amazon-reports-api
- baseURL: https://advertising-api.amazon.com
  baseurl_source: declared
  description: Product targeting operations
  name: Amazon Targets API
  phrasing_intents:
  - id: listTargets
    intent: List product targets
    question: Which products am I currently targeting in my campaigns?
  - id: createTargets
    intent: Target products in campaigns
    question: How do I target specific products in my Sponsored Products campaigns?
  phrasing_ops: 2
  slug: amazon-targets-api
artifact_total: 189
collections:
- collection_type: postman
  name: Amazon Advertising Ad Groups API
  slug: postman-amazon-ad-groups-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Campaigns API
  slug: postman-amazon-campaigns-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Charge Permissions API
  slug: postman-amazon-charge-permissions-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Charges API
  slug: postman-amazon-charges-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Checkout Sessions API
  slug: postman-amazon-checkout-sessions-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Keywords API
  slug: postman-amazon-keywords-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Profiles API
  slug: postman-amazon-profiles-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Refunds API
  slug: postman-amazon-refunds-api
- collection_type: postman
  name: Amazon Advertising Ad Groups Targets API
  slug: postman-amazon-targets-api
- collection_type: open
  name: Amazon Advertising Ad Groups API
  slug: open-amazon-ad-groups-api
- collection_type: open
  name: Amazon Advertising API
  slug: open-amazon-advertising-api
- collection_type: open
  name: Amazon Advertising Ad Groups Campaigns API
  slug: open-amazon-campaigns-api
- collection_type: open
  name: Amazon Advertising Ad Groups Charge Permissions API
  slug: open-amazon-charge-permissions-api
- collection_type: open
  name: Amazon Advertising Ad Groups Charges API
  slug: open-amazon-charges-api
- collection_type: open
  name: Amazon Advertising Ad Groups Checkout Sessions API
  slug: open-amazon-checkout-sessions-api
- collection_type: open
  name: Amazon Advertising Ad Groups Keywords API
  slug: open-amazon-keywords-api
- collection_type: open
  name: Amazon Pay API
  slug: open-amazon-pay-api
- collection_type: open
  name: Amazon Advertising Ad Groups Profiles API
  slug: open-amazon-profiles-api
- collection_type: open
  name: Amazon Advertising Ad Groups Refunds API
  slug: open-amazon-refunds-api
- collection_type: open
  name: Amazon Ads Reports API
  slug: open-amazon-reports-api
- collection_type: open
  name: Amazon Advertising Ad Groups Targets API
  slug: open-amazon-targets-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon/changelog/amazon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon/conventions/amazon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon/conventions/amazon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon/errors/amazon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-error-codes.yml
- group: other
  href: https://artifacts.apis.io/amazon/hosts/amazon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon/integrations/amazon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon/vendors/amazon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon/packages/amazon-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon/packages/amazon-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/docs/fire-tv/getting-started-developing-apps-and-games.html
- group: commercial
  href: https://artifacts.apis.io/amazon/finops/amazon-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon/rate-limits/amazon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon/plans/amazon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon/rules/amazon-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon/rules/amazon-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon/rules/amazon-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon/vocabulary/amazon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon/data-model/amazon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/amazonvrp
- group: design
  href: https://artifacts.apis.io/amazon/errors/amazon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon/conformance/amazon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon/llms/amazon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon/capabilities/amazon-capability-edges.yml
  title: Amazon Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon/overview
- group: agent
  href: https://artifacts.apis.io/amazon/agentic-access/amazon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/amazon/mcp/amazon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon/well-known/amazon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon/well-known/amazon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon/security/amazon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon/security/amazon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon/authentication/amazon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amazon
- group: start
  title: ''
  type: Portal
  url: https://developer.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://www.amazon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/support/legal/da
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amazon.com/gp/help/customer/display.html?nodeId=468496
- group: operate
  title: ''
  type: Support
  url: https://developer.amazon.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amzn
- group: start
  title: ''
  type: Console
  url: https://developer.amazon.com/dashboard
- group: start
  title: ''
  type: Login
  url: https://developer.amazon.com/login
- group: company
  title: ''
  type: Blog
  url: https://developer.amazon.com/blogs/
- group: operate
  title: ''
  type: Contact
  url: https://www.amazon.com/gp/help/customer/contact-us
- group: design
  href: https://artifacts.apis.io/amazon/json-ld/amazon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon/rules/amazon-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon/vocabulary/amazon-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.amazon.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/amazon/terms/amazon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon/privacy/amazon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon/eligibility/amazon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amazon/data-license/amazon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-data-license.yml
created: '2024-01-15'
description: Amazon is a global technology and e-commerce company offering a wide range of consumer and developer APIs including the Selling Partner API for marketplace sellers, Advertising API for campaign management, Amazon Pay for payments, Alexa Skills Kit for voice experiences, Amazon Appstore for mobile applications, and the Creators API for affiliate publishers. These APIs power Amazon's ecosystem of sellers, developers, advertisers, and content creators.
examples:
- key_count: 5
  name: Advertising Ad Group Example
  slug: advertising-ad-group-example
- key_count: 3
  name: Advertising Ad Group Response Example
  slug: advertising-ad-group-response-example
- key_count: 8
  name: Advertising Campaign Example
  slug: advertising-campaign-example
- key_count: 3
  name: Advertising Campaign Response Example
  slug: advertising-campaign-response-example
- key_count: 4
  name: Advertising Create Ad Group Request Example
  slug: advertising-create-ad-group-request-example
- key_count: 6
  name: Advertising Create Campaign Request Example
  slug: advertising-create-campaign-request-example
- key_count: 6
  name: Advertising Create Keyword Request Example
  slug: advertising-create-keyword-request-example
- key_count: 6
  name: Advertising Create Target Request Example
  slug: advertising-create-target-request-example
- key_count: 7
  name: Advertising Keyword Example
  slug: advertising-keyword-example
- key_count: 3
  name: Advertising Keyword Response Example
  slug: advertising-keyword-response-example
- key_count: 4
  name: Advertising Profile Example
  slug: advertising-profile-example
- key_count: 3
  name: Advertising Report Request Example
  slug: advertising-report-request-example
- key_count: 2
  name: Advertising Report Request Response Example
  slug: advertising-report-request-response-example
- key_count: 4
  name: Advertising Report Status Example
  slug: advertising-report-status-example
- key_count: 7
  name: Advertising Target Example
  slug: advertising-target-example
- key_count: 3
  name: Advertising Target Response Example
  slug: advertising-target-response-example
- key_count: 4
  name: Advertising Update Campaign Request Example
  slug: advertising-update-campaign-request-example
- key_count: 9
  name: Pay Address Example
  slug: pay-address-example
- key_count: 3
  name: Pay Buyer Example
  slug: pay-buyer-example
- key_count: 9
  name: Pay Charge Example
  slug: pay-charge-example
- key_count: 9
  name: Pay Charge Permission Example
  slug: pay-charge-permission-example
- key_count: 11
  name: Pay Checkout Session Example
  slug: pay-checkout-session-example
- key_count: 5
  name: Pay Create Charge Request Example
  slug: pay-create-charge-request-example
- key_count: 5
  name: Pay Create Checkout Session Request Example
  slug: pay-create-checkout-session-request-example
- key_count: 3
  name: Pay Create Refund Request Example
  slug: pay-create-refund-request-example
- key_count: 3
  name: Pay Merchant Metadata Example
  slug: pay-merchant-metadata-example
- key_count: 2
  name: Pay Price Example
  slug: pay-price-example
- key_count: 6
  name: Pay Refund Example
  slug: pay-refund-example
- key_count: 3
  name: Pay Status Details Example
  slug: pay-status-details-example
- key_count: 3
  name: Pay Update Checkout Session Request Example
  slug: pay-update-checkout-session-request-example
features:
- 'Amazon (Web Services + Marketplace + Ads): hundreds of services across Cloud + Commerce'
- 'Detailed pricing: see https://aws.amazon.com/pricing/'
- 'Service: EC2 (compute)'
- 'Service: S3 (object storage)'
- 'Service: EBS (block storage)'
- 'Service: RDS (managed SQL)'
- 'Service: DynamoDB (NoSQL)'
- 'Service: Lambda (serverless)'
- 'Service: API Gateway'
- 'Service: CloudFront (CDN)'
- 'Service: Route 53 (DNS)'
- 'Service: VPC (networking)'
- 'Service: IAM (identity)'
- 'Service: KMS (encryption)'
- 'Service: Secrets Manager'
- 'Service: CloudWatch (monitoring)'
- 'Service: EKS (Kubernetes)'
- 'Service: ECS (containers)'
- 'Service: ECR (container registry)'
- 'Service: SQS (queue)'
- 'Service: SNS (pub-sub)'
- 'Service: SES (email)'
- 'Service: Bedrock (AI/ML)'
- 'Service: SageMaker (ML)'
- 'Service: Comprehend (NLP)'
- 'Service: Rekognition (vision)'
- 'Service: Polly (TTS)'
- 'Service: Transcribe (STT)'
- 'Service: Translate'
- 'Service: Athena (SQL on S3)'
- 'Service: Redshift (data warehouse)'
- 'Service: Glue (ETL)'
- 'Service: EMR (Hadoop)'
- 'Service: Kinesis (streaming)'
- 'Service: MSK (managed Kafka)'
- 'Service: OpenSearch'
- 'Service: QuickSight (BI)'
- 'Service: Amazon Advertising API'
- 'Service: Amazon Marketplace API'
- 'Service: Amazon SP API'
- 'Service: Amazon Pay'
- 'Service: Amazon Music API'
- 'Service: Amazon Drive (deprecated)'
finops:
- has_sources: true
  method: generated
  name: Amazon Finops
  primary_unit: ''
  service_category: Cloud + Commerce
  slug: amazon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon.png
integrations:
- description: SP-API is the modern replacement for the deprecated Amazon Marketplace Web Service (MWS) for all seller operations.
  name: Amazon MWS Legacy Migration
- description: Integrate smart home devices and services with Alexa voice control using the Smart Home Skill API.
  name: Alexa Smart Home
- description: OAuth 2.0 authentication for all Amazon developer APIs including SP-API, Advertising API, and ASK via Login with Amazon (LWA).
  name: Login with Amazon
- description: Affiliate program integration for the Creators API and Product Advertising API for commission-based product promotion.
  name: Amazon Associates Program
- description: Amazon Appstore SDK for Fire OS and Android apps with in-app purchasing and device targeting capabilities.
  name: Fire OS and Android
json_schemas:
- name: AdGroupResponse
  property_count: 3
  slug: advertising-ad-group-response
- name: AdGroup
  property_count: 5
  slug: advertising-ad-group
- name: CampaignResponse
  property_count: 3
  slug: advertising-campaign-response
- name: Campaign
  property_count: 8
  slug: advertising-campaign
- name: CreateAdGroupRequest
  property_count: 4
  slug: advertising-create-ad-group-request
- name: CreateCampaignRequest
  property_count: 6
  slug: advertising-create-campaign-request
- name: CreateKeywordRequest
  property_count: 6
  slug: advertising-create-keyword-request
- name: CreateTargetRequest
  property_count: 6
  slug: advertising-create-target-request
- name: KeywordResponse
  property_count: 3
  slug: advertising-keyword-response
- name: Keyword
  property_count: 7
  slug: advertising-keyword
- name: Profile
  property_count: 4
  slug: advertising-profile
- name: ReportRequestResponse
  property_count: 2
  slug: advertising-report-request-response
- name: ReportRequest
  property_count: 3
  slug: advertising-report-request
- name: ReportStatus
  property_count: 4
  slug: advertising-report-status
- name: TargetResponse
  property_count: 3
  slug: advertising-target-response
- name: Target
  property_count: 7
  slug: advertising-target
- name: UpdateCampaignRequest
  property_count: 4
  slug: advertising-update-campaign-request
- name: Address
  property_count: 9
  slug: pay-address
- name: Buyer
  property_count: 3
  slug: pay-buyer
- name: ChargePermission
  property_count: 9
  slug: pay-charge-permission
- name: Charge
  property_count: 9
  slug: pay-charge
- name: CheckoutSession
  property_count: 11
  slug: pay-checkout-session
- name: CreateChargeRequest
  property_count: 5
  slug: pay-create-charge-request
- name: CreateCheckoutSessionRequest
  property_count: 5
  slug: pay-create-checkout-session-request
- name: CreateRefundRequest
  property_count: 3
  slug: pay-create-refund-request
- name: MerchantMetadata
  property_count: 3
  slug: pay-merchant-metadata
- name: Price
  property_count: 2
  slug: pay-price
- name: Refund
  property_count: 6
  slug: pay-refund
- name: StatusDetails
  property_count: 3
  slug: pay-status-details
- name: UpdateCheckoutSessionRequest
  property_count: 3
  slug: pay-update-checkout-session-request
json_structures:
- name: Advertising Ad Group Response Structure
  property_count: 3
  slug: advertising-ad-group-response-structure
- name: Advertising Ad Group Structure
  property_count: 5
  slug: advertising-ad-group-structure
- name: Advertising Campaign Response Structure
  property_count: 3
  slug: advertising-campaign-response-structure
- name: Advertising Campaign Structure
  property_count: 8
  slug: advertising-campaign-structure
- name: Advertising Create Ad Group Request Structure
  property_count: 4
  slug: advertising-create-ad-group-request-structure
- name: Advertising Create Campaign Request Structure
  property_count: 6
  slug: advertising-create-campaign-request-structure
- name: Advertising Create Keyword Request Structure
  property_count: 6
  slug: advertising-create-keyword-request-structure
- name: Advertising Create Target Request Structure
  property_count: 6
  slug: advertising-create-target-request-structure
- name: Advertising Keyword Response Structure
  property_count: 3
  slug: advertising-keyword-response-structure
- name: Advertising Keyword Structure
  property_count: 7
  slug: advertising-keyword-structure
- name: Advertising Profile Structure
  property_count: 4
  slug: advertising-profile-structure
- name: Advertising Report Request Response Structure
  property_count: 2
  slug: advertising-report-request-response-structure
- name: Advertising Report Request Structure
  property_count: 3
  slug: advertising-report-request-structure
- name: Advertising Report Status Structure
  property_count: 4
  slug: advertising-report-status-structure
- name: Advertising Target Response Structure
  property_count: 3
  slug: advertising-target-response-structure
- name: Advertising Target Structure
  property_count: 7
  slug: advertising-target-structure
- name: Advertising Update Campaign Request Structure
  property_count: 4
  slug: advertising-update-campaign-request-structure
- name: Pay Address Structure
  property_count: 9
  slug: pay-address-structure
- name: Pay Buyer Structure
  property_count: 3
  slug: pay-buyer-structure
- name: Pay Charge Permission Structure
  property_count: 9
  slug: pay-charge-permission-structure
- name: Pay Charge Structure
  property_count: 9
  slug: pay-charge-structure
- name: Pay Checkout Session Structure
  property_count: 11
  slug: pay-checkout-session-structure
- name: Pay Create Charge Request Structure
  property_count: 5
  slug: pay-create-charge-request-structure
- name: Pay Create Checkout Session Request Structure
  property_count: 5
  slug: pay-create-checkout-session-request-structure
- name: Pay Create Refund Request Structure
  property_count: 3
  slug: pay-create-refund-request-structure
- name: Pay Merchant Metadata Structure
  property_count: 3
  slug: pay-merchant-metadata-structure
- name: Pay Price Structure
  property_count: 2
  slug: pay-price-structure
- name: Pay Refund Structure
  property_count: 6
  slug: pay-refund-structure
- name: Pay Status Details Structure
  property_count: 3
  slug: pay-status-details-structure
- name: Pay Update Checkout Session Request Structure
  property_count: 3
  slug: pay-update-checkout-session-request-structure
jsonld:
- class_count: 53
  name: Amazon Context
  property_count: 113
  slug: amazon-context
layout: provider
mcp_servers:
- description: Amazon Ads operates a first-party hosted MCP server, the Amazon Ads MCP Server, at https://advertising-ai.amazon.com/mcp. Amazon's docs describe it as a standardized access layer that translates the A
  name: Amazon MCP Server
  slug: amazon-mcp-yml
modified: '2026-05-19'
name: Amazon
nav: Providers
network: true
overview: 'Amazon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Ad Groups API, Campaigns API, Charge Permissions API, and 10 more. Tagged areas include Amazon, Advertising, Alexa, E-Commerce, and Marketplace.


  The Amazon catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, developer console, and 44 more developer resources.'
plans:
- name: Amazon Plans Pricing
  plan_count: 3
  slug: amazon-plans-pricing
press:
- date: ''
  title: Artificial Intelligence
  url: https://aws.amazon.com/blogs/machine-learning/
- date: ''
  title: Announcements | Artificial Intelligence
  url: https://aws.amazon.com/blogs/machine-learning/category/post-types/announcements/
- date: ''
  title: AI Technology - Artificial Intelligence
  url: https://aws.amazon.com/ai/
- date: ''
  title: Latest news about AI at Amazon
  url: https://www.aboutamazon.com/artificial-intelligence-ai-news
- date: ''
  title: Press Center - US Press Center - Amazon's Press Releases
  url: https://press.aboutamazon.com/press-release-archive
random_paper: 6
rate_limits:
- limit_count: 33
  name: Amazon Rate Limits
  slug: amazon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon API Rules
  rule_count: 22
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 11
  slug: amazon-spectral-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.21
  coverage:
    artifact_dirs: 44
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 74.8
    developer_ergonomics: 64.0
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon/amazon-2026-06-20T171600.png
security:
- kind: authentication
  name: Amazon Authentication
  slug: amazon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Amazon Domain Security
  slug: amazon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Vulnerability Disclosure
  slug: amazon-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: amazon
tags:
- Amazon
- Advertising
- Alexa
- E-Commerce
- Marketplace
- Payments
- Voice
- Fortune 100
- Agentic Commerce
use_cases:
- description: Automate product listing creation, price updates, inventory management, and order fulfillment for Amazon marketplace sellers.
  name: Marketplace Seller Automation
- description: Build automated bid management and campaign optimization tools using the Amazon Advertising API and performance reporting.
  name: Advertising Campaign Optimization
- description: Add Amazon Pay as a payment option for external e-commerce sites to reduce checkout friction and increase conversion rates.
  name: E-Commerce Payment Integration
- description: Create Alexa skills for voice-driven shopping, home automation, and customer service interactions.
  name: Voice Commerce and Smart Home
- description: Build product recommendation engines and affiliate content sites using the Creators API for real-time Amazon product data.
  name: Affiliate Content Monetization
website: https://www.amazon.com/
---
