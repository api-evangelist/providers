---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: AT&T Agentic Access
  operation_count: 53
  slug: att-agentic-access
  summary_line: 53 operations · 26 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: 'Wireline business APIs enabling partners to expedite quoting, service qualification, and ordering of AT&T wireline products. Includes Quick Quote, Product Catalog, Service Qualification, Price Offer, '
  name: AT&T Alliance Wireline APIs
  slug: att-alliance-wireline-apis
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Balance Management API from AT&T — 1 operation(s) for balance management.
  name: AT&T Balance Management API
  slug: att-balance-management-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Device Management API from AT&T — 2 operation(s) for device management.
  name: AT&T Device Management API
  slug: att-device-management-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Geographic Sites API from AT&T — 1 operation(s) for geographic sites.
  name: AT&T Geographic Sites API
  slug: att-geographic-sites-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: The Inbox Management API from AT&T — 2 operation(s) for inbox management.
  name: AT&T Inbox Management API
  slug: att-inbox-management-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: The Messages API from AT&T — 2 operation(s) for messages.
  name: AT&T Messages API
  slug: att-messages-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Number Management API from AT&T — 2 operation(s) for number management.
  name: AT&T Number Management API
  slug: att-number-management-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Porting API from AT&T — 3 operation(s) for porting.
  name: AT&T Porting API
  slug: att-porting-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Product Orders API from AT&T — 1 operation(s) for product orders.
  name: AT&T Product Orders API
  slug: att-product-orders-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Service Management API from AT&T — 1 operation(s) for service management.
  name: AT&T Service Management API
  slug: att-service-management-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: The Subscriber Management API from AT&T — 1 operation(s) for subscriber management.
  name: AT&T Subscriber Management API
  slug: att-subscriber-management-api
- description: TM Forum-aligned APIs for mobile virtual network operators (MVNOs) on the AT&T network. The MVNX API suite covers subscriber activation, number portability, device management, service lifecycle manage
  name: AT&T MVNO APIs
  slug: att-mvno-apis
- description: REST APIs for AT&T Business Voice and Cloud Voice services enabling partners to manage service ordering, provisioning, and administration for AT&T's enterprise voice and cloud communication products.
  name: AT&T Cloud Voice APIs
  slug: att-cloud-voice-apis
- description: Seamless API integration with AT&T's wireless and wireline IT and ordering systems. eBonding APIs enable enterprise partners and resellers to integrate their BSS/OSS systems directly with AT&T's backe
  name: AT&T eBonding APIs
  slug: att-ebonding-apis
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: Track and manage existing orders
  name: AT&T Order Management API
  slug: att-order-management-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: Place and manage service orders
  name: AT&T Product Ordering API
  slug: att-product-ordering-api
- baseURL: https://devex-web.att.com
  baseurl_source: declared
  description: Check service availability at a location
  name: AT&T Service Qualification API
  slug: att-service-qualification-api
- baseURL: https://api.att.com/camara/device-status/v1
  baseurl_source: declared
  description: The Device Connectivity API from AT&T — 1 operation(s) for device connectivity.
  name: AT&T Device Connectivity API
  slug: att-device-connectivity-api
- baseURL: https://api.att.com/camara/device-status/v1
  baseurl_source: declared
  description: The Device Roaming API from AT&T — 1 operation(s) for device roaming.
  name: AT&T Device Roaming API
  slug: att-device-roaming-api
- baseURL: https://api.att.com/network/insights/v1
  baseurl_source: declared
  description: The Network Metrics API from AT&T — 1 operation(s) for network metrics.
  name: AT&T Network Metrics API
  slug: att-network-metrics-api
- baseURL: https://api.att.com/camara/qod/v1
  baseurl_source: declared
  description: The QoD Sessions API from AT&T — 2 operation(s) for qod sessions.
  name: AT&T Quality on Demand API
  slug: att-qod-sessions-api
- baseURL: https://api.att.com/network/threat-detection/v1
  baseurl_source: declared
  description: The Threat Subscriptions API from AT&T — 1 operation(s) for threat subscriptions.
  name: AT&T Threat Subscriptions API
  slug: att-threat-subscriptions-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: Device connectivity and roaming status
  name: AT&T Device Status API
  slug: att-device-status-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: Network performance metrics
  name: AT&T Network Insights API
  slug: att-network-insights-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: 5G QoS session management
  name: AT&T Quality on Demand API
  slug: att-quality-on-demand-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: Short Message Service operations
  name: AT&T SMS API
  slug: att-sms-api
- baseURL: https://api.att.com
  baseurl_source: declared
  description: 'AT&T OAuth 2.0 authentication API providing access tokens for all AT&T REST APIs. Supports Authorization Code, Client Credentials, and Refresh Token grant types. Scopes include ADS, MMS, SMS, SPEECH, '
  name: AT&T OAuth 2.0 API
  slug: att-oauth-api
- baseURL: https://myhomenetwork.att.com
  baseurl_source: declared
  description: The Chatgptapps API from AT&T, for chatgptapps.
  name: AT&T Chatgptapps API
  slug: att-chatgptapps-api
- baseURL: https://api.att.com/camara
  baseurl_source: declared
  description: Silent phone number verification
  name: AT&T Number Verification API
  slug: att-number-verification-api
- baseURL: https://api.att.com/camara
  baseurl_source: declared
  description: SIM card change detection for fraud prevention
  name: AT&T SIM Swap API
  slug: att-sim-swap-api
- baseURL: https://api.att.com/camara
  baseurl_source: declared
  description: Mobility threat and anomaly detection
  name: AT&T Threat Detection API
  slug: att-threat-detection-api
artifact_total: 408
collections:
- collection_type: postman
  name: AT&T Authentication API
  slug: postman-att-authentication-api
- collection_type: postman
  name: AT&T Balance Management API
  slug: postman-att-balance-management-api
- collection_type: postman
  name: AT&T Device Connectivity API
  slug: postman-att-device-connectivity-api
- collection_type: postman
  name: AT&T Device Management API
  slug: postman-att-device-management-api
- collection_type: postman
  name: AT&T Device Roaming API
  slug: postman-att-device-roaming-api
- collection_type: postman
  name: AT&T Geographic Sites API
  slug: postman-att-geographic-sites-api
- collection_type: postman
  name: AT&T Inbox Management API
  slug: postman-att-inbox-management-api
- collection_type: postman
  name: AT&T Messages API
  slug: postman-att-messages-api
- collection_type: postman
  name: AT&T Network Metrics API
  slug: postman-att-network-metrics-api
- collection_type: postman
  name: AT&T Number Management API
  slug: postman-att-number-management-api
- collection_type: postman
  name: AT&T Number Verification API
  slug: postman-att-number-verification-api
- collection_type: postman
  name: AT&T Order Management API
  slug: postman-att-order-management-api
- collection_type: postman
  name: AT&T Porting API
  slug: postman-att-porting-api
- collection_type: postman
  name: AT&T Product Ordering API
  slug: postman-att-product-ordering-api
- collection_type: postman
  name: AT&T Product Orders API
  slug: postman-att-product-orders-api
- collection_type: postman
  name: AT&T Quality on Demand API
  slug: postman-att-qod-sessions-api
- collection_type: postman
  name: AT&T Service Management API
  slug: postman-att-service-management-api
- collection_type: postman
  name: AT&T Service Qualification API
  slug: postman-att-service-qualification-api
- collection_type: postman
  name: AT&T SIM Swap API
  slug: postman-att-sim-swap-api
- collection_type: postman
  name: AT&T SMS Messaging API
  slug: postman-att-sms-messaging-api
- collection_type: postman
  name: AT&T Subscriber Management API
  slug: postman-att-subscriber-management-api
- collection_type: postman
  name: AT&T Threat Detection API
  slug: postman-att-threat-detection-api
- collection_type: postman
  name: AT&T Threat Subscriptions API
  slug: postman-att-threat-subscriptions-api
- collection_type: open
  name: AT&T Authentication API
  slug: open-att-authentication-api
- collection_type: open
  name: AT&T Balance Management API
  slug: open-att-balance-management-api
- collection_type: open
  name: AT&T Device Connectivity API
  slug: open-att-device-connectivity-api
- collection_type: open
  name: AT&T Device Management API
  slug: open-att-device-management-api
- collection_type: open
  name: AT&T Device Roaming API
  slug: open-att-device-roaming-api
- collection_type: open
  name: AT&T Geographic Sites API
  slug: open-att-geographic-sites-api
- collection_type: open
  name: AT&T Inbox Management API
  slug: open-att-inbox-management-api
- collection_type: open
  name: AT&T Messages API
  slug: open-att-messages-api
- collection_type: open
  name: AT&T Network Metrics API
  slug: open-att-network-metrics-api
- collection_type: open
  name: AT&T Number Management API
  slug: open-att-number-management-api
- collection_type: open
  name: AT&T Number Verification API
  slug: open-att-number-verification-api
- collection_type: open
  name: AT&T Order Management API
  slug: open-att-order-management-api
- collection_type: open
  name: AT&T Porting API
  slug: open-att-porting-api
- collection_type: open
  name: AT&T Product Ordering API
  slug: open-att-product-ordering-api
- collection_type: open
  name: AT&T Product Orders API
  slug: open-att-product-orders-api
- collection_type: open
  name: AT&T Quality on Demand API
  slug: open-att-qod-sessions-api
- collection_type: open
  name: AT&T Service Management API
  slug: open-att-service-management-api
- collection_type: open
  name: AT&T Service Qualification API
  slug: open-att-service-qualification-api
- collection_type: open
  name: AT&T SIM Swap API
  slug: open-att-sim-swap-api
- collection_type: open
  name: AT&T SMS Messaging API
  slug: open-att-sms-messaging-api
- collection_type: open
  name: AT&T Subscriber Management API
  slug: open-att-subscriber-management-api
- collection_type: open
  name: AT&T Threat Detection API
  slug: open-att-threat-detection-api
- collection_type: open
  name: AT&T Threat Subscriptions API
  slug: open-att-threat-subscriptions-api
common:
- group: agent
  href: https://artifacts.apis.io/att/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/att/rules/att-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/att-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/att/rules/att-rules.yml
  title: ''
  type: Spectral
  url: rules/att-rules.yml
- group: design
  href: https://artifacts.apis.io/att/rules/att-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/att-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/att/json-ld/enterprise-apis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enterprise-apis-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-sms-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-sms-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-sim-swap-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-sim-swap-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-quality-on-demand-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-quality-on-demand-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-number-verification-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-number-verification-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-network-insights-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-network-insights-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-mvnx-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-mvnx-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-mobility-threat-anomaly-detection-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-mobility-threat-anomaly-detection-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-in-app-messaging-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-in-app-messaging-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-device-status-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-device-status-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/json-ld/att-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/att-context.jsonld
- group: design
  href: https://artifacts.apis.io/att/vocabulary/att-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/att-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/att/data-model/att-data-model.yml
  title: ''
  type: DataModel
  url: data-model/att-data-model.yml
- group: design
  href: https://artifacts.apis.io/att/errors/att-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/att-problem-types.yml
- group: design
  href: https://artifacts.apis.io/att/conformance/att-conformance.yml
  title: ''
  type: Conformance
  url: conformance/att-conformance.yml
- group: agent
  href: https://artifacts.apis.io/att/llms/att-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/att-llms.txt
- group: other
  href: https://artifacts.apis.io/att/a2a/att-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/att-a2a.yml
- group: agent
  href: https://artifacts.apis.io/att/well-known/att-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/att-well-known.yml
- group: other
  href: https://artifacts.apis.io/att/hosts/att-hosts.yml
  title: ''
  type: Hosts
  url: hosts/att-hosts.yml
- group: build
  href: https://artifacts.apis.io/att/integrations/att-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/att-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/att/vendors/att-vendors.yml
  title: ''
  type: Vendors
  url: vendors/att-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/att/plans/att-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/att-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/att/rate-limits/att-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/att-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/att/finops/att-finops.yml
  title: ''
  type: FinOps
  url: finops/att-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/att/overview
- group: agent
  href: https://artifacts.apis.io/att/agentic-access/att-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/att-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/att/security/att-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/att-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/att/authentication/att-authentication.yml
  title: ''
  type: Authentication
  url: authentication/att-authentication.yml
- group: auth
  href: https://artifacts.apis.io/att/scopes/att-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/att-scopes.yml
- group: design
  href: https://artifacts.apis.io/att/rules/att-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/att-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/att/vocabulary/att-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/att-vocabulary.yaml
- group: company
  title: ''
  type: Website
  url: https://www.att.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.att.com/s/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devex-web.att.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devex-web.att.com/developer-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.att.com/s/
- group: docs
  title: ''
  type: Documentation
  url: https://devex-web.att.com/developer-hub/
- group: start
  title: ''
  type: GettingStarted
  url: https://devex-web.att.com/developer-hub/docs/network-api-accelerator-program
- group: auth
  title: ''
  type: Authentication
  url: https://developer.att.com/oauth-2/docs
- group: operate
  title: ''
  type: Support
  url: https://developer.att.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://developer.att.com/support/faqs/att-developer-program-and-api-platform-faqs
- group: start
  title: ''
  type: Signup
  url: https://developer.att.com/developer/manageMyAccount.jsp
- group: start
  title: ''
  type: Signup
  url: https://devex-web.att.com/developer-hub/docs/network-api-accelerator-program
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.att.com/gen/general?pid=11561
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.att.com/gen/privacy-policy?pid=2506
- group: company
  title: ''
  type: Blog
  url: https://about.att.com/blogs
- group: operate
  title: ''
  type: StatusPage
  url: https://www.att.com/support/article/wireless/KM1000428
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/att
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attdevsupport
- group: other
  title: ''
  type: X
  url: https://x.com/att
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/att
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/att
- group: commercial
  href: https://artifacts.apis.io/att/terms/att-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/att-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/att/eligibility/att-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/att-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/att/ai-preferences/att-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/att-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/att/data-license/att-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/att-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://att.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.att.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-07'
  detail: AT&T's public site provides no accessible OpenAPI/GraphQL/AsyncAPI spec; attempts to fetch common spec URLs returned either unrelated or non‑spec content.
  evidence:
  - status: 200
    url: https://www.att.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-05-02'
description: 'AT&T Inc. is a multinational telecommunications holding company providing wireless and wireline communications, broadband, and business networking to consumers and enterprises. Its developer surface spans four programs: the legacy AT&T Developer Program (SMS, MMS, in-app messaging, speech and OAuth), the MVNX APIs for mobile virtual network operators, the Alliance enterprise wireline APIs for service qualification and ordering, and the invite-only Network API Accelerator Program exposing GSMA CAMARA network APIs — SIM swap, device status, number verification, quality on demand, network insights and mobility threat detection.'
examples:
- key_count: 6
  name: AT&T Checksimswap Example
  slug: att-checksimswap-example
- key_count: 6
  name: AT&T Createqodsession Example
  slug: att-createqodsession-example
- key_count: 6
  name: AT&T Getdeviceconnectivitystatus Example
  slug: att-getdeviceconnectivitystatus-example
- key_count: 6
  name: AT&T Getdeviceroamingstatus Example
  slug: att-getdeviceroamingstatus-example
- key_count: 6
  name: AT&T Getdevicethreats Example
  slug: att-getdevicethreats-example
- key_count: 6
  name: AT&T Getnetworkmetrics Example
  slug: att-getnetworkmetrics-example
- key_count: 6
  name: AT&T Getqodsession Example
  slug: att-getqodsession-example
- key_count: 6
  name: AT&T Listqodsessions Example
  slug: att-listqodsessions-example
- key_count: 6
  name: AT&T Retrievesimswapdate Example
  slug: att-retrievesimswapdate-example
- key_count: 6
  name: AT&T Subscribetothreatalerts Example
  slug: att-subscribetothreatalerts-example
- key_count: 6
  name: AT&T Verifyphonenumber Example
  slug: att-verifyphonenumber-example
- key_count: 1
  name: Device Status Api Device Connectivity Request Example
  slug: device-status-api-device-connectivity-request-example
- key_count: 2
  name: Device Status Api Device Connectivity Status Example
  slug: device-status-api-device-connectivity-status-example
- key_count: 3
  name: Device Status Api Device Example
  slug: device-status-api-device-example
- key_count: 1
  name: Device Status Api Device Roaming Request Example
  slug: device-status-api-device-roaming-request-example
- key_count: 3
  name: Device Status Api Device Roaming Status Example
  slug: device-status-api-device-roaming-status-example
- key_count: 5
  name: Enterprise Apis Product Order Example
  slug: enterprise-apis-product-order-example
- key_count: 4
  name: Enterprise Apis Product Order Request Example
  slug: enterprise-apis-product-order-request-example
- key_count: 1
  name: Enterprise Apis Service Qualification Request Example
  slug: enterprise-apis-service-qualification-request-example
- key_count: 3
  name: Enterprise Apis Service Qualification Response Example
  slug: enterprise-apis-service-qualification-response-example
- key_count: 1
  name: In App Messaging Api Delta Response Example
  slug: in-app-messaging-api-delta-response-example
- key_count: 1
  name: In App Messaging Api Message Detail Example
  slug: in-app-messaging-api-message-detail-example
- key_count: 1
  name: In App Messaging Api Message Index Response Example
  slug: in-app-messaging-api-message-index-response-example
- key_count: 1
  name: In App Messaging Api Message List Response Example
  slug: in-app-messaging-api-message-list-response-example
- key_count: 8
  name: In App Messaging Api Message Summary Example
  slug: in-app-messaging-api-message-summary-example
- key_count: 1
  name: In App Messaging Api Send Message Request Example
  slug: in-app-messaging-api-send-message-request-example
- key_count: 2
  name: In App Messaging Api Send Message Response Example
  slug: in-app-messaging-api-send-message-response-example
- key_count: 1
  name: In App Messaging Api Update Message Request Example
  slug: in-app-messaging-api-update-message-request-example
- key_count: 1
  name: In App Messaging Api Update Message Response Example
  slug: in-app-messaging-api-update-message-response-example
- key_count: 1
  name: Mobility Threat Anomaly Detection Api Device Example
  slug: mobility-threat-anomaly-detection-api-device-example
- key_count: 4
  name: Mobility Threat Anomaly Detection Api Threat Assessment Example
  slug: mobility-threat-anomaly-detection-api-threat-assessment-example
- key_count: 1
  name: Mobility Threat Anomaly Detection Api Threat Assessment Request Example
  slug: mobility-threat-anomaly-detection-api-threat-assessment-request-example
- key_count: 4
  name: Mobility Threat Anomaly Detection Api Threat Indicator Example
  slug: mobility-threat-anomaly-detection-api-threat-indicator-example
- key_count: 4
  name: Mobility Threat Anomaly Detection Api Threat Subscription Example
  slug: mobility-threat-anomaly-detection-api-threat-subscription-example
- key_count: 4
  name: Mobility Threat Anomaly Detection Api Threat Subscription Request Example
  slug: mobility-threat-anomaly-detection-api-threat-subscription-request-example
- key_count: 2
  name: Mvnx Api Cancel Portability Order Example
  slug: mvnx-api-cancel-portability-order-example
- key_count: 4
  name: Mvnx Api Geographic Site Example
  slug: mvnx-api-geographic-site-example
- key_count: 3
  name: Mvnx Api Portability Order Cancellation Example
  slug: mvnx-api-portability-order-cancellation-example
- key_count: 1
  name: Mvnx Api Portability Order Create Example
  slug: mvnx-api-portability-order-create-example
- key_count: 4
  name: Mvnx Api Portability Order Example
  slug: mvnx-api-portability-order-example
- key_count: 1
  name: Mvnx Api Portability Order Update Example
  slug: mvnx-api-portability-order-update-example
- key_count: 4
  name: Mvnx Api Product Example
  slug: mvnx-api-product-example
- key_count: 2
  name: Mvnx Api Product Order Create Example
  slug: mvnx-api-product-order-create-example
- key_count: 4
  name: Mvnx Api Product Order Example
  slug: mvnx-api-product-order-example
- key_count: 5
  name: Mvnx Api Resource Example
  slug: mvnx-api-resource-example
- key_count: 1
  name: Mvnx Api Resource Reservation Create Example
  slug: mvnx-api-resource-reservation-create-example
- key_count: 4
  name: Mvnx Api Resource Reservation Example
  slug: mvnx-api-resource-reservation-example
- key_count: 1
  name: Mvnx Api Resource Reservation Update Example
  slug: mvnx-api-resource-reservation-update-example
- key_count: 1
  name: Mvnx Api Resource Update Example
  slug: mvnx-api-resource-update-example
- key_count: 4
  name: Mvnx Api Service Example
  slug: mvnx-api-service-example
- key_count: 3
  name: Mvnx Api Topup Balance Create Example
  slug: mvnx-api-topup-balance-create-example
- key_count: 3
  name: Mvnx Api Topup Balance Example
  slug: mvnx-api-topup-balance-example
- key_count: 2
  name: Network Insights Api Device Example
  slug: network-insights-api-device-example
- key_count: 6
  name: Network Insights Api Network Metrics Example
  slug: network-insights-api-network-metrics-example
- key_count: 1
  name: Network Insights Api Network Metrics Request Example
  slug: network-insights-api-network-metrics-request-example
- key_count: 1
  name: Number Verification Api Number Verification Request Example
  slug: number-verification-api-number-verification-request-example
- key_count: 1
  name: Number Verification Api Number Verification Response Example
  slug: number-verification-api-number-verification-response-example
- key_count: 5
  name: Quality On Demand Api Create Session Request Example
  slug: quality-on-demand-api-create-session-request-example
- key_count: 2
  name: Quality On Demand Api Device Example
  slug: quality-on-demand-api-device-example
- key_count: 7
  name: Quality On Demand Api Session Info Example
  slug: quality-on-demand-api-session-info-example
- key_count: 2
  name: Sim Swap Api Sim Swap Check Request Example
  slug: sim-swap-api-sim-swap-check-request-example
- key_count: 1
  name: Sim Swap Api Sim Swap Check Response Example
  slug: sim-swap-api-sim-swap-check-response-example
- key_count: 1
  name: Sim Swap Api Sim Swap Date Request Example
  slug: sim-swap-api-sim-swap-date-request-example
- key_count: 1
  name: Sim Swap Api Sim Swap Date Response Example
  slug: sim-swap-api-sim-swap-date-response-example
- key_count: 2
  name: Sms Api Delivery Info Example
  slug: sms-api-delivery-info-example
- key_count: 1
  name: Sms Api Delivery Info Response Example
  slug: sms-api-delivery-info-response-example
- key_count: 5
  name: Sms Api Inbound Sms Message Example
  slug: sms-api-inbound-sms-message-example
- key_count: 1
  name: Sms Api Inbound Sms Response Example
  slug: sms-api-inbound-sms-response-example
- key_count: 1
  name: Sms Api Send Sms Request Example
  slug: sms-api-send-sms-request-example
- key_count: 1
  name: Sms Api Send Sms Response Example
  slug: sms-api-send-sms-response-example
- key_count: 6
  name: Sms Api Token Request Example
  slug: sms-api-token-request-example
- key_count: 4
  name: Sms Api Token Response Example
  slug: sms-api-token-response-example
features:
- description: Implements GSMA CAMARA open-source standard APIs including SIM Swap, Device Status, Number Verification, and Quality on Demand for cross-carrier interoperability.
  name: CAMARA Industry-Standard APIs
- description: Invite-only early access program for developers to trial pre-release 5G network APIs and influence future network capability development.
  name: Network API Accelerator Program
- description: Exposes AT&T's 5G network intelligence including QoS on demand, network performance insights, and device connectivity status.
  name: 5G Network Capabilities
- description: Network-based fraud signals including SIM swap detection, number verification, and mobility threat detection to strengthen app security.
  name: Fraud Prevention Network Signals
finops:
- has_sources: true
  method: generated
  name: AT&T Finops
  primary_unit: ''
  service_category: Telecommunications
  slug: att-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/att.png
integrations:
- description: AT&T's partnership with Aduna provides standardized access to AT&T 5G Network APIs with cross-carrier interoperability for all three major U.S. carriers.
  name: Aduna Network API Platform
- description: Collaboration with Vonage to bring AT&T CAMARA network APIs to communications platform developers.
  name: Vonage (Ericsson)
- description: Member of GSMA's CAMARA open-source project defining standardized telco network APIs for cross-operator portability.
  name: GSMA CAMARA
- description: AT&T and Microsoft partnership for 5G and Azure-powered edge computing solutions for enterprise applications.
  name: Microsoft Azure
- description: Integration with Cisco enterprise networking and collaboration solutions through AT&T's business services.
  name: Cisco
- description: AT&T and IBM partnership for AI-powered network management and cloud services integration.
  name: IBM
- description: MVNX and enterprise APIs follow TM Forum Open API standards for telecom BSS/OSS interoperability.
  name: TM Forum Open APIs
- description: AT&T API Platform Adapters for IBM Worklight mobile development platform.
  name: IBM Worklight
- description: AT&T Toolkit for Salesforce enabling speech and messaging API integration in Salesforce apps.
  name: Salesforce Platform
- description: MVNX APIs align with TM Forum Open API standards including TMF 622, 637, 639, 640, 654, 674, 689, 702, 716, and 761.
  name: TM Forum APIs
json_schemas:
- name: CancelPortabilityOrder
  property_count: 2
  slug: att-cancel-portability-order
- name: CreateSessionRequest
  property_count: 5
  slug: att-create-session-request
- name: CreateSessionRequest
  property_count: 5
  slug: att-createsessionrequest
- name: DeliveryInfoResponse
  property_count: 1
  slug: att-delivery-info-response
- name: DeltaResponse
  property_count: 1
  slug: att-delta-response
- name: DeviceConnectivityRequest
  property_count: 1
  slug: att-device-connectivity-request
- name: DeviceConnectivityStatus
  property_count: 2
  slug: att-device-connectivity-status
- name: DeviceRoamingRequest
  property_count: 1
  slug: att-device-roaming-request
- name: DeviceRoamingStatus
  property_count: 3
  slug: att-device-roaming-status
- name: Device
  property_count: 3
  slug: att-device
- name: DeviceStatusRequest
  property_count: 1
  slug: att-device-status-request
- name: DeviceConnectivityRequest
  property_count: 1
  slug: att-deviceconnectivityrequest
- name: DeviceConnectivityStatus
  property_count: 2
  slug: att-deviceconnectivitystatus
- name: DeviceRoamingRequest
  property_count: 1
  slug: att-deviceroamingrequest
- name: DeviceRoamingStatus
  property_count: 3
  slug: att-deviceroamingstatus
- name: ErrorInfo
  property_count: 3
  slug: att-errorinfo
- name: GeographicSite
  property_count: 4
  slug: att-geographic-site
- name: InboundSmsResponse
  property_count: 1
  slug: att-inbound-sms-response
- name: JsonRpcRequest
  property_count: 4
  slug: att-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: att-json-rpc-response
- name: MessageDetail
  property_count: 1
  slug: att-message-detail
- name: MessageIndexResponse
  property_count: 1
  slug: att-message-index-response
- name: MessageListResponse
  property_count: 1
  slug: att-message-list-response
- name: NetworkMetricsRequest
  property_count: 1
  slug: att-network-metrics-request
- name: NetworkMetrics
  property_count: 6
  slug: att-network-metrics
- name: NetworkMetrics
  property_count: 6
  slug: att-networkmetrics
- name: NetworkMetricsRequest
  property_count: 1
  slug: att-networkmetricsrequest
- name: NumberVerificationRequest_2
  property_count: 1
  slug: att-number-verification-request-2
- name: NumberVerificationRequest
  property_count: 1
  slug: att-number-verification-request
- name: NumberVerificationResponse_2
  property_count: 1
  slug: att-number-verification-response-2
- name: NumberVerificationResponse
  property_count: 1
  slug: att-number-verification-response
- name: NumberVerificationRequest
  property_count: 1
  slug: att-numberverificationrequest
- name: NumberVerificationResponse
  property_count: 1
  slug: att-numberverificationresponse
- name: PortabilityOrderCancellation
  property_count: 3
  slug: att-portability-order-cancellation
- name: PortabilityOrderCreate
  property_count: 1
  slug: att-portability-order-create
- name: PortabilityOrder
  property_count: 4
  slug: att-portability-order
- name: PortabilityOrderUpdate
  property_count: 1
  slug: att-portability-order-update
- name: ProductOrderCreate
  property_count: 2
  slug: att-product-order-create
- name: ProductOrderRequest
  property_count: 4
  slug: att-product-order-request
- name: ProductOrder
  property_count: 4
  slug: att-product-order
- name: Product
  property_count: 4
  slug: att-product
- name: ResourceReservationCreate
  property_count: 1
  slug: att-resource-reservation-create
- name: ResourceReservation
  property_count: 4
  slug: att-resource-reservation
- name: ResourceReservationUpdate
  property_count: 1
  slug: att-resource-reservation-update
- name: Resource
  property_count: 5
  slug: att-resource
- name: ResourceUpdate
  property_count: 1
  slug: att-resource-update
- name: SendMessageRequest
  property_count: 1
  slug: att-send-message-request
- name: SendMessageResponse
  property_count: 2
  slug: att-send-message-response
- name: SendSmsRequest
  property_count: 1
  slug: att-send-sms-request
- name: SendSmsResponse
  property_count: 1
  slug: att-send-sms-response
- name: ServiceQualificationRequest
  property_count: 1
  slug: att-service-qualification-request
- name: ServiceQualificationResponse
  property_count: 3
  slug: att-service-qualification-response
- name: Service
  property_count: 4
  slug: att-service
- name: SessionInfo
  property_count: 7
  slug: att-session-info
- name: SessionInfo
  property_count: 7
  slug: att-sessioninfo
- name: SimSwapCheckRequest_2
  property_count: 2
  slug: att-sim-swap-check-request-2
- name: SimSwapCheckRequest
  property_count: 2
  slug: att-sim-swap-check-request
- name: SimSwapCheckResponse_2
  property_count: 1
  slug: att-sim-swap-check-response-2
- name: SimSwapDateRequest_2
  property_count: 1
  slug: att-sim-swap-date-request-2
- name: SimSwapDateRequest
  property_count: 1
  slug: att-sim-swap-date-request
- name: SimSwapDateResponse_2
  property_count: 1
  slug: att-sim-swap-date-response-2
- name: SimSwapCheckRequest
  property_count: 2
  slug: att-simswapcheckrequest
- name: SimSwapCheckResponse
  property_count: 1
  slug: att-simswapcheckresponse
- name: SimSwapDateRequest
  property_count: 1
  slug: att-simswapdaterequest
- name: SimSwapDateResponse
  property_count: 1
  slug: att-simswapdateresponse
- name: ThreatAssessment_2
  property_count: 4
  slug: att-threat-assessment-2
- name: ThreatAssessmentRequest
  property_count: 1
  slug: att-threat-assessment-request
- name: ThreatAssessment
  property_count: 3
  slug: att-threat-assessment
- name: ThreatSubscriptionRequest
  property_count: 4
  slug: att-threat-subscription-request
- name: ThreatSubscription
  property_count: 4
  slug: att-threat-subscription
- name: ThreatAssessment
  property_count: 4
  slug: att-threatassessment
- name: ThreatAssessmentRequest
  property_count: 1
  slug: att-threatassessmentrequest
- name: ThreatIndicator
  property_count: 4
  slug: att-threatindicator
- name: ThreatSubscription
  property_count: 4
  slug: att-threatsubscription
- name: ThreatSubscriptionRequest
  property_count: 4
  slug: att-threatsubscriptionrequest
- name: TokenRequest
  property_count: 6
  slug: att-token-request
- name: TokenResponse
  property_count: 5
  slug: att-token-response
- name: TopupBalanceCreate
  property_count: 3
  slug: att-topup-balance-create
- name: TopupBalance
  property_count: 3
  slug: att-topup-balance
- name: UpdateMessageRequest
  property_count: 1
  slug: att-update-message-request
- name: UpdateMessageResponse
  property_count: 1
  slug: att-update-message-response
- name: DeviceConnectivityRequest
  property_count: 1
  slug: device-status-api-device-connectivity-request
- name: DeviceConnectivityStatus
  property_count: 2
  slug: device-status-api-device-connectivity-status
- name: DeviceRoamingRequest
  property_count: 1
  slug: device-status-api-device-roaming-request
- name: DeviceRoamingStatus
  property_count: 3
  slug: device-status-api-device-roaming-status
- name: Device
  property_count: 3
  slug: device-status-api-device
- name: Product Order Request
  property_count: 4
  slug: enterprise-apis-product-order-request
- name: Product Order
  property_count: 5
  slug: enterprise-apis-product-order
- name: Service Qualification Request
  property_count: 1
  slug: enterprise-apis-service-qualification-request
- name: Service Qualification Response
  property_count: 3
  slug: enterprise-apis-service-qualification-response
- name: DeltaResponse
  property_count: 1
  slug: in-app-messaging-api-delta-response
- name: MessageDetail
  property_count: 1
  slug: in-app-messaging-api-message-detail
- name: MessageIndexResponse
  property_count: 1
  slug: in-app-messaging-api-message-index-response
- name: MessageListResponse
  property_count: 1
  slug: in-app-messaging-api-message-list-response
- name: MessageSummary
  property_count: 8
  slug: in-app-messaging-api-message-summary
- name: SendMessageRequest
  property_count: 1
  slug: in-app-messaging-api-send-message-request
- name: SendMessageResponse
  property_count: 2
  slug: in-app-messaging-api-send-message-response
- name: UpdateMessageRequest
  property_count: 1
  slug: in-app-messaging-api-update-message-request
- name: UpdateMessageResponse
  property_count: 1
  slug: in-app-messaging-api-update-message-response
- name: Device
  property_count: 1
  slug: mobility-threat-anomaly-detection-api-device
- name: ThreatAssessmentRequest
  property_count: 1
  slug: mobility-threat-anomaly-detection-api-threat-assessment-request
- name: ThreatAssessment
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-assessment
- name: ThreatIndicator
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-indicator
- name: ThreatSubscriptionRequest
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-subscription-request
- name: ThreatSubscription
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-subscription
- name: CancelPortabilityOrder
  property_count: 2
  slug: mvnx-api-cancel-portability-order
- name: GeographicSite
  property_count: 4
  slug: mvnx-api-geographic-site
- name: PortabilityOrderCancellation
  property_count: 3
  slug: mvnx-api-portability-order-cancellation
- name: PortabilityOrderCreate
  property_count: 1
  slug: mvnx-api-portability-order-create
- name: PortabilityOrder
  property_count: 4
  slug: mvnx-api-portability-order
- name: PortabilityOrderUpdate
  property_count: 1
  slug: mvnx-api-portability-order-update
- name: ProductOrderCreate
  property_count: 2
  slug: mvnx-api-product-order-create
- name: ProductOrder
  property_count: 4
  slug: mvnx-api-product-order
- name: Product
  property_count: 4
  slug: mvnx-api-product
- name: ResourceReservationCreate
  property_count: 1
  slug: mvnx-api-resource-reservation-create
- name: ResourceReservation
  property_count: 4
  slug: mvnx-api-resource-reservation
- name: ResourceReservationUpdate
  property_count: 1
  slug: mvnx-api-resource-reservation-update
- name: Resource
  property_count: 5
  slug: mvnx-api-resource
- name: ResourceUpdate
  property_count: 1
  slug: mvnx-api-resource-update
- name: Service
  property_count: 4
  slug: mvnx-api-service
- name: TopupBalanceCreate
  property_count: 3
  slug: mvnx-api-topup-balance-create
- name: TopupBalance
  property_count: 3
  slug: mvnx-api-topup-balance
- name: Device
  property_count: 2
  slug: network-insights-api-device
- name: NetworkMetricsRequest
  property_count: 1
  slug: network-insights-api-network-metrics-request
- name: NetworkMetrics
  property_count: 6
  slug: network-insights-api-network-metrics
- name: NumberVerificationRequest
  property_count: 1
  slug: number-verification-api-number-verification-request
- name: NumberVerificationResponse
  property_count: 1
  slug: number-verification-api-number-verification-response
- name: CreateSessionRequest
  property_count: 5
  slug: quality-on-demand-api-create-session-request
- name: Device
  property_count: 2
  slug: quality-on-demand-api-device
- name: SessionInfo
  property_count: 7
  slug: quality-on-demand-api-session-info
- name: SimSwapCheckRequest
  property_count: 2
  slug: sim-swap-api-sim-swap-check-request
- name: SimSwapCheckResponse
  property_count: 1
  slug: sim-swap-api-sim-swap-check-response
- name: SimSwapDateRequest
  property_count: 1
  slug: sim-swap-api-sim-swap-date-request
- name: SimSwapDateResponse
  property_count: 1
  slug: sim-swap-api-sim-swap-date-response
- name: DeliveryInfoResponse
  property_count: 1
  slug: sms-api-delivery-info-response
- name: DeliveryInfo
  property_count: 2
  slug: sms-api-delivery-info
- name: InboundSmsMessage
  property_count: 5
  slug: sms-api-inbound-sms-message
- name: InboundSmsResponse
  property_count: 1
  slug: sms-api-inbound-sms-response
- name: SendSmsRequest
  property_count: 1
  slug: sms-api-send-sms-request
- name: SendSmsResponse
  property_count: 1
  slug: sms-api-send-sms-response
- name: TokenRequest
  property_count: 6
  slug: sms-api-token-request
- name: TokenResponse
  property_count: 4
  slug: sms-api-token-response
json_structures:
- name: AT&T Structure
  property_count: 0
  slug: att-structure
- name: Device Status Api Device Connectivity Request Structure
  property_count: 1
  slug: device-status-api-device-connectivity-request-structure
- name: Device Status Api Device Connectivity Status Structure
  property_count: 2
  slug: device-status-api-device-connectivity-status-structure
- name: Device Status Api Device Roaming Request Structure
  property_count: 1
  slug: device-status-api-device-roaming-request-structure
- name: Device Status Api Device Roaming Status Structure
  property_count: 3
  slug: device-status-api-device-roaming-status-structure
- name: Device Status Api Device Structure
  property_count: 3
  slug: device-status-api-device-structure
- name: Enterprise Apis Product Order Request Structure
  property_count: 4
  slug: enterprise-apis-product-order-request-structure
- name: Enterprise Apis Product Order Structure
  property_count: 5
  slug: enterprise-apis-product-order-structure
- name: Enterprise Apis Service Qualification Request Structure
  property_count: 1
  slug: enterprise-apis-service-qualification-request-structure
- name: Enterprise Apis Service Qualification Response Structure
  property_count: 3
  slug: enterprise-apis-service-qualification-response-structure
- name: In App Messaging Api Delta Response Structure
  property_count: 1
  slug: in-app-messaging-api-delta-response-structure
- name: In App Messaging Api Message Detail Structure
  property_count: 1
  slug: in-app-messaging-api-message-detail-structure
- name: In App Messaging Api Message Index Response Structure
  property_count: 1
  slug: in-app-messaging-api-message-index-response-structure
- name: In App Messaging Api Message List Response Structure
  property_count: 1
  slug: in-app-messaging-api-message-list-response-structure
- name: In App Messaging Api Message Summary Structure
  property_count: 8
  slug: in-app-messaging-api-message-summary-structure
- name: In App Messaging Api Send Message Request Structure
  property_count: 1
  slug: in-app-messaging-api-send-message-request-structure
- name: In App Messaging Api Send Message Response Structure
  property_count: 2
  slug: in-app-messaging-api-send-message-response-structure
- name: In App Messaging Api Update Message Request Structure
  property_count: 1
  slug: in-app-messaging-api-update-message-request-structure
- name: In App Messaging Api Update Message Response Structure
  property_count: 1
  slug: in-app-messaging-api-update-message-response-structure
- name: Mobility Threat Anomaly Detection Api Device Structure
  property_count: 1
  slug: mobility-threat-anomaly-detection-api-device-structure
- name: Mobility Threat Anomaly Detection Api Threat Assessment Request Structure
  property_count: 1
  slug: mobility-threat-anomaly-detection-api-threat-assessment-request-structure
- name: Mobility Threat Anomaly Detection Api Threat Assessment Structure
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-assessment-structure
- name: Mobility Threat Anomaly Detection Api Threat Indicator Structure
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-indicator-structure
- name: Mobility Threat Anomaly Detection Api Threat Subscription Request Structure
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-subscription-request-structure
- name: Mobility Threat Anomaly Detection Api Threat Subscription Structure
  property_count: 4
  slug: mobility-threat-anomaly-detection-api-threat-subscription-structure
- name: Mvnx Api Cancel Portability Order Structure
  property_count: 2
  slug: mvnx-api-cancel-portability-order-structure
- name: Mvnx Api Geographic Site Structure
  property_count: 4
  slug: mvnx-api-geographic-site-structure
- name: Mvnx Api Portability Order Cancellation Structure
  property_count: 3
  slug: mvnx-api-portability-order-cancellation-structure
- name: Mvnx Api Portability Order Create Structure
  property_count: 1
  slug: mvnx-api-portability-order-create-structure
- name: Mvnx Api Portability Order Structure
  property_count: 4
  slug: mvnx-api-portability-order-structure
- name: Mvnx Api Portability Order Update Structure
  property_count: 1
  slug: mvnx-api-portability-order-update-structure
- name: Mvnx Api Product Order Create Structure
  property_count: 2
  slug: mvnx-api-product-order-create-structure
- name: Mvnx Api Product Order Structure
  property_count: 4
  slug: mvnx-api-product-order-structure
- name: Mvnx Api Product Structure
  property_count: 4
  slug: mvnx-api-product-structure
- name: Mvnx Api Resource Reservation Create Structure
  property_count: 1
  slug: mvnx-api-resource-reservation-create-structure
- name: Mvnx Api Resource Reservation Structure
  property_count: 4
  slug: mvnx-api-resource-reservation-structure
- name: Mvnx Api Resource Reservation Update Structure
  property_count: 1
  slug: mvnx-api-resource-reservation-update-structure
- name: Mvnx Api Resource Structure
  property_count: 5
  slug: mvnx-api-resource-structure
- name: Mvnx Api Resource Update Structure
  property_count: 1
  slug: mvnx-api-resource-update-structure
- name: Mvnx Api Service Structure
  property_count: 4
  slug: mvnx-api-service-structure
- name: Mvnx Api Topup Balance Create Structure
  property_count: 3
  slug: mvnx-api-topup-balance-create-structure
- name: Mvnx Api Topup Balance Structure
  property_count: 3
  slug: mvnx-api-topup-balance-structure
- name: Network Insights Api Device Structure
  property_count: 2
  slug: network-insights-api-device-structure
- name: Network Insights Api Network Metrics Request Structure
  property_count: 1
  slug: network-insights-api-network-metrics-request-structure
- name: Network Insights Api Network Metrics Structure
  property_count: 6
  slug: network-insights-api-network-metrics-structure
- name: Number Verification Api Number Verification Request Structure
  property_count: 1
  slug: number-verification-api-number-verification-request-structure
- name: Number Verification Api Number Verification Response Structure
  property_count: 1
  slug: number-verification-api-number-verification-response-structure
- name: Quality On Demand Api Create Session Request Structure
  property_count: 5
  slug: quality-on-demand-api-create-session-request-structure
- name: Quality On Demand Api Device Structure
  property_count: 2
  slug: quality-on-demand-api-device-structure
- name: Quality On Demand Api Session Info Structure
  property_count: 7
  slug: quality-on-demand-api-session-info-structure
- name: Sim Swap Api Sim Swap Check Request Structure
  property_count: 2
  slug: sim-swap-api-sim-swap-check-request-structure
- name: Sim Swap Api Sim Swap Check Response Structure
  property_count: 1
  slug: sim-swap-api-sim-swap-check-response-structure
- name: Sim Swap Api Sim Swap Date Request Structure
  property_count: 1
  slug: sim-swap-api-sim-swap-date-request-structure
- name: Sim Swap Api Sim Swap Date Response Structure
  property_count: 1
  slug: sim-swap-api-sim-swap-date-response-structure
- name: Sms Api Delivery Info Response Structure
  property_count: 1
  slug: sms-api-delivery-info-response-structure
- name: Sms Api Delivery Info Structure
  property_count: 2
  slug: sms-api-delivery-info-structure
- name: Sms Api Inbound Sms Message Structure
  property_count: 5
  slug: sms-api-inbound-sms-message-structure
- name: Sms Api Inbound Sms Response Structure
  property_count: 1
  slug: sms-api-inbound-sms-response-structure
- name: Sms Api Send Sms Request Structure
  property_count: 1
  slug: sms-api-send-sms-request-structure
- name: Sms Api Send Sms Response Structure
  property_count: 1
  slug: sms-api-send-sms-response-structure
- name: Sms Api Token Request Structure
  property_count: 6
  slug: sms-api-token-request-structure
- name: Sms Api Token Response Structure
  property_count: 4
  slug: sms-api-token-response-structure
jsonld:
- class_count: 74
  name: Att Context
  property_count: 109
  slug: att-context
- class_count: 5
  name: Att Device Status Api Context
  property_count: 11
  slug: att-device-status-api-context
- class_count: 9
  name: Att In App Messaging Api Context
  property_count: 28
  slug: att-in-app-messaging-api-context
- class_count: 7
  name: Att Mobility Threat Anomaly Detection Api Context
  property_count: 14
  slug: att-mobility-threat-anomaly-detection-api-context
- class_count: 18
  name: Att Mvnx Api Context
  property_count: 30
  slug: att-mvnx-api-context
- class_count: 3
  name: Att Network Insights Api Context
  property_count: 10
  slug: att-network-insights-api-context
- class_count: 2
  name: Att Number Verification Api Context
  property_count: 2
  slug: att-number-verification-api-context
- class_count: 3
  name: Att Quality On Demand Api Context
  property_count: 13
  slug: att-quality-on-demand-api-context
- class_count: 4
  name: Att Sim Swap Api Context
  property_count: 4
  slug: att-sim-swap-api-context
- class_count: 8
  name: Att Sms Api Context
  property_count: 27
  slug: att-sms-api-context
- class_count: 0
  name: Enterprise Apis Context
  property_count: 1
  slug: enterprise-apis-context
layout: provider
modified: '2026-07-25'
name: AT&T
nav: Providers
network: true
overview: 'AT&T publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Balance Management API, Device Management API, Geographic Sites API, and 28 more. Tagged areas include 5G, Broadband, CAMARA, Connectivity, and Device Status.


  The AT&T catalog on APIs.io includes 11 JSON-LD contexts and 3 Spectral governance rulesets.


  AT&T''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, FAQ, signup flow, and 55 more developer resources.'
plans:
- name: AT&T Plans Pricing
  plan_count: 2
  slug: att-plans-pricing
press:
- date: ''
  title: Enhancing Network Optimization and Planning with AI
  url: https://about.att.com/blogs/2025/geo-modeler.html
- date: ''
  title: 'AI for small business: How to get started'
  url: https://www.business.att.com/learn/articles/ai-for-small-business-how-to-get-started.html
- date: ''
  title: AT&T Transformed into an AI Company with H2O.ai
  url: https://h2o.ai/case-studies/att-transformed-into-an-ai-company-with-h2o-ai/
- date: ''
  title: AT&T and H2O.ai Launch Co-Developed Artificial ...
  url: https://www.prnewswire.com/news-releases/att-and-h2oai-launch-co-developed-artificial-intelligence-feature-store-with-industry-first-capabilities-301410998.html
- date: ''
  title: AT&T Tests New AI Digital Receptionist
  url: https://about.att.com/blogs/2025/ai-digital-receptionist.html
random_paper: 9
rate_limits:
- limit_count: 2
  name: AT&T Rate Limits
  slug: att-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 4
  extends: []
  name: AT&T — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: att-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AT&T API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 17
  slug: att-rules
- authorship: unmarked
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AT&T API Rules
  rule_count: 43
  severity_counts:
    error: 16
    hint: 0
    info: 4
    warn: 23
  slug: att-spectral-rules
scopes:
- name: AT&T Scopes
  scope_count: 10
  slug: att-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.61
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 46.2
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 24
      marker_coverage: 69.4
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AT&T Authentication
  slug: att-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: AT&T Domain Security
  slug: att-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: att-inbox-management
  slug: att-inbox-management
  url: https://artifacts.apis.io/att/skills/att-inbox-management.md
- name: att-send-and-retrieve-message
  slug: att-send-and-retrieve-message
  url: https://artifacts.apis.io/att/skills/att-send-and-retrieve-message.md
- name: att-sms-send-and-track
  slug: att-sms-send-and-track
  url: https://artifacts.apis.io/att/skills/att-sms-send-and-track.md
slug: att
solutions:
- description: Comprehensive connectivity, cloud, cybersecurity, and collaboration solutions for small, medium, and enterprise businesses.
  name: AT&T Business
- description: Dedicated broadband network for America's first responders including priority access, preemption, and dedicated coverage expansion.
  name: FirstNet
- description: Network services for carriers, MVNOs, and resellers including voice, data, and roaming services on AT&T's infrastructure.
  name: AT&T Wholesale
tags:
- 5G
- Broadband
- CAMARA
- Connectivity
- Device Status
- Edge Computing
- Enterprise
- Fortune 100
- Messaging
- Mobile
- Networks
- Network APIs
- SIM Swap
- Speech
- Telecommunications
- Wireless
- Wireline
use_cases:
- description: Detect recent SIM card changes to prevent account takeover attacks and strengthen multi-factor authentication flows.
  name: SIM Swap Fraud Prevention
- description: Verify device phone numbers silently via the network without OTP codes, reducing authentication friction in mobile apps.
  name: Frictionless Mobile Authentication
- description: Request guaranteed bandwidth or low latency for real-time applications like video conferencing, AR/VR, and industrial IoT.
  name: 5G Quality of Service Optimization
- description: Monitor device connectivity and roaming status to trigger location-aware application behaviors.
  name: Device Connectivity Monitoring
- description: Leverage AT&T network ML-based threat signals to detect anomalous device behavior and security incidents.
  name: Threat Detection and Security
- description: Automate wireline service ordering, qualification, and provisioning for enterprise customers through API integration.
  name: Enterprise Digital Transformation
- description: Use AT&T network signals for frictionless authentication and fraud prevention in consumer and business mobile applications.
  name: Mobile App Authentication
- description: Connect and manage IoT devices using AT&T's 5G and LTE networks with quality of service guarantees for mission-critical applications.
  name: IoT and Edge Computing
- description: Launch and operate mobile virtual network services on AT&T's infrastructure using TM Forum-standard management APIs.
  name: MVNO Launch and Operations
- description: Integrate AT&T voice and messaging APIs into business workflows for employee and customer communication automation.
  name: Workforce Communication
- description: Send security verification codes, appointment reminders, promotional offers, and customer feedback requests via SMS short code.
  name: SMS Alerts and Notifications
- description: Embed MMS and SMS messaging directly into mobile applications with full inbox management capabilities.
  name: In-App Messaging Integration
- description: Launch and operate MVNO services using AT&T's network with automated subscriber onboarding, porting, and lifecycle management.
  name: Mobile Virtual Network Operations
- description: Automate service qualification, quoting, and order submission for enterprise connectivity services.
  name: Enterprise Wireline Ordering
website: https://www.att.com/
---
