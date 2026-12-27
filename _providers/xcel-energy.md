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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Xcel Energy Agentic Access
  operation_count: 57
  slug: xcel-energy-agentic-access
  summary_line: 57 operations · 8 acting
api_count: 29
apis:
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Third-party application registration metadata used by the Data Custodian.
  name: Xcel Energy ApplicationInformation API
  slug: xcel-energy-applicationinformation-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: OAuth 2.0 authorizations granted by retail customers to third-party applications.
  name: Xcel Energy Authorization API
  slug: xcel-energy-authorization-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Bulk Atom feeds aggregating multiple resources for a subscription.
  name: Xcel Energy Batch API
  slug: xcel-energy-batch-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Configuration resource for a device.
  name: Xcel Energy Configuration API
  slug: xcel-energy-configuration-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Distributed Energy Resource programs, controls, and settings.
  name: Xcel Energy DER API
  slug: xcel-energy-der-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Root resource that lists the function sets supported by the meter.
  name: Xcel Energy DeviceCapability API
  slug: xcel-energy-devicecapability-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Aggregate power-quality measurements for a UsagePoint.
  name: Xcel Energy ElectricPowerQualitySummary API
  slug: xcel-energy-electricpowerqualitysummary-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Billing-period aggregate summaries of electric power usage.
  name: Xcel Energy ElectricPowerUsageSummary API
  slug: xcel-energy-electricpowerusagesummary-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: End devices managed by the meter (the meter itself and any subordinate devices).
  name: Xcel Energy EndDevice API
  slug: xcel-energy-enddevice-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Groups of function sets assigned to an EndDevice by the server operator.
  name: Xcel Energy FunctionSetAssignments API
  slug: xcel-energy-functionsetassignments-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Time-series interval-level energy usage data captured at a meter.
  name: Xcel Energy IntervalBlock API
  slug: xcel-energy-intervalblock-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Time zone and daylight-savings-time parameters used to interpret interval timestamps.
  name: Xcel Energy LocalTimeParameters API
  slug: xcel-energy-localtimeparameters-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Log events emitted by the device.
  name: Xcel Energy Log API
  slug: xcel-energy-log-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Text and HTML messages targeted at end-users.
  name: Xcel Energy Messaging API
  slug: xcel-energy-messaging-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Container for measured IntervalBlocks captured at a UsagePoint.
  name: Xcel Energy MeterReading API
  slug: xcel-energy-meterreading-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Client-supplied mirror usage points used to publish readings to the server.
  name: Xcel Energy MirrorUsagePoint API
  slug: xcel-energy-mirrorusagepoint-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Real-time power flow and battery status for a device.
  name: Xcel Energy PowerStatus API
  slug: xcel-energy-powerstatus-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Metadata describing the units, multiplier, accumulation, and flow direction of meter readings.
  name: Xcel Energy ReadingType API
  slug: xcel-energy-readingtype-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: EndDevice registration and provisioning state.
  name: Xcel Energy Registration API
  slug: xcel-energy-registration-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Acknowledgement responses for received events.
  name: Xcel Energy Response API
  slug: xcel-energy-response-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Retail customer, account, agreement, service location, and meter information.
  name: Xcel Energy RetailCustomer API
  slug: xcel-energy-retailcustomer-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Convenience resource referring to the device that hosts the API.
  name: Xcel Energy SelfDevice API
  slug: xcel-energy-selfdevice-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Subscription/notification resources for resource-change events.
  name: Xcel Energy Subscription API
  slug: xcel-energy-subscription-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Current device time and time-zone configuration.
  name: Xcel Energy Time API
  slug: xcel-energy-time-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Demand Response programs and load control events.
  name: Xcel Energy Demand Response API
  slug: xcel-energy-demand-response-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Manufacturer, hardware, and firmware metadata for a device.
  name: Xcel Energy Device Information API
  slug: xcel-energy-device-information-api
- baseURL: https://api.xcelenergy.com
  baseurl_source: declared
  description: Operational status, op-time, and event indicators for a device.
  name: Xcel Energy Device Status API
  slug: xcel-energy-device-status-api
- baseURL: https://api.xcelenergy.com/DataCustodian/espi/1_1/resource
  baseurl_source: declared
  description: Operational status of the Green Button Connect My Data service.
  name: Xcel Energy Service Status API
  slug: xcel-energy-service-status-api
- baseURL: https://api.xcelenergy.com/DataCustodian/espi/1_1/resource
  baseurl_source: declared
  description: Logical metered points that produce energy usage data for a service.
  name: Xcel Energy Usage Point API
  slug: xcel-energy-usagepoint-api
artifact_total: 150
collections:
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation API
  slug: open-xcel-energy-applicationinformation-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Authorization API
  slug: open-xcel-energy-authorization-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Batch API
  slug: open-xcel-energy-batch-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Configuration API
  slug: open-xcel-energy-configuration-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation DemandResponse API
  slug: open-xcel-energy-demandresponse-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation DER API
  slug: open-xcel-energy-der-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation DeviceCapability API
  slug: open-xcel-energy-devicecapability-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation DeviceInformation API
  slug: open-xcel-energy-deviceinformation-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation DeviceStatus API
  slug: open-xcel-energy-devicestatus-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation ElectricPowerQualitySummary API
  slug: open-xcel-energy-electricpowerqualitysummary-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation ElectricPowerUsageSummary API
  slug: open-xcel-energy-electricpowerusagesummary-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation EndDevice API
  slug: open-xcel-energy-enddevice-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation FunctionSetAssignments API
  slug: open-xcel-energy-functionsetassignments-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation IntervalBlock API
  slug: open-xcel-energy-intervalblock-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation LocalTimeParameters API
  slug: open-xcel-energy-localtimeparameters-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Log API
  slug: open-xcel-energy-log-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Messaging API
  slug: open-xcel-energy-messaging-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation MeterReading API
  slug: open-xcel-energy-meterreading-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation MirrorUsagePoint API
  slug: open-xcel-energy-mirrorusagepoint-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation PowerStatus API
  slug: open-xcel-energy-powerstatus-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation ReadingType API
  slug: open-xcel-energy-readingtype-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Registration API
  slug: open-xcel-energy-registration-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Response API
  slug: open-xcel-energy-response-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation RetailCustomer API
  slug: open-xcel-energy-retailcustomer-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation SelfDevice API
  slug: open-xcel-energy-selfdevice-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation ServiceStatus API
  slug: open-xcel-energy-servicestatus-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Subscription API
  slug: open-xcel-energy-subscription-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation Time API
  slug: open-xcel-energy-time-api
- collection_type: open
  name: Xcel Energy Green Button Connect My Data ApplicationInformation UsagePoint API
  slug: open-xcel-energy-usagepoint-api
common:
- group: agent
  href: https://artifacts.apis.io/xcel-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xcel-energy/rules/xcel-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/xcel-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/xcel-energy/json-ld/xcel-energy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xcel-energy-context.jsonld
- group: design
  href: https://artifacts.apis.io/xcel-energy/vocabulary/xcel-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xcel-energy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xcel-energy/data-model/xcel-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xcel-energy-data-model.yml
- group: design
  href: https://artifacts.apis.io/xcel-energy/errors/xcel-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xcel-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xcel-energy/conformance/xcel-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xcel-energy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xcel-energy/well-known/xcel-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xcel-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/xcel-energy/hosts/xcel-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xcel-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/xcel-energy/integrations/xcel-energy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/xcel-energy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xcel-energy/vendors/xcel-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xcel-energy-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-apim.aws.xcelenergy.com/setup-navigation
- group: commercial
  href: https://artifacts.apis.io/xcel-energy/plans/xcel-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xcel-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xcel-energy/rate-limits/xcel-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xcel-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xcel-energy/finops/xcel-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/xcel-energy-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.xcelenergy.com/
- group: agent
  href: https://artifacts.apis.io/xcel-energy/agentic-access/xcel-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xcel-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xcel-energy/security/xcel-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xcel-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xcel-energy/authentication/xcel-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xcel-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xcel-energy/scopes/xcel-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xcel-energy-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xcel-Energy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-apim.aws.xcelenergy.com/
- group: start
  title: ''
  type: Portal
  url: https://developer-apim.aws.xcelenergy.com/
- group: start
  title: ''
  type: Signup
  url: https://developer-apim.aws.xcelenergy.com/register
- group: start
  title: ''
  type: Login
  url: https://developer-apim.aws.xcelenergy.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer-apim.aws.xcelenergy.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xcel-energy
- group: other
  title: ''
  type: X
  url: https://twitter.com/xcelenergy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/XcelEnergyVideo
- group: agent
  title: ''
  type: LlmsText
  url: https://developer-apim.aws.xcelenergy.com/llms.txt
created: '2024-01-01'
description: 'Xcel Energy is a major U.S. electricity and natural gas utility holding company headquartered in Minneapolis, Minnesota, providing service to approximately 3.7 million electricity customers and 2.1 million natural gas customers across eight Midwestern and Western states: Colorado, Minnesota, Texas, New Mexico, North Dakota, South Dakota, Michigan, and Wisconsin. Xcel Energy operates a developer portal at developer-apim.aws.xcelenergy.com that organizes APIs across customer account management, billing, payments, product and service offerings, and request service. The company provides Green Button Connect My Data APIs based on the ESPI (Energy Services Provider Interface) standard developed by NAESB, enabling authorized third-party applications to access customer energy usage data via OAuth 2.0. Xcel Energy also supports IEEE 2030.5 protocol on newer Itron Gen 5 Riva smart meters for direct local-network access to real-time energy data including solar production. Beyond data
  APIs, Xcel Energy is a Fortune 500 company investing in clean energy, grid modernization, electric vehicle programs, demand response, and renewable energy interconnection.'
features:
- description: OAuth 2.0 authorized API access to customer electricity and natural gas usage data following the ESPI standard.
  name: Green Button Connect My Data
- description: Direct local-network access to real-time energy data including solar production from Itron Gen 5 Riva meters.
  name: IEEE 2030.5 Smart Meter API
- description: API category covering customer account profile, preferences, and service management.
  name: Customer Account Management
- description: API category for billing data, statements, and billing account operations.
  name: Billing & Billing Account Management
- description: API category for payment processing and payment service operations against customer accounts.
  name: Payments & Payment Services
- description: API category covering Xcel Energy product and service catalog and program enrollment.
  name: Product & Service Offerings
- description: API category for service requests, support workflows, and customer help operations.
  name: Request Service & Help
- description: Interval and billing-quality energy usage data captured from Xcel Energy smart meters across electricity and natural gas.
  name: Smart Meter Data
- description: Programs that allow utilities and third parties to coordinate load reduction events with smart meter and DER endpoints.
  name: Demand Response Integration
- description: Solar production data exposed through smart meter endpoints for customers with on-site photovoltaic systems.
  name: Solar Interconnection Data
finops:
- has_sources: true
  method: generated
  name: Xcel Energy Finops
  primary_unit: ''
  service_category: Regulated Utility / Energy Data
  slug: xcel-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xcel-energy.png
integrations:
- description: Certified Green Button Connect My Data implementation interoperable with the Green Button ecosystem.
  name: Green Button Alliance
- description: Implements the North American Energy Standards Board Energy Services Provider Interface standard for energy usage data.
  name: NAESB ESPI
- description: Smart Energy Profile 2.0 standard implemented on Itron Gen 5 Riva meters for local device APIs.
  name: IEEE 2030.5
- description: Smart meter deployments use Itron Gen 5 Riva devices that host the IEEE 2030.5 server.
  name: Itron
- description: Whole-building benchmarking workflows can consume Green Button data for commercial customers.
  name: ENERGY STAR Portfolio Manager
- description: Authorization framework used for customer-consented access to Green Button Connect My Data.
  name: OAuth 2.0
json_schemas:
- name: ApplicationInformation
  property_count: 22
  slug: xcel-energy-application-information
- name: AuthorizationFeed
  property_count: 5
  slug: xcel-energy-authorization-feed
- name: Authorization
  property_count: 26
  slug: xcel-energy-authorization
- name: BatchFeed
  property_count: 5
  slug: xcel-energy-batch-feed
- name: Configuration
  property_count: 4
  slug: xcel-energy-configuration
- name: CustomerAccountFeed
  property_count: 5
  slug: xcel-energy-customer-account-feed
- name: CustomerAgreementFeed
  property_count: 5
  slug: xcel-energy-customer-agreement-feed
- name: CustomerFeed
  property_count: 5
  slug: xcel-energy-customer-feed
- name: DemandResponseProgramList
  property_count: 4
  slug: xcel-energy-demand-response-program-list
- name: DemandResponseProgram
  property_count: 9
  slug: xcel-energy-demand-response-program
- name: DERControlList
  property_count: 4
  slug: xcel-energy-dercontrol-list
- name: DERList
  property_count: 4
  slug: xcel-energy-derlist
- name: DERProgramList
  property_count: 4
  slug: xcel-energy-derprogram-list
- name: DERProgram
  property_count: 9
  slug: xcel-energy-derprogram
- name: DeviceCapability
  property_count: 11
  slug: xcel-energy-device-capability
- name: DeviceInformation
  property_count: 9
  slug: xcel-energy-device-information
- name: DeviceStatus
  property_count: 5
  slug: xcel-energy-device-status
- name: ElectricPowerQualitySummaryFeed
  property_count: 5
  slug: xcel-energy-electric-power-quality-summary-feed
- name: ElectricPowerQualitySummary
  property_count: 20
  slug: xcel-energy-electric-power-quality-summary
- name: ElectricPowerUsageSummaryFeed
  property_count: 5
  slug: xcel-energy-electric-power-usage-summary-feed
- name: ElectricPowerUsageSummary
  property_count: 16
  slug: xcel-energy-electric-power-usage-summary
- name: EndDeviceControlList
  property_count: 4
  slug: xcel-energy-end-device-control-list
- name: EndDeviceList
  property_count: 4
  slug: xcel-energy-end-device-list
- name: EndDevice
  property_count: 14
  slug: xcel-energy-end-device
- name: FunctionSetAssignmentsList
  property_count: 4
  slug: xcel-energy-function-set-assignments-list
- name: IntervalBlockFeed
  property_count: 5
  slug: xcel-energy-interval-block-feed
- name: IntervalBlock
  property_count: 8
  slug: xcel-energy-interval-block
- name: LocalTimeParameters
  property_count: 10
  slug: xcel-energy-local-time-parameters
- name: LogEventList
  property_count: 4
  slug: xcel-energy-log-event-list
- name: MessagingProgramList
  property_count: 4
  slug: xcel-energy-messaging-program-list
- name: MeterReadingFeed
  property_count: 5
  slug: xcel-energy-meter-reading-feed
- name: MeterReadingList
  property_count: 4
  slug: xcel-energy-meter-reading-list
- name: MeterReading
  property_count: 8
  slug: xcel-energy-meter-reading
- name: MirrorMeterReading
  property_count: 7
  slug: xcel-energy-mirror-meter-reading
- name: MirrorUsagePointList
  property_count: 4
  slug: xcel-energy-mirror-usage-point-list
- name: MirrorUsagePoint
  property_count: 11
  slug: xcel-energy-mirror-usage-point
- name: PowerStatus
  property_count: 7
  slug: xcel-energy-power-status
- name: ReadingList
  property_count: 4
  slug: xcel-energy-reading-list
- name: ReadingType
  property_count: 21
  slug: xcel-energy-reading-type
- name: Registration
  property_count: 3
  slug: xcel-energy-registration
- name: Response
  property_count: 4
  slug: xcel-energy-response
- name: ResponseSetList
  property_count: 4
  slug: xcel-energy-response-set-list
- name: SelfDevice
  property_count: 14
  slug: xcel-energy-self-device
- name: ServiceStatus
  property_count: 1
  slug: xcel-energy-service-status
- name: SubscriptionList
  property_count: 4
  slug: xcel-energy-subscription-list
- name: Subscription
  property_count: 6
  slug: xcel-energy-subscription
- name: Time
  property_count: 8
  slug: xcel-energy-time
- name: UsagePoint_2
  property_count: 8
  slug: xcel-energy-usage-point-2
- name: UsagePointFeed
  property_count: 5
  slug: xcel-energy-usage-point-feed
- name: UsagePointList
  property_count: 4
  slug: xcel-energy-usage-point-list
- name: UsagePoint
  property_count: 10
  slug: xcel-energy-usage-point
jsonld:
- class_count: 8
  name: Xcel Energy Context
  property_count: 25
  slug: xcel-energy-context
layout: provider
modified: '2026-05-19'
name: Xcel Energy
nav: Providers
network: true
overview: 'Xcel Energy is listed with 29 APIs on the [APIs.io](https://apis.io/) network, including ApplicationInformation API, Authorization API, Batch API, and 26 more. Tagged areas include Electric Utility, Energy, Energy Data, Green Button, and Natural Gas.


  The Xcel Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xcel Energy''s developer surface includes getting-started guide, authentication, developer portal, signup flow, YouTube channel, and 25 more developer resources.'
plans:
- name: Xcel Energy Plans Pricing
  plan_count: 1
  slug: xcel-energy-plans-pricing
press:
- date: ''
  title: Google Partners with Xcel Energy for Clean Energy Future
  url: https://www.linkedin.com/posts/brianakobor_this-new-model-can-accelerate-the-energy-activity-7432063857478762496-ToaW
- date: ''
  title: News Releases
  url: https://newsroom.xcelenergy.com/news
- date: ''
  title: Xcel Energy Using AI Technology to Detect Wildfires in ...
  url: https://corporate.my.xcelenergy.com/s/about/newsroom/press-release/xcel-energy-using-ai-technology-to-detect-wildfires-in-texas-panhandle-MCJQJAEYRTBZEFBBTON334QSURGQ
- date: ''
  title: Xcel Energy's Pano AI wildfire detection cameras provide ...
  url: https://www.facebook.com/news8000/posts/xcel-energys-pano-ai-wildfire-detection-cameras-provide-247-monitoring-in-areas-/1639533344677905/
- date: ''
  title: 'Xcel Energy: Brings AI-driven wildfire detection to Wisconsin'
  url: https://www.wispolitics.com/2026/xcel-energy-brings-ai-driven-wildfire-detection-to-wisconsin/
random_paper: 3
rate_limits:
- limit_count: 2
  name: Xcel Energy Rate Limits
  slug: xcel-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Xcel Energy API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 6
  slug: xcel-energy-rules
scopes:
- name: Xcel Energy Scopes
  scope_count: 2
  slug: xcel-energy-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 13.2
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 34.8
    developer_ergonomics: 13.4
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 31
      marker_coverage: 100.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xcel-energy/xcel-energy-2026-06-20T201656.png
security:
- kind: authentication
  name: Xcel Energy Authentication
  slug: xcel-energy-authentication
  summary_line: http/mutualTLS/oauth2 · 4 schemes
- kind: domain-security
  name: Xcel Energy Domain Security
  slug: xcel-energy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: xcel-energy-manage-subscription
  slug: xcel-energy-manage-subscription
  url: https://artifacts.apis.io/xcel-energy/skills/xcel-energy-manage-subscription.md
- name: xcel-energy-mirror-usage-point-workflow
  slug: xcel-energy-mirror-usage-point-workflow
  url: https://artifacts.apis.io/xcel-energy/skills/xcel-energy-mirror-usage-point-workflow.md
- name: xcel-energy-response-acknowledge
  slug: xcel-energy-response-acknowledge
  url: https://artifacts.apis.io/xcel-energy/skills/xcel-energy-response-acknowledge.md
slug: xcel-energy
solutions:
- description: Residential energy usage, billing, and program enrollment across electricity and natural gas service.
  name: Residential Customers
- description: Commercial and industrial customer programs, rates, and aggregated usage data.
  name: Business Customers
- description: Authorized energy management, demand response, and sustainability service providers consuming Green Button data.
  name: Third-Party Service Providers
- description: Contractors, installers, and program partners delivering energy efficiency and renewable installations.
  name: Trade Partners
- description: Anonymized and customer-authorized data access for academic and policy research.
  name: Researchers and Policy Analysts
tags:
- Electric Utility
- Energy
- Energy Data
- Green Button
- Natural Gas
- Smart Grid
- Smart Meter
- Utility
- ESPI
- IEEE 2030.5
- Fortune 500
- Utilities
use_cases:
- description: Third-party apps that help customers track and reduce electricity and natural gas usage.
  name: Energy Management Applications
- description: Applications that track on-site solar production and consumption from IEEE 2030.5 smart meters.
  name: Solar Monitoring
- description: Smart home and HVAC systems that automate energy use based on real-time meter data.
  name: Home Energy Automation
- description: Commercial customers reporting carbon and energy data for ESG and sustainability disclosures.
  name: Sustainability Reporting
- description: Whole-building energy benchmarking for ENERGY STAR Portfolio Manager and similar tools.
  name: Building Performance Benchmarking
- description: Aggregators and DER providers integrating with utility dispatch signals.
  name: Demand Response Programs
- description: EV charging applications that schedule charging based on time-of-use rates and grid conditions.
  name: Electric Vehicle Charging Optimization
- description: Academic and policy research on energy consumption patterns and decarbonization.
  name: Research and Policy Analysis
website: https://www.xcelenergy.com/
---
