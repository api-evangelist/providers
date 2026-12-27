---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: CAMARA Project Agentic Access
  operation_count: 37
  slug: camara-project-agentic-access
  summary_line: 37 operations · 21 acting · 1 human-in-the-loop
api_count: 24
apis:
- baseURL_template: '{apiRoot}/call-forwarding-signal/vwip'
  baseurl_source: spec_template
  description: Provides information on Call Forwarding settings for the provided phone number (PhoneNumber).
  name: CAMARA Project Call Forwarding information retrieval API
  slug: camara-project-call-forwarding-information-retrieval-api
- baseURL_template: '{apiRoot}/device-swap/vwip'
  baseurl_source: spec_template
  description: Validate if the SIM of the end-user has been installed in a different device during a past period
  name: CAMARA Project Check Device Swap API
  slug: camara-project-check-device-swap-api
- baseURL_template: '{apiRoot}/simple-edge-discovery/vwip'
  baseurl_source: spec_template
  description: Find the closest Edge Cloud Zone to the user device.
  name: CAMARA Project Discovery API
  slug: camara-project-discovery-api
- baseURL_template: '{apiRoot}/kyc-fill-in/v0.3'
  baseurl_source: spec_template
  description: Operations to provide information related to a customer identity stored the account data bound to the customer's phone number.
  name: CAMARA Project Fill-in API
  slug: camara-project-fill-in-api
- baseURL_template: '{apiRoot}/geofencing-subscriptions/vwip'
  baseurl_source: spec_template
  description: Operations to manage event subscriptions on geofencing events for leaving and entering an area.
  name: CAMARA Project Geofencing subscriptions API
  slug: camara-project-geofencing-subscriptions-api
- baseURL_template: '{apiRoot}/home-devices-qod/v0.4'
  baseurl_source: spec_template
  description: QoD control operations for home devices
  name: CAMARA Project Home Devices QoD API
  slug: camara-project-home-devices-qod-api
- baseURL_template: '{apiRoot}/location-retrieval/vwip'
  baseurl_source: spec_template
  description: Retrieve the location of a device
  name: CAMARA Project Location retrieval API
  slug: camara-project-location-retrieval-api
- baseURL_template: '{apiRoot}/kyc-match/v0.3'
  baseurl_source: spec_template
  description: Operations to match a customer identity against the account data bound to their phone number.
  name: CAMARA Project Match API
  slug: camara-project-match-api
- baseURL_template: '{apiRoot}/connectivity-insights/vwip'
  baseurl_source: spec_template
  description: Read the network's level of confidence that it can meet the quality thresholds for a given application profile and end user device.
  name: CAMARA Project Network Quality API
  slug: camara-project-network-quality-api
- baseURL_template: '{apiRoot}/carrier-billing/vwip'
  baseurl_source: spec_template
  description: Operations to manage One Step Payment procedure
  name: CAMARA Project One Step Payment API
  slug: camara-project-one-step-payment-api
- baseURL_template: '{apiRoot}/one-time-password-sms/vwip'
  baseurl_source: spec_template
  description: API operations to manage OTP codes
  name: CAMARA Project OTP Management API
  slug: camara-project-otp-management-api
- baseURL_template: '{apiRoot}/carrier-billing/vwip'
  baseurl_source: spec_template
  description: Operations to obtain information about payments
  name: CAMARA Project Payment API
  slug: camara-project-payment-api
- baseURL_template: '{apiRoot}/number-verification/vwip'
  baseurl_source: spec_template
  description: API operation to return the phone number associated to the access token.
  name: CAMARA Project Phone number share API
  slug: camara-project-phone-number-share-api
- baseURL_template: '{apiRoot}/number-verification/vwip'
  baseurl_source: spec_template
  description: API operation to verify a phone number received as input. It can be received either in plain text or hashed format.
  name: CAMARA Project Phone number verify API
  slug: camara-project-phone-number-verify-api
- baseURL_template: '{apiRoot}/qos-provisioning/vwip'
  baseurl_source: spec_template
  description: Manage the permanent assignment of a QoS profile to a device
  name: CAMARA Project QoS Assignment API
  slug: camara-project-qos-assignment-api
- baseURL_template: '{apiRoot}/qos-profiles/vwip'
  baseurl_source: spec_template
  description: Manage QoS Profiles
  name: CAMARA Project QoS Profiles API
  slug: camara-project-qos-profiles-api
- baseURL_template: '{apiRoot}/quality-on-demand/vwip'
  baseurl_source: spec_template
  description: Manage QoS sessions
  name: CAMARA Project QoS Sessions API
  slug: camara-project-qos-sessions-api
- baseURL_template: '{apiRoot}/device-swap/vwip'
  baseurl_source: spec_template
  description: Receive the last date in which the device of the end-user was swapped
  name: CAMARA Project Retrieve Device Swap Date API
  slug: camara-project-retrieve-device-swap-date-api
- baseURL_template: '{apiRoot}/{basePath}'
  baseurl_source: spec_template
  description: The Send SMS API from CAMARA Project — 1 operation(s) for send sms.
  name: CAMARA Project Send SMS API
  slug: camara-project-send-sms-api
- baseURL_template: '{apiRoot}/carrier-billing/vwip'
  baseurl_source: spec_template
  description: Operations to manage Two Step Payment procedure
  name: CAMARA Project Two Step Payment API
  slug: camara-project-two-step-payment-api
- baseURL_template: '{apiRoot}/call-forwarding-signal/vwip'
  baseurl_source: spec_template
  description: Provides information on Unconditional Call Forwarding settings for the provided phone number (PhoneNumber)
  name: CAMARA Project Unconditional Call Forwarding information retrieval API
  slug: camara-project-unconditional-call-forwarding-information-retrieval-api
artifact_total: 142
asyncapis:
- description: ''
  name: Camara Project Webhooks
  slug: camara-project-webhooks
collections:
- collection_type: open
  name: Call Forwarding Signal
  slug: open-call-forwarding-signal
- collection_type: open
  name: Call Forwarding Signal Age Verification API
  slug: open-camara-project-age-verification-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Call Forwarding information retrieval API
  slug: open-camara-project-call-forwarding-information-retrieval-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Check Device Swap API
  slug: open-camara-project-check-device-swap-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Check SIM swap API
  slug: open-camara-project-check-sim-swap-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Connected Network Type API
  slug: open-camara-project-connected-network-type-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Device reachability status API
  slug: open-camara-project-device-reachability-status-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Discovery API
  slug: open-camara-project-discovery-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Fill-in API
  slug: open-camara-project-fill-in-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Geofencing subscriptions API
  slug: open-camara-project-geofencing-subscriptions-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Home Devices QoD API
  slug: open-camara-project-home-devices-qod-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Location retrieval API
  slug: open-camara-project-location-retrieval-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Location verification API
  slug: open-camara-project-location-verification-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Match API
  slug: open-camara-project-match-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Network Quality API
  slug: open-camara-project-network-quality-api
- collection_type: open
  name: Call Forwarding Signal Age Verification One Step Payment API
  slug: open-camara-project-one-step-payment-api
- collection_type: open
  name: Call Forwarding Signal Age Verification OTP Management API
  slug: open-camara-project-otp-management-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Payment API
  slug: open-camara-project-payment-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Phone number share API
  slug: open-camara-project-phone-number-share-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Phone number verify API
  slug: open-camara-project-phone-number-verify-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Population Density Data API
  slug: open-camara-project-population-density-data-api
- collection_type: open
  name: Call Forwarding Signal Age Verification QoS Assignment API
  slug: open-camara-project-qos-assignment-api
- collection_type: open
  name: Call Forwarding Signal Age Verification QoS Profiles API
  slug: open-camara-project-qos-profiles-api
- collection_type: open
  name: Call Forwarding Signal Age Verification QoS Sessions API
  slug: open-camara-project-qos-sessions-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Retrieve Device Swap Date API
  slug: open-camara-project-retrieve-device-swap-date-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Retrieve SIM swap date API
  slug: open-camara-project-retrieve-sim-swap-date-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Roaming status retrieval API
  slug: open-camara-project-roaming-status-retrieval-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Send SMS API
  slug: open-camara-project-send-sms-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Sim Swap Subscription API
  slug: open-camara-project-sim-swap-subscription-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Two Step Payment API
  slug: open-camara-project-two-step-payment-api
- collection_type: open
  name: Call Forwarding Signal Age Verification Unconditional Call Forwarding information retrieval API
  slug: open-camara-project-unconditional-call-forwarding-information-retrieval-api
- collection_type: open
  name: Carrier Billing
  slug: open-carrier-billing
- collection_type: open
  name: Connectivity Insights
  slug: open-connectivity-insights
- collection_type: open
  name: Device Geofencing Subscriptions
  slug: open-device-location-geofencing
- collection_type: open
  name: Device Location Retrieval
  slug: open-device-location-retrieval
- collection_type: open
  name: Device Location Verification
  slug: open-device-location-verification
- collection_type: open
  name: Connected Network Type
  slug: open-device-status-connected-network-type
- collection_type: open
  name: Device Reachability Status
  slug: open-device-status-reachability
- collection_type: open
  name: Device Roaming Status
  slug: open-device-status-roaming
- collection_type: open
  name: Device Swap
  slug: open-device-swap
- collection_type: open
  name: Home Devices QoD
  slug: open-home-devices-qod
- collection_type: open
  name: Know Your Customer Age Verification
  slug: open-kyc-age-verification
- collection_type: open
  name: Know Your Customer Fill-in
  slug: open-kyc-fill-in
- collection_type: open
  name: Know Your Customer Match
  slug: open-kyc-match
- collection_type: open
  name: Number Verification
  slug: open-number-verification
- collection_type: open
  name: One Time Password SMS
  slug: open-one-time-password-sms
- collection_type: open
  name: Population Density Data
  slug: open-population-density-data
- collection_type: open
  name: QoS Profiles
  slug: open-qos-profiles
- collection_type: open
  name: QoS Provisioning
  slug: open-qos-provisioning
- collection_type: open
  name: Quality-On-Demand
  slug: open-quality-on-demand
- collection_type: open
  name: Sim Swap Subscriptions
  slug: open-sim-swap-subscriptions
- collection_type: open
  name: SIM Swap
  slug: open-sim-swap
- collection_type: open
  name: Simple Edge Discovery
  slug: open-simple-edge-discovery
- collection_type: open
  name: SMS API
  slug: open-sms
common:
- group: company
  title: ''
  type: Newsroom
  url: https://camaraproject.org/category/news/
- group: design
  href: https://artifacts.apis.io/camara-project/rules/camara-project-tooling-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/camara-project-tooling-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/camara-project/rules/camara-project-rules.yml
  title: ''
  type: Spectral
  url: rules/camara-project-rules.yml
- group: design
  href: https://artifacts.apis.io/camara-project/json-ld/camara-project-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/camara-project-context.jsonld
- group: design
  href: https://artifacts.apis.io/camara-project/vocabulary/camara-project-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/camara-project-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/camara-project/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/camara-project/asyncapi/camara-project-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/camara-project-webhooks.yml
- group: design
  href: https://artifacts.apis.io/camara-project/data-model/camara-project-data-model.yml
  title: ''
  type: DataModel
  url: data-model/camara-project-data-model.yml
- group: design
  href: https://artifacts.apis.io/camara-project/errors/camara-project-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/camara-project-problem-types.yml
- group: design
  href: https://artifacts.apis.io/camara-project/conformance/camara-project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/camara-project-conformance.yml
- group: agent
  href: https://artifacts.apis.io/camara-project/llms/camara-project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/camara-project-llms.txt
- group: auth
  href: https://artifacts.apis.io/camara-project/well-known/camara-project-lf-camaraproject-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/camara-project-lf-camaraproject-security.txt
- group: auth
  href: https://artifacts.apis.io/camara-project/well-known/camara-project-api-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/camara-project-api-atlassian-net-security.txt
- group: agent
  href: https://artifacts.apis.io/camara-project/well-known/camara-project-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/camara-project-well-known.yml
- group: other
  href: https://artifacts.apis.io/camara-project/hosts/camara-project-hosts.yml
  title: ''
  type: Hosts
  url: hosts/camara-project-hosts.yml
- group: other
  href: https://artifacts.apis.io/camara-project/vendors/camara-project-vendors.yml
  title: ''
  type: Vendors
  url: vendors/camara-project-vendors.yml
- group: other
  href: https://artifacts.apis.io/camara-project/capabilities/camara-project-capability-edges.yml
  title: CAMARA Project Business Capability Map
  type: CapabilityMap
  url: capabilities/camara-project-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/camara-project/agentic-access/camara-project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/camara-project-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/camara-project/security/camara-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camara-project-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/camara-project/authentication/camara-project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camara-project-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://camaraproject.org
- group: company
  title: ''
  type: AboutUs
  url: https://camaraproject.org/about-camara/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/camaraproject
- group: docs
  title: Governance
  type: Documentation
  url: https://github.com/camaraproject/Governance
- group: docs
  title: Project Charter
  type: Documentation
  url: https://github.com/camaraproject/Governance/blob/main/ProjectCharter.md
- group: docs
  title: Commonalities (API Design Guidelines)
  type: Documentation
  url: https://github.com/camaraproject/Commonalities
- group: docs
  title: Identity And Consent Management
  type: Documentation
  url: https://github.com/camaraproject/IdentityAndConsentManagement
- group: docs
  title: Release Management
  type: Documentation
  url: https://github.com/camaraproject/ReleaseManagement
- group: docs
  title: API Backlog
  type: Documentation
  url: https://github.com/camaraproject/APIBacklog
- group: docs
  title: CAMARA Wiki
  type: Documentation
  url: https://wiki.camaraproject.org/
- group: docs
  title: API Swagger UI
  type: Documentation
  url: https://camaraproject.github.io/
- group: operate
  title: ''
  type: Contact
  url: https://camaraproject.org/contact/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/camaraproject/Governance/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/camaraproject/Governance/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache 2.0 License
  type: License
  url: https://github.com/camaraproject/Governance/blob/main/documentation/LICENSE.APACHE2.0
- group: operate
  title: CAMARA Mailing Lists
  type: Forums
  url: https://lists.camaraproject.org/g/all
- group: company
  title: ''
  type: Blog
  url: https://camaraproject.org/news-and-events/
- group: other
  title: ''
  type: Events
  url: https://camaraproject.org/events/
- group: operate
  title: Linux Foundation Announcement
  type: PressRelease
  url: https://www.linuxfoundation.org/press/announcing-camara-the-telco-global-api-alliance
- group: company
  title: GSMA Open Gateway
  type: Partner
  url: https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/02/Open-Gateway-Joint-Statement.pdf
- group: company
  title: ''
  type: Website
  url: https://camaraproject.org
- group: docs
  title: ''
  type: Specification
  url: https://github.com/camaraproject
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/camaraproject
- group: other
  title: ''
  type: Charter
  url: https://github.com/camaraproject/Governance/blob/main/ProjectCharter.md
- group: other
  title: ''
  type: Governance
  url: https://github.com/camaraproject/Governance/blob/main/ProjectStructureAndRoles.md
- group: other
  title: ''
  type: Contributing
  url: https://github.com/camaraproject/Governance/blob/main/CONTRIBUTING.md
- group: other
  title: ''
  type: CLA
  url: https://github.com/camaraproject/EasyCLA
- group: other
  title: ''
  type: Participants
  url: https://github.com/camaraproject/Governance/blob/main/PARTICIPANTS.MD
- group: other
  title: ''
  type: Maintainers
  url: https://github.com/camaraproject/Governance/blob/main/MAINTAINERS.MD
- group: other
  title: ''
  type: MeetingMinutes
  url: https://github.com/camaraproject/Governance/tree/main/documentation/MeetingMinutes
- group: operate
  title: ''
  type: ReleaseProcess
  url: https://camaraproject.org/release-management-process/
- group: other
  title: ''
  type: Backlog
  url: https://github.com/camaraproject/APIBacklog
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/camaraproject/APIBacklog
- group: other
  title: ''
  type: Membership
  url: https://camaraproject.org/join/
- group: other
  title: ''
  type: Wiki
  url: https://lf-camaraproject.atlassian.net/wiki/
- group: other
  title: ''
  type: Landscape
  url: https://github.com/camaraproject/camara-landscape
- group: other
  title: ''
  type: Calendar
  url: https://camaraproject.org/all-hands-calls/
- group: auth
  title: ''
  type: Scope
  url: https://camaraproject.org/scope/
- group: other
  title: ''
  type: History
  url: https://camaraproject.org/history/
- group: docs
  title: Swagger UI for CAMARA API definitions
  type: ReferenceImplementation
  url: https://github.com/camaraproject/camaraproject.github.io
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/camaraproject/tooling/blob/42da93798be5435257402eb4b0c35f9bcf7da2f8/linting/config/.spectral.yaml
created: '2026-05-25T00:00:00.000Z'
description: CAMARA is the Telco Global API Alliance — an open-source project hosted by the Linux Foundation that defines, builds, and tests a unified set of network APIs across the world's mobile operators. Working alongside the GSMA Open Gateway commercialization initiative, CAMARA produces operator-neutral OpenAPI 3.0 specifications for 60+ telco network capabilities including Number Verification, SIM Swap, Device Location, Quality on Demand, KYC, Carrier Billing, Edge Discovery, Device Status, SMS, and more — all published under Apache 2.0. The project is organized into Sandbox, Incubating, and Graduated sub-projects with cross-cutting Commonalities, Identity and Consent Management, and Release Management working groups. Major contributors include Deutsche Telekom, Orange, Telefonica, Vodafone, T-Mobile, Verizon, AT&T, KDDI, SK Telecom, China Mobile, and dozens of other operators and vendors.
features:
- 'Host: Linux Foundation (LF Directed Fund)'
- 'Founded: 2021, launched at MWC 2022'
- 'GitHub repositories: 93'
- 'API lifecycle: Sandbox 57 / Incubating 15 / Graduated 0'
- 'API categories published: 8 covering 64 APIs'
- 'Working groups: API Backlog, Commonalities, Identity and Consent Management, Marketing, Release Management'
- 'Named participants: 1369'
- 'Participating organizations: 487'
- 'Organizations already in the API Evangelist network: 130'
- 'Governance bodies: Governing Board, Technical Steering Committee, End User Council'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/camara-project.png
json_schemas:
- name: AssignmentInfo
  property_count: 8
  slug: camara-project-assignment-info
- name: BodyAmountReservationTransactionForReserveInput
  property_count: 3
  slug: camara-project-body-amount-reservation-transaction-for-reserve-input
- name: BodyAmountReservationTransactionForReserve
  property_count: 6
  slug: camara-project-body-amount-reservation-transaction-for-reserve
- name: CallForwardingSignal
  property_count: 0
  slug: camara-project-call-forwarding-signal
- name: CheckDeviceSwapInfo
  property_count: 1
  slug: camara-project-check-device-swap-info
- name: CreateAssignment
  property_count: 4
  slug: camara-project-create-assignment
- name: CreateCallForwardingSignal
  property_count: 1
  slug: camara-project-create-call-forwarding-signal
- name: CreateCheckDeviceSwap
  property_count: 2
  slug: camara-project-create-check-device-swap
- name: CreateDeviceSwapDate
  property_count: 1
  slug: camara-project-create-device-swap-date
- name: CreatePayment
  property_count: 3
  slug: camara-project-create-payment
- name: CreateSession
  property_count: 8
  slug: camara-project-create-session
- name: DeviceResponseBody
  property_count: 1
  slug: camara-project-device-response-body
- name: DeviceSwapInfo
  property_count: 2
  slug: camara-project-device-swap-info
- name: ExtendSessionDuration
  property_count: 1
  slug: camara-project-extend-session-duration
- name: KYC_FillinRequest
  property_count: 1
  slug: camara-project-kyc-fillin-request
- name: KYC_FillinResponse
  property_count: 20
  slug: camara-project-kyc-fillin-response
- name: KYC_MatchRequestBody
  property_count: 20
  slug: camara-project-kyc-match-request-body
- name: KYC_MatchResponse
  property_count: 32
  slug: camara-project-kyc-match-response
- name: Location
  property_count: 3
  slug: camara-project-location
- name: MessageRequest
  property_count: 4
  slug: camara-project-message-request
- name: NetworkQualityInsightRequest
  property_count: 5
  slug: camara-project-network-quality-insight-request
- name: NetworkQualityInsightResponse
  property_count: 6
  slug: camara-project-network-quality-insight-response
- name: NumberVerificationMatchResponse
  property_count: 1
  slug: camara-project-number-verification-match-response
- name: NumberVerificationRequestBody
  property_count: 2
  slug: camara-project-number-verification-request-body
- name: NumberVerificationShareResponse
  property_count: 1
  slug: camara-project-number-verification-share-response
- name: PaymentArray
  property_count: 0
  slug: camara-project-payment-array
- name: PaymentCreated
  property_count: 6
  slug: camara-project-payment-created
- name: Payment
  property_count: 6
  slug: camara-project-payment
- name: PhoneNumber
  property_count: 1
  slug: camara-project-phone-number
- name: QosOnDemandUpdate
  property_count: 2
  slug: camara-project-qos-on-demand-update
- name: QosProfileDeviceRequest
  property_count: 3
  slug: camara-project-qos-profile-device-request
- name: QosProfile
  property_count: 18
  slug: camara-project-qos-profile
- name: RequestBody
  property_count: 1
  slug: camara-project-request-body
- name: RetrievalLocationRequest
  property_count: 3
  slug: camara-project-retrieval-location-request
- name: RetrieveAssignmentByDevice
  property_count: 1
  slug: camara-project-retrieve-assignment-by-device
- name: RetrieveSessionsInput
  property_count: 1
  slug: camara-project-retrieve-sessions-input
- name: RetrieveSessionsOutput
  property_count: 0
  slug: camara-project-retrieve-sessions-output
- name: SendCodeBody
  property_count: 2
  slug: camara-project-send-code-body
- name: SendCodeResponse
  property_count: 1
  slug: camara-project-send-code-response
- name: SessionInfo
  property_count: 13
  slug: camara-project-session-info
- name: SubscriptionAsync
  property_count: 1
  slug: camara-project-subscription-async
- name: SubscriptionRequest
  property_count: 5
  slug: camara-project-subscription-request
- name: Subscription
  property_count: 8
  slug: camara-project-subscription
- name: UnconditionalCallForwardingSignal
  property_count: 1
  slug: camara-project-unconditional-call-forwarding-signal
- name: ValidateCodeBody
  property_count: 2
  slug: camara-project-validate-code-body
- name: ValidatePayment
  property_count: 2
  slug: camara-project-validate-payment
jsonld:
- class_count: 79
  name: Camara Project Context
  property_count: 160
  slug: camara-project-context
layout: provider
modified: '2026-07-30'
name: CAMARA Project
nav: Providers
network: true
overview: 'CAMARA Project publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Call Forwarding information retrieval API, Check Device Swap API, Discovery API, and 18 more. Tagged areas include API Standards, CAMARA, GSMA, GSMA Open Gateway, and Linux Foundation.


  The CAMARA Project catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  CAMARA Project''s developer surface includes authentication, developer portal, documentation, engineering blog, and 57 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CAMARA Project API Rules
  rule_count: 68
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 15
  slug: camara-project-rules
- authorship: provider
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: CAMARA Project — tooling rules
  rule_count: 18
  severity_counts:
    error: 9
    hint: 3
    info: 0
    warn: 10
  slug: camara-project-tooling-spectral-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 20.4
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 39.0
    discoverability: 82.1
    operational_transparency: 26.2
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/camara-project/camara-project-2026-06-20T173902.png
security:
- kind: authentication
  name: CAMARA Project Authentication
  slug: camara-project-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: CAMARA Project Domain Security
  slug: camara-project-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: camara-project-manage-qos-session
  slug: camara-project-manage-qos-session
  url: https://artifacts.apis.io/camara-project/skills/camara-project-manage-qos-session.md
- name: camara-project-otp-management
  slug: camara-project-otp-management
  url: https://artifacts.apis.io/camara-project/skills/camara-project-otp-management.md
- name: camara-project-qos-assignment-provision
  slug: camara-project-qos-assignment-provision
  url: https://artifacts.apis.io/camara-project/skills/camara-project-qos-assignment-provision.md
- name: camara-project-two-step-payment
  slug: camara-project-two-step-payment
  url: https://artifacts.apis.io/camara-project/skills/camara-project-two-step-payment.md
slug: camara-project
tags:
- API Standards
- CAMARA
- GSMA
- GSMA Open Gateway
- Linux Foundation
- Network APIs
- OpenAPI
- Open Gateway
- Open Source
- Standards
- Standards Body
- Telecommunications
- Telco API Alliance
website: https://camaraproject.org
---
