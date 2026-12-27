---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tibber Agentic Access
  operation_count: 5
  slug: tibber-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.tibber.com/v1-beta/gql
  baseurl_source: declared
  description: IoT devices linked to a home, exposed across vehicles, chargers, thermostats, inverters, and energy systems.
  name: Tibber Devices API
  phrasing_intents:
  - id: listDevicesForHome
    intent: List devices in a home
    question: Which devices are linked to my home?
  - id: getDevice
    intent: Get one device's details
    question: What capabilities does a specific device have?
  phrasing_ops: 2
  slug: tibber-devices-api
- baseURL: https://api.tibber.com/v1-beta/gql
  baseurl_source: declared
  description: Historical time series at quarter-hour, hourly, daily, and monthly resolution.
  name: Tibber History API
  phrasing_intents:
  - id: getDeviceHistory
    intent: Get a device's historical time series
    question: How do I pull historical energy readings from a smart meter?
  phrasing_ops: 1
  slug: tibber-history-api
- baseURL: https://api.tibber.com/v1-beta/gql
  baseurl_source: declared
  description: Tibber customer homes the calling client has been granted access to.
  name: Tibber Homes API
  phrasing_intents:
  - id: listHomes
    intent: List my homes
    question: Which homes do I have access to in Tibber?
  phrasing_ops: 1
  slug: tibber-homes-api
- baseURL: https://api.tibber.com/v1-beta/gql
  baseurl_source: declared
  description: Single GraphQL endpoint serving Query, RootMutation, and RootSubscription.
  name: Tibber Graph QL API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query against the Tibber API
    question: How do I get hourly electricity prices for my home?
  phrasing_ops: 1
  slug: tibber-graph-ql-api
arazzos:
- description: Discover the viewer's homes over GraphQL, then pull the most recent hourly consumption nodes with cost for the chosen home.
  name: Tibber Consumption Report
  slug: tibber-consumption-report-workflow
- description: Discover the viewer's homes over GraphQL, then fetch the current hourly Nord Pool price and price level for the chosen home.
  name: Tibber Current Price By Home
  slug: tibber-current-price-by-home-workflow
- description: List a home's connected devices and branch on the device category to read full detail for a vehicle, charger, or other linked device.
  name: Tibber Inspect Connected Device
  slug: tibber-inspect-connected-device-workflow
- description: Read the current price level over GraphQL, branch on whether power is cheap, and push a Tibber app notification when it is.
  name: Tibber Price Alert Push
  slug: tibber-price-alert-push-workflow
- description: Discover the viewer's homes over GraphQL, then pull the most recent hourly production nodes with profit for the chosen home.
  name: Tibber Production Report
  slug: tibber-production-report-workflow
- description: Discover a home, find one of its connected devices, confirm the resolution it supports, then pull a page of historical telemetry.
  name: Tibber Pull Device History
  slug: tibber-pull-device-history-workflow
- description: Resolve the WebSocket subscription URL and check whether a home has Tibber Pulse real-time consumption enabled before opening a liveMeasurement stream.
  name: Tibber Real-Time Power Readiness
  slug: tibber-realtime-power-readiness-workflow
- description: Discover the viewer's home over GraphQL, then submit a manual meter reading for that home with the sendMeterReading mutation.
  name: Tibber Submit Meter Reading
  slug: tibber-submit-meter-reading-workflow
artifact_total: 74
collections:
- collection_type: postman
  name: Tibber Data API
  slug: postman-tibber-data-api
- collection_type: postman
  name: Tibber GraphQL API
  slug: postman-tibber-graphql-api
- collection_type: open
  name: Tibber Data API
  slug: open-tibber-data-api
- collection_type: open
  name: Tibber Data Devices API
  slug: open-tibber-devices-api
- collection_type: open
  name: Tibber Data Devices GraphQL API
  slug: open-tibber-graphql-api
- collection_type: open
  name: Tibber Data Devices History API
  slug: open-tibber-history-api
- collection_type: open
  name: Tibber Data Devices Homes API
  slug: open-tibber-homes-api
common:
- group: company
  title: ''
  type: Website
  url: https://tibber.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tibber/Tibber.SDK.NET/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/tibber/Tibber.SDK.NET/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/tibber/agentic-access/tibber-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tibber-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tibber/security/tibber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tibber-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tibber/authentication/tibber-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tibber-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tibber/scopes/tibber-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tibber-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tibber/overview
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-consumption-report-workflow.yml
  title: Tibber Consumption Report
  type: Arazzo
  url: arazzo/tibber-consumption-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-current-price-by-home-workflow.yml
  title: Tibber Current Price By Home
  type: Arazzo
  url: arazzo/tibber-current-price-by-home-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-inspect-connected-device-workflow.yml
  title: Tibber Inspect Connected Device
  type: Arazzo
  url: arazzo/tibber-inspect-connected-device-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-price-alert-push-workflow.yml
  title: Tibber Price Alert Push
  type: Arazzo
  url: arazzo/tibber-price-alert-push-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-production-report-workflow.yml
  title: Tibber Production Report
  type: Arazzo
  url: arazzo/tibber-production-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-pull-device-history-workflow.yml
  title: Tibber Pull Device History
  type: Arazzo
  url: arazzo/tibber-pull-device-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-realtime-power-readiness-workflow.yml
  title: Tibber Real-Time Power Readiness
  type: Arazzo
  url: arazzo/tibber-realtime-power-readiness-workflow.yml
- group: design
  href: https://artifacts.apis.io/tibber/arazzo/tibber-submit-meter-reading-workflow.yml
  title: Tibber Submit Meter Reading
  type: Arazzo
  url: arazzo/tibber-submit-meter-reading-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://tibber.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tibber.com
- group: docs
  title: ''
  type: Documentation
  url: https://data-api.tibber.com/docs/
- group: start
  title: ''
  type: Signup
  url: https://tibber.com/en
- group: other
  title: ''
  type: Store
  url: https://tibber.com/en/store
- group: commercial
  title: ''
  type: Pricing
  url: https://tibber.com/en/store
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tibber.com/
- group: operate
  title: ''
  type: Support
  url: https://support.tibber.com/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://data-api.tibber.com/docs/changelog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tibber.com/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tibber.com/en/terms/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tibber
- group: build
  title: Tibber.SDK.NET
  type: GitHubRepository
  url: https://github.com/tibber/Tibber.SDK.NET
- group: build
  title: Tibber app for Athom Homey
  type: GitHubRepository
  url: https://github.com/tibber/com.tibber.athom
- group: build
  title: Homevolt local API documentation
  type: GitHubRepository
  url: https://github.com/tibber/homevolt-local-api-doc
- group: build
  title: tibber-httpclient
  type: GitHubRepository
  url: https://github.com/tibber/tibber-httpclient
- group: build
  title: tibber-express-utils
  type: GitHubRepository
  url: https://github.com/tibber/tibber-express-utils
- group: build
  title: tibber-aws
  type: GitHubRepository
  url: https://github.com/tibber/tibber-aws
- group: build
  title: Official C# / .NET SDK
  type: SDKs
  url: https://github.com/tibber/Tibber.SDK.NET
- group: build
  title: Community Node.js / TypeScript SDK (tibber-api)
  type: SDKs
  url: https://github.com/bisand/tibber-api
- group: build
  title: Community PowerShell module (PSTibber)
  type: SDKs
  url: https://github.com/stefanes/PSTibber
- group: build
  title: Community Java GraphQL client
  type: SDKs
  url: https://github.com/mkalen/tibber-graphql-client
- group: build
  title: Home Assistant Tibber integration
  type: Plugins
  url: https://www.home-assistant.io/integrations/tibber/
- group: build
  title: Fibaro Tibber Live integration
  type: Plugins
  url: https://marketplace.fibaro.com/items/tibber-live
- group: company
  title: ''
  type: Careers
  url: https://jobs.tibber.com/
- group: operate
  title: Tibber Gebruikers (Netherlands user group)
  type: Forums
  url: https://www.facebook.com/groups/tibbergebruikers/
- group: design
  href: https://artifacts.apis.io/tibber/rules/tibber-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tibber-rules.yml
- group: design
  href: https://artifacts.apis.io/tibber/vocabulary/tibber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tibber-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tibber/json-ld/tibber-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tibber-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tibber/plans/tibber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tibber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tibber/rate-limits/tibber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tibber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tibber/finops/tibber-finops.yml
  title: ''
  type: FinOps
  url: finops/tibber-finops.yml
- group: commercial
  href: https://artifacts.apis.io/tibber/terms/tibber-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tibber-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tibber/privacy/tibber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tibber-privacy-policy.yml
created: '2026-05-25'
description: 'Tibber is a fully-digital Nordic and European retail electricity provider operating in Norway, Sweden, Germany, and the Netherlands. Founded in 2016 by Daniel Lindén and Edgeir Vårdal Aksnes, the company passes Nord Pool / EPEX hourly spot prices through to customers at cost and overlays software-driven optimisation for EV charging, heat pumps, and rooftop solar to shift load to cheap and clean grid hours. Tibber publishes two distinct developer APIs: the long-standing GraphQL endpoint at api.tibber.com/v1-beta/gql for customer, subscription, price, consumption, production, and real-time `liveMeasurement` data streamed from the Tibber Pulse; and the newer OAuth 2.0 Data API at data-api.tibber.com that exposes normalised time series for third-party IoT devices (vehicles, chargers, thermostats / heat pumps, inverters, home batteries) linked through the Tibber mobile app.'
examples:
- key_count: 1
  name: Tibber Consumption Example
  slug: tibber-consumption-example
- key_count: 1
  name: Tibber Current Price Example
  slug: tibber-current-price-example
- key_count: 8
  name: Tibber Device Example
  slug: tibber-device-example
- key_count: 4
  name: Tibber Device History Example
  slug: tibber-device-history-example
- key_count: 1
  name: Tibber Live Measurement Example
  slug: tibber-live-measurement-example
features:
- description: Customers are billed at the Nord Pool / EPEX hourly spot price plus a fixed monthly fee, with no margin on the energy component.
  name: Hourly Spot Pricing Pass-Through
- description: Optional hardware clipped onto a smart-meter HAN or P1 port that streams ~2 s power, voltage, and current readings into the GraphQL liveMeasurement subscription.
  name: Tibber Pulse Live Measurement
- description: Single endpoint exposing viewer, homes, currentSubscription, priceInfo, consumption, and production with hourly through annual resolution.
  name: GraphQL Customer API
- description: REST API for third-party IoT device data with PKCE-recommended Authorization Code Flow and category-scoped device access.
  name: OAuth 2.0 Data API
- description: Schedules charging into cheap and clean grid hours for connected vehicles and EVSEs.
  name: Smart EV Charging
- description: Optimisation of air-to-air, air-to-water, and ground-source heat pumps to shift load to favourable price windows.
  name: Smart Heat Pump Control
- description: sendPushNotification GraphQL mutation lets approved integrators trigger notifications inside the Tibber mobile app.
  name: Push Notification Mutation
- description: sendMeterReading lets customers and integrators submit cumulative meter readings programmatically.
  name: Meter Reading Mutation
- description: Data API serves cursor-paged device history at quarterHour, hour, day, and month resolutions with documented retention.
  name: Immutable Paginated Device History
- description: Devices only surface when the access token carries the matching scope (vehicles, chargers, thermostats, inverters, energy systems).
  name: Per-Category OAuth Scopes
finops:
- has_sources: true
  method: generated
  name: Tibber Finops
  primary_unit: kWh
  service_category: Energy & Utilities
  slug: tibber-finops
  template: false
graphqls:
- description: Tibber's long-standing GraphQL API. A single HTTPS endpoint serves the `viewer` query (with nested `homes`, `currentSubscription`, `priceInfo`, `consumption`, `production`, and `features`), the `liveM
  name: Tibber GraphQL API
  slug: tibber-graphql
image: https://tibber.com/favicon.ico
integrations:
- description: Official Home Assistant Tibber integration consuming the GraphQL API.
  name: Home Assistant
- description: Tibber-maintained Homey app integrating Tibber data into Homey flows.
  name: Athom Homey
- description: Tibber Live marketplace plugin for Fibaro Home Center.
  name: Fibaro
- description: Vehicle integration for smart charging and state-of-charge reporting via the Data API vehicles scope.
  name: Tesla
- description: Ford vehicle pairing surfaced through Data API vehicles scope (per May 2026 changelog).
  name: Ford
- description: Mill thermostat integration enabled in the Data API thermostats scope (2025-11-28 changelog).
  name: Mill
- description: Solar inverter integration with production analytics in the Data API.
  name: Huawei
- description: Solar inverter integration with production analytics in the Data API.
  name: SolarEdge
- description: Day-ahead price data sourced from Nord Pool for NO/SE.
  name: Nord Pool
- description: Day-ahead price data sourced from EPEX SPOT for DE-LU/NL.
  name: EPEX SPOT
json_schemas:
- name: Tibber Consumption
  property_count: 10
  slug: tibber-consumption
- name: Tibber Data API Device History Page
  property_count: 4
  slug: tibber-device-history
- name: Tibber Data API Device
  property_count: 8
  slug: tibber-device
- name: Tibber Home
  property_count: 13
  slug: tibber-home
- name: Tibber Live Measurement
  property_count: 27
  slug: tibber-live-measurement
- name: Tibber Price
  property_count: 6
  slug: tibber-price
json_structures:
- name: Tibber Device Structure
  property_count: 0
  slug: tibber-device-structure
- name: Tibber Home Structure
  property_count: 0
  slug: tibber-home-structure
- name: Tibber Live Measurement Structure
  property_count: 0
  slug: tibber-live-measurement-structure
- name: Tibber Price Structure
  property_count: 0
  slug: tibber-price-structure
jsonld:
- class_count: 28
  name: Tibber Context
  property_count: 5
  slug: tibber-context
layout: provider
modified: '2026-09-16'
name: Tibber
nav: Providers
network: true
overview: 'Tibber publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Devices API, History API, Homes API, and 1 more. Tagged areas include Energy, Smart Home, Smart Meter, Electricity Pricing, and EV Charging.


  The Tibber catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tibber''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, support, changelog, and 43 more developer resources.'
plans:
- name: Tibber Plans Pricing
  plan_count: 4
  slug: tibber-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Tibber Rate Limits
  slug: tibber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tibber — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tibber-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Tibber API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: tibber-rules
scopes:
- name: Tibber Scopes
  scope_count: 11
  slug: tibber-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 13.2
      score: 23.6
      weight: 0.15
    - against: base
      contribution: -5.47
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.05
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 27.3
    contract_quality: 70.9
    developer_ergonomics: 61.6
    discoverability: 66.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  open_source:
    applies: true
    score: 0.0
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tibber/tibber-2026-06-20T195331.png
security:
- kind: authentication
  name: Tibber Authentication
  slug: tibber-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tibber Domain Security
  slug: tibber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tibber
solutions:
- description: Hardware product line that brings live consumption to homes whose smart meters lack a customer-readable port.
  name: Tibber Pulse IR / HAN / P1
- description: Curated marketplace of compatible smart-home and EV hardware sold through tibber.com/en/store.
  name: Tibber Marketplace
- description: Aggregated demand-response and FCR-N participation visible to Tibber Sweden customers.
  name: Tibber Grid Services (Sweden)
tags:
- Energy
- Smart Home
- Smart Meter
- Electricity Pricing
- EV Charging
- Heat Pump
- Solar Inverter
- Home Battery
- GraphQL
- OAuth
- Nordic
- Authentication
use_cases:
- description: Build personal or third-party dashboards combining hourly prices, hourly consumption, and live Pulse data.
  name: Home Energy Dashboards
- description: Pull tomorrow's prices and EV state-of-charge to schedule charging windows automatically.
  name: EV Charging Schedulers
- description: Shift heat-pump duty cycles toward CHEAP and VERY_CHEAP price hours.
  name: Heat Pump Demand Response
- description: Combine inverter history with home consumption to compute self-consumption and export economics.
  name: PV Self-Consumption Reporting
- description: Use device history and Pulse live data to support virtual power plant and demand response aggregation.
  name: Aggregator / VPP Participation
- description: Surface Tibber prices and live consumption inside Home Assistant, Athom Homey, Fibaro, and SmartThings.
  name: Home Assistant / Smart Home Integration
website: https://tibber.com
---
