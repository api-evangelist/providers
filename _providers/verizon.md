---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Verizon Agentic Access
  operation_count: 8
  slug: verizon-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 18
apis:
- description: Software Management Services API lets customers manage, schedule and distribute software updates to eligible 4G and 5G Internet of Things devices.
  name: Verizon 5G Edge
  slug: verizon-5g-edge
- description: Available exclusively for IP Contact Center (IPCC) customers, our Communications Platform as a Service (CPaaS) offering provides a set of APIs that you can leverage to build customized solutions for i
  name: Verizon Communications Platform as a Service (CPaaS)
  slug: communications-platform-as-a-service
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Inventory Management
  slug: verizon-inventory-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Incident Management
  slug: verizon-incident-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Change Management
  slug: verizon-change-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Event Management
  slug: verizon-event-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Problem Management
  slug: verizon-problem-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Order Management
  slug: verizon-order-management
- description: Verizon provides customers a suite of TM Forum certified service management APIs and associated documentation that expose Verizons ITIL (Information Technology Infrastructure Library) functions. These
  name: Verizon Billing Management
  slug: verizon-billing-management
- description: These innovative network provisioning API solutions can be deployed in the enterprises network eco-system to drive real-time network adjustments according to their changing business needs. Taking an a
  name: Verizon Dynamic Bandwidth APIs
  slug: verizon-dynamic-bandwidth-apis
- description: MEF-standardized Dynamic Network Manager APIs. Verizon documents the same API surface under four product families — Private IP, Internet Dedicated, E-Line and E-LAN — which is why this appeared four t
  name: Dynamic Network Manager (DNM) Standardized APIs
  slug: dynamic-network-manager-dnm-standardized-apis
- description: SCI supports APIs to fetch data consumption and bandwidth utilization measurements for the SCI connection to the cloud.
  name: Secure Cloud Interconnect APIs Utilization
  slug: secure-cloud-interconnect-apis-utilization
- description: SCI supports APIs to fetch data consumption and bandwidth utilization measurements for the SCI connection to the cloud.
  name: Secure Cloud Interconnect APIs Billing Usage
  slug: secure-cloud-interconnect-apis-billing-usage
- baseURL: https://thingspace.verizon.com/api/m2m/v2
  baseurl_source: declared
  description: Account information and management
  name: Verizon Accounts API
  phrasing_intents:
  - id: getAccountInformation
    intent: Get information about a ThingSpace account
    question: What type of account is a given account name?
  phrasing_ops: 1
  slug: verizon-accounts-api
- baseURL: https://thingspace.verizon.com/api/m2m/v2
  baseurl_source: declared
  description: Callback subscription management
  name: Verizon Callbacks API
  phrasing_intents:
  - id: listRegisteredCallbacks
    intent: List registered callback endpoints
    question: Which callback URLs are registered for my account?
  - id: registerCallback
    intent: Register a callback URL for device events
    question: How do I get notified when devices change status?
  phrasing_ops: 2
  slug: verizon-callbacks-api
- baseURL: https://thingspace.verizon.com/api/m2m/v2
  baseurl_source: declared
  description: Device activation, deactivation, and management
  name: Verizon Devices API
  phrasing_intents:
  - id: listDevicesInAccount
    intent: List devices in an account
    question: Which devices are in my ThingSpace account?
  - id: activateDevices
    intent: Activate multiple devices at once
    question: How do I activate many devices to a service plan in one call?
  - id: deactivateDevices
    intent: Deactivate devices from the network
    question: How do I deactivate devices from the network?
  phrasing_ops: 3
  slug: verizon-devices-api
- baseURL: https://thingspace.verizon.com/api/m2m/v2
  baseurl_source: declared
  description: Session management and authentication
  name: Verizon Session API
  phrasing_intents:
  - id: loginSession
    intent: Log in to ThingSpace and get an access token
    question: How do I get an access token for the ThingSpace API?
  phrasing_ops: 1
  slug: verizon-session-api
- baseURL: https://thingspace.verizon.com/api/m2m/v2
  baseurl_source: declared
  description: SMS messaging to devices
  name: Verizon SMS API
  phrasing_intents:
  - id: sendSmsToDevices
    intent: Send an SMS to one or more devices
    question: How do I text a message to several IoT devices at once?
  phrasing_ops: 1
  slug: verizon-sms-api
artifact_total: 98
asyncapis:
- description: ''
  name: Verizon Thingspace Callbacks Webhooks
  slug: verizon-thingspace-callbacks-webhooks
collections:
- collection_type: open
  name: Verizon ThingSpace Connectivity Management Accounts API
  slug: open-verizon-accounts-api
- collection_type: open
  name: Verizon ThingSpace Connectivity Management Accounts Callbacks API
  slug: open-verizon-callbacks-api
- collection_type: open
  name: Verizon ThingSpace Connectivity Management Accounts Devices API
  slug: open-verizon-devices-api
- collection_type: open
  name: Verizon ThingSpace Connectivity Management Accounts Session API
  slug: open-verizon-session-api
- collection_type: open
  name: Verizon ThingSpace Connectivity Management Accounts SMS API
  slug: open-verizon-sms-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/verizon/overview
- group: commercial
  href: https://artifacts.apis.io/verizon/plans/verizon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verizon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/verizon/rate-limits/verizon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verizon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/verizon/finops/verizon-finops.yml
  title: ''
  type: FinOps
  url: finops/verizon-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.verizon.com/about/news
- group: agent
  href: https://artifacts.apis.io/verizon/agentic-access/verizon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verizon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/verizon/security/verizon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verizon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verizon/security/verizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verizon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/verizon/authentication/verizon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verizon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verizon/scopes/verizon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/verizon-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verizon
- group: company
  title: ''
  type: Website
  url: https://www.verizon.com
- group: agent
  title: Verizon llms.txt
  type: LlmsText
  url: https://www.verizon.com/llms.txt
- group: start
  title: Portal
  type: Portal
  url: https://developers.verizon.com/
- group: operate
  title: Help - Verizon API Marketplace
  type: Support
  url: https://developers.verizon.com/#/apis/ns/documentation/help
- group: operate
  title: FAQ - Verizon API Marketplace
  type: FAQ
  url: https://developers.verizon.com/#/apis/ns/documentation/frequently-asked-questions
- group: start
  title: My Verizon login. Sign in to your Verizon Wireless or Fios Account
  type: Login
  url: https://secure.verizon.com/signin?goto=https://developers.verizon.com/apis/sec/v1/login
- group: start
  title: Register a service
  type: Signup
  url: https://secure.verizon.com/account/register/start?goto=https%3A%2F%2Fdevelopers.verizon.com%2Fapis%2Fsec%2Fv1%2Flogin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verizon.com/about/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verizon.com/about/terms-conditions/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/verizon/refs/heads/main/rules/verizon-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/verizon/refs/heads/main/vocabulary/verizon-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/verizon/llms/verizon-llms.txt
  title: llms.txt (API Evangelist generated)
  type: LLMsTxt
  url: llms/verizon-llms.txt
- group: build
  href: https://artifacts.apis.io/verizon/packages/verizon-packages.yml
  title: ''
  type: Packages
  url: packages/verizon-packages.yml
- group: build
  href: https://artifacts.apis.io/verizon/packages/verizon-packages.yml
  title: Verizon API client libraries
  type: SDKs
  url: packages/verizon-packages.yml
- group: agent
  href: https://artifacts.apis.io/verizon/mcp/verizon-mcp.yml
  title: ThingSpace MCP tool candidate (API Evangelist derived — Verizon operates no MCP server)
  type: X-MCPServerCandidate
  url: mcp/verizon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verizon/skills/_index.yml
  title: Verizon ThingSpace agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/verizon/grpc/verizon-etx-protobuf.yml
  title: Edge Transportation Exchange protobuf
  type: Protobuf
  url: grpc/verizon-etx-protobuf.yml
- group: design
  href: https://artifacts.apis.io/verizon/conformance/verizon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verizon-conformance.yml
- group: design
  href: https://artifacts.apis.io/verizon/errors/verizon-error-codes.yml
  title: ThingSpace error-code registry
  type: ErrorCatalog
  url: errors/verizon-error-codes.yml
- group: design
  href: https://artifacts.apis.io/verizon/errors/verizon-problem-types.yml
  title: HTTP problem types derived from the OpenAPI
  type: ErrorCatalog
  url: errors/verizon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verizon/lifecycle/verizon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verizon-lifecycle.yml
- group: operate
  title: Verizon service outage status (network services, not API-scoped)
  type: StatusPage
  url: https://www.verizon.com/support/service-outage-status/
- group: design
  href: https://artifacts.apis.io/verizon/conventions/verizon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verizon-conventions.yml
- group: operate
  href: https://artifacts.apis.io/verizon/changelog/verizon-changelog.yml
  title: ThingSpace What's New
  type: ChangeLog
  url: changelog/verizon-changelog.yml
- group: start
  href: https://artifacts.apis.io/verizon/sandbox/verizon-sandbox.yml
  title: ThingSpace API Console and simulator
  type: Sandbox
  url: sandbox/verizon-sandbox.yml
- group: design
  href: https://artifacts.apis.io/verizon/data-model/verizon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verizon-data-model.yml
- group: design
  href: https://artifacts.apis.io/verizon/asyncapi/verizon-thingspace-callbacks-webhooks.yml
  title: ThingSpace callback services
  type: Webhooks
  url: asyncapi/verizon-thingspace-callbacks-webhooks.yml
- group: auth
  title: Report a security vulnerability
  type: Security
  url: https://www.verizon.com/solutions-and-services/report-security-vulnerability/
- group: other
  href: https://artifacts.apis.io/verizon/overlays/verizon-accounts-api-overlay.yaml
  title: Accounts API overlay
  type: Overlay
  url: overlays/verizon-accounts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/verizon/overlays/verizon-callbacks-api-overlay.yaml
  title: Callbacks API overlay
  type: Overlay
  url: overlays/verizon-callbacks-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/verizon/overlays/verizon-devices-api-overlay.yaml
  title: Devices API overlay
  type: Overlay
  url: overlays/verizon-devices-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/verizon/overlays/verizon-session-api-overlay.yaml
  title: Session API overlay
  type: Overlay
  url: overlays/verizon-session-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/verizon/overlays/verizon-sms-api-overlay.yaml
  title: SMS API overlay
  type: Overlay
  url: overlays/verizon-sms-api-overlay.yaml
- group: docs
  title: ThingSpace API documentation
  type: Documentation
  url: https://thingspace.verizon.com/documentation/api-documentation.html
- group: docs
  title: Connectivity Management API Reference
  type: APIReference
  url: https://thingspace.verizon.com/documentation/apis/connectivity-management/api-reference.html
- group: start
  title: Introduction to the Connectivity Management API
  type: GettingStarted
  url: https://thingspace.verizon.com/documentation/apis/connectivity-management/getting-started.html
- group: build
  title: Verizon on GitHub
  type: GitHubOrganization
  url: https://github.com/Verizon
- group: other
  href: https://artifacts.apis.io/verizon/privacy/verizon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verizon-privacy-policy.yml
created: '2024-11-19'
description: Verizon is a leading telecommunications company providing wireless, wireline, broadband, and global enterprise services. Verizon offers developer APIs for IoT device management via ThingSpace, 5G edge computing, TM Forum service management, dynamic network bandwidth, and communications platform APIs for contact center and SMS solutions.
examples:
- key_count: 7
  name: Thingspace Connectivity Account Information Example
  slug: thingspace-connectivity-account-information-example
- key_count: 1
  name: Thingspace Connectivity Activate Devices Request Example
  slug: thingspace-connectivity-activate-devices-request-example
- key_count: 2
  name: Thingspace Connectivity Callback Summary Example
  slug: thingspace-connectivity-callback-summary-example
- key_count: 2
  name: Thingspace Connectivity Carrier Information Example
  slug: thingspace-connectivity-carrier-information-example
- key_count: 3
  name: Thingspace Connectivity Deactivate Devices Request Example
  slug: thingspace-connectivity-deactivate-devices-request-example
- key_count: 2
  name: Thingspace Connectivity Device Id Example
  slug: thingspace-connectivity-device-id-example
- key_count: 5
  name: Thingspace Connectivity Device Information Example
  slug: thingspace-connectivity-device-information-example
- key_count: 2
  name: Thingspace Connectivity Device List Request Example
  slug: thingspace-connectivity-device-list-request-example
- key_count: 3
  name: Thingspace Connectivity Device List Response Example
  slug: thingspace-connectivity-device-list-response-example
- key_count: 2
  name: Thingspace Connectivity Device Request Response Example
  slug: thingspace-connectivity-device-request-response-example
- key_count: 2
  name: Thingspace Connectivity Feature Example
  slug: thingspace-connectivity-feature-example
- key_count: 3
  name: Thingspace Connectivity Ip Pool Example
  slug: thingspace-connectivity-ip-pool-example
- key_count: 4
  name: Thingspace Connectivity Register Callback Request Example
  slug: thingspace-connectivity-register-callback-request-example
- key_count: 3
  name: Thingspace Connectivity Send Sms Request Example
  slug: thingspace-connectivity-send-sms-request-example
- key_count: 2
  name: Thingspace Connectivity Session Login Request Example
  slug: thingspace-connectivity-session-login-request-example
- key_count: 2
  name: Thingspace Connectivity Session Login Response Example
  slug: thingspace-connectivity-session-login-response-example
features:
- 'Verizon: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Verizon Network APIs (5G, location, identity) sold via the Verizon Open Innovation API portal with custom enterprise contracts.
finops:
- has_sources: true
  method: generated
  name: Verizon Finops
  primary_unit: ''
  service_category: Telecommunications
  slug: verizon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verizon.png
integrations:
- description: Deploy 5G Edge applications on Verizon MEC nodes through AWS Wavelength partnership.
  name: AWS Wavelength
- description: Build edge-native applications through Verizon and Google Cloud edge computing integration.
  name: Google Cloud MEC
- description: Connect TM Forum service management APIs to ServiceNow and other ITSM platforms.
  name: ITSM Platforms
- description: Integrate ThingSpace device management with enterprise IoT platforms and data lakes.
  name: IoT Platforms
json_schemas:
- name: AccountInformation
  property_count: 7
  slug: thingspace-connectivity-account-information
- name: ActivateDevicesRequest
  property_count: 1
  slug: thingspace-connectivity-activate-devices-request
- name: CallbackSummary
  property_count: 2
  slug: thingspace-connectivity-callback-summary
- name: CarrierInformation
  property_count: 2
  slug: thingspace-connectivity-carrier-information
- name: DeactivateDevicesRequest
  property_count: 3
  slug: thingspace-connectivity-deactivate-devices-request
- name: DeviceId
  property_count: 2
  slug: thingspace-connectivity-device-id
- name: DeviceInformation
  property_count: 5
  slug: thingspace-connectivity-device-information
- name: DeviceListRequest
  property_count: 2
  slug: thingspace-connectivity-device-list-request
- name: DeviceListResponse
  property_count: 3
  slug: thingspace-connectivity-device-list-response
- name: DeviceRequestResponse
  property_count: 2
  slug: thingspace-connectivity-device-request-response
- name: Feature
  property_count: 2
  slug: thingspace-connectivity-feature
- name: IpPool
  property_count: 3
  slug: thingspace-connectivity-ip-pool
- name: RegisterCallbackRequest
  property_count: 4
  slug: thingspace-connectivity-register-callback-request
- name: SendSmsRequest
  property_count: 3
  slug: thingspace-connectivity-send-sms-request
- name: SessionLoginRequest
  property_count: 2
  slug: thingspace-connectivity-session-login-request
- name: SessionLoginResponse
  property_count: 2
  slug: thingspace-connectivity-session-login-response
json_structures:
- name: Thingspace Connectivity Account Information Structure
  property_count: 7
  slug: thingspace-connectivity-account-information-structure
- name: Thingspace Connectivity Activate Devices Request Structure
  property_count: 1
  slug: thingspace-connectivity-activate-devices-request-structure
- name: Thingspace Connectivity Callback Summary Structure
  property_count: 2
  slug: thingspace-connectivity-callback-summary-structure
- name: Thingspace Connectivity Carrier Information Structure
  property_count: 2
  slug: thingspace-connectivity-carrier-information-structure
- name: Thingspace Connectivity Deactivate Devices Request Structure
  property_count: 3
  slug: thingspace-connectivity-deactivate-devices-request-structure
- name: Thingspace Connectivity Device Id Structure
  property_count: 2
  slug: thingspace-connectivity-device-id-structure
- name: Thingspace Connectivity Device Information Structure
  property_count: 5
  slug: thingspace-connectivity-device-information-structure
- name: Thingspace Connectivity Device List Request Structure
  property_count: 2
  slug: thingspace-connectivity-device-list-request-structure
- name: Thingspace Connectivity Device List Response Structure
  property_count: 3
  slug: thingspace-connectivity-device-list-response-structure
- name: Thingspace Connectivity Device Request Response Structure
  property_count: 2
  slug: thingspace-connectivity-device-request-response-structure
- name: Thingspace Connectivity Feature Structure
  property_count: 2
  slug: thingspace-connectivity-feature-structure
- name: Thingspace Connectivity Ip Pool Structure
  property_count: 3
  slug: thingspace-connectivity-ip-pool-structure
- name: Thingspace Connectivity Register Callback Request Structure
  property_count: 4
  slug: thingspace-connectivity-register-callback-request-structure
- name: Thingspace Connectivity Send Sms Request Structure
  property_count: 3
  slug: thingspace-connectivity-send-sms-request-structure
- name: Thingspace Connectivity Session Login Request Structure
  property_count: 2
  slug: thingspace-connectivity-session-login-request-structure
- name: Thingspace Connectivity Session Login Response Structure
  property_count: 2
  slug: thingspace-connectivity-session-login-response-structure
jsonld:
- class_count: 16
  name: Verizon Thingspace Connectivity Context
  property_count: 43
  slug: verizon-thingspace-connectivity-context
layout: provider
modified: '2026-10-06'
name: Verizon
nav: Providers
network: true
overview: 'Verizon is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Callbacks API, Devices API, and 15 more. Tagged areas include Wireless, Telecommunications, IoT, 5G, and Enterprise.


  The Verizon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Verizon''s developer surface includes engineering blog, authentication, developer portal, support, FAQ, signup flow, changelog, and 42 more developer resources.'
plans:
- name: Verizon Plans Pricing
  plan_count: 1
  slug: verizon-plans-pricing
press:
- date: ''
  title: Verizon Business and AWS accelerate AI applications at ...
  url: https://www.verizon.com/about/news/verizon-business-and-aws-new-fiber-deal
- date: ''
  title: Verizon infuses AI in network, accelerates Open RAN ...
  url: https://www.samsung.com/global/business/networks/insights/press-release/0224-verizon-infuses-ai-in-network-accelerates-open-ran-innovation-with-multi-vendor-ran-intelligent-controller-deployment/
- date: ''
  title: Responsible Artificial Intelligence | About Verizon
  url: https://www.verizon.com/about/investors/responsible-ai-program
- date: ''
  title: 'Verizon AI Connect: AI Network Infrastructure and ...'
  url: https://www.verizon.com/business/solutions/ai-connect/
- date: ''
  title: Verizon unveils AI strategy to power next-gen AI demands
  url: https://www.verizon.com/about/news/verizon-unveils-ai-strategy-power-next-gen-ai-demands
random_paper: 21
rate_limits:
- limit_count: 1
  name: Verizon Rate Limits
  slug: verizon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Verizon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: verizon-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Verizon API Rules
  rule_count: 33
  severity_counts:
    error: 17
    hint: 0
    info: 3
    warn: 13
  slug: verizon-spectral-rules
scopes:
- name: Verizon Scopes
  scope_count: 3
  slug: verizon-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 20.4
      score: 36.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 0.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 37.7
    developer_ergonomics: 82.0
    discoverability: 78.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 36.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/verizon/verizon-2026-06-20T200943.png
security:
- kind: authentication
  name: Verizon Authentication
  slug: verizon-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Verizon Domain Security
  slug: verizon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verizon Vulnerability Disclosure
  slug: verizon-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Activate IoT devices on a Verizon ThingSpace account
  slug: verizon-activate-iot-devices
  url: https://artifacts.apis.io/verizon/skills/verizon-activate-iot-devices.md
- name: Register Verizon ThingSpace callback listeners
  slug: verizon-register-callback-listeners
  url: https://artifacts.apis.io/verizon/skills/verizon-register-callback-listeners.md
- name: Send SMS to Verizon ThingSpace IoT devices
  slug: verizon-send-sms-to-devices
  url: https://artifacts.apis.io/verizon/skills/verizon-send-sms-to-devices.md
slug: verizon
tags:
- Wireless
- Telecommunications
- IoT
- 5G
- Enterprise
- Network APIs
- Fortune 100
use_cases:
- description: Manage large-scale IoT device fleets with activation, deactivation, and status monitoring.
  name: IoT Fleet Management
- description: Remotely diagnose, configure, and update IoT devices over Verizon's wireless network.
  name: Remote Device Management
- description: Automate network bandwidth provisioning and IT service management with TM Forum APIs.
  name: Enterprise Network Automation
- description: Build ultra-low-latency applications on Verizon's 5G edge computing infrastructure.
  name: 5G Edge Applications
- description: Build customized IVR and call routing solutions with Verizon's CPaaS Voice API.
  name: Contact Center Modernization
website: https://www.verizon.com
---
