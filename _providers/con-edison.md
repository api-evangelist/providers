---
access_model:
  confidence: high
  label: Free · Registration, Data Security Agreement and supervised onboarding required
  onboarding: unknown
  pricing: free
  public: false
  source:
  - documentation
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Con Edison Agentic Access
  operation_count: 37
  slug: con-edison-agentic-access
  summary_line: 37 operations · 1 acting
api_count: 1
apis:
- description: Con Edison's distribution-grid open data, published as anonymously readable Esri ArcGIS REST feature services behind the public Hosting Capacity Map. Con Edison's own documentation states that "REST A
  name: Con Edison Hosting Capacity Map REST API
  slug: con-edison-hosting-capacity-map-rest-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The ApplicationInformation API from Con Edison — 1 operation(s) for applicationinformation.
  name: Con Edison Application Information API
  phrasing_intents:
  - id: getThirdPartyApplicationById
    intent: Get a third-party application's information
    question: How do I look up a third-party application by its ID?
  phrasing_ops: 1
  slug: con-edison-applicationinformation-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The Authorization API from Con Edison — 3 operation(s) for authorization.
  name: Con Edison Authorization API
  phrasing_intents:
  - id: GetAllThirdPartyAuthorizations
    intent: List third-party authorizations
    question: Which third-party apps have authorization to read my energy data?
  - id: GetThirdPartyAuthorizationByID
    intent: Get a third-party authorization
    question: What are the details of one third-party authorization?
  - id: Token
    intent: Exchange a code for an access token
    question: How do I get an access token for the Green Button API?
  phrasing_ops: 3
  slug: con-edison-authorization-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The Batch API from Con Edison — 4 operation(s) for batch.
  name: Con Edison Batch API
  phrasing_intents:
  - id: getAllUsageDataInBatch
    intent: Get all usage data in a batch
    question: How do I download all usage data for a bulk download?
  - id: getAllUsageDataForSubscriptionInBatch
    intent: Get usage data for a subscription in a batch
    question: Can I pull all usage data for one subscription in a batch?
  - id: getUsagePointBySubscriptionInBatch
    intent: Get a usage point for a subscription in a batch
    question: Can I fetch one usage point for a subscription in a batch?
  - id: getCustomerInformationInBatch
    intent: Get customer information in a batch
    question: Can I get a customer's account details in a batch?
  phrasing_ops: 4
  slug: con-edison-batch-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The ElectricPowerUsageSummary API from Con Edison — 2 operation(s) for electricpowerusagesummary.
  name: Con Edison Electric Power Usage Summary API
  phrasing_intents:
  - id: getAllElectricPowerUsageSummaries
    intent: Get electric usage summaries for a period
    question: How do I get electric usage summaries for a usage point between two dates?
  - id: getAllElectricPowerUsageSummariesById
    intent: Get one electric usage summary
    question: How do I fetch a single electric usage summary by its id?
  phrasing_ops: 2
  slug: con-edison-electricpowerusagesummary-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The IntervalBlock API from Con Edison — 2 operation(s) for intervalblock.
  name: Con Edison Interval Block API
  phrasing_intents:
  - id: getAllIntervalBlocksForUsagePointMeterReadingInSubscription
    intent: List interval blocks for a meter reading
    question: What energy usage intervals are recorded for a meter reading?
  - id: getIntervalBlocksForUsagePointMeterReadingInSubscription
    intent: Get one interval block
    question: Can I fetch a single interval block by its ID?
  phrasing_ops: 2
  slug: con-edison-intervalblock-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The LocalTimeParameters API from Con Edison — 2 operation(s) for localtimeparameters.
  name: Con Edison Local Time Parameters API
  phrasing_intents:
  - id: getLocalTimeParameters
    intent: Get local time parameters
    question: What is the local time offset and timezone for my meter?
  - id: getLocalTimeParametersById
    intent: Get a local time parameter
    question: How do I look up one local time parameter by id?
  phrasing_ops: 2
  slug: con-edison-localtimeparameters-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The MeterReading API from Con Edison — 2 operation(s) for meterreading.
  name: Con Edison Meter Reading API
  phrasing_intents:
  - id: getAllMeterReadingsForUsagePointInSubscription
    intent: List all meter readings for a usage point
    question: How do I get every meter reading for a usage point in my subscription?
  - id: getMeterReadingForUsagePointInSubscription
    intent: Get one meter reading for a usage point
    question: How do I fetch a single meter reading by its ID?
  phrasing_ops: 2
  slug: con-edison-meterreading-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The ReadingType API from Con Edison — 2 operation(s) for readingtype.
  name: Con Edison Reading Type API
  phrasing_intents:
  - id: getAllReadingTypes
    intent: List all reading types
    question: What kinds of meter readings are available for my account?
  - id: getReadingTypesById
    intent: Get one reading type
    question: How do I look up a single reading type by its id?
  phrasing_ops: 2
  slug: con-edison-readingtype-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The RealTimeBatch API from Con Edison — 3 operation(s) for realtimebatch.
  name: Con Edison Real Time Batch API
  phrasing_intents:
  - id: getAllRealTimeUsageDataInBatch
    intent: Get a batch of real-time usage data
    question: How do I download all real-time usage data in a batch?
  - id: getAllRealTimeUsageDataForSubscriptionInBatch
    intent: Get real-time usage data for a subscription
    question: How do I get real-time usage data for one subscription?
  - id: getRealTimeUsagePointBySubscriptionInBatch
    intent: Get a usage point's real-time data
    question: How do I get real-time data for one usage point?
  phrasing_ops: 3
  slug: con-edison-realtimebatch-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The RealTimeIntervalBlock API from Con Edison — 2 operation(s) for realtimeintervalblock.
  name: Con Edison Real Time Interval Block API
  phrasing_intents:
  - id: getAllRealTimeIntervalBlocksForUsagePointMeterReadingInSubscription
    intent: List real-time interval blocks for a meter reading
    question: How do I get every 15-minute interval block for a smart meter reading?
  - id: getRealTimeIntervalBlockForUsagePointMeterReadingInSubscription
    intent: Get one real-time interval block
    question: How do I read a single 15-minute interval block from a meter reading?
  phrasing_ops: 2
  slug: con-edison-realtimeintervalblock-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The RealTimeReadingType API from Con Edison — 2 operation(s) for realtimereadingtype.
  name: Con Edison Real Time Reading Type API
  phrasing_intents:
  - id: getAllRealTimeReadingTypes
    intent: List real-time reading types
    question: What types of real-time energy readings are available?
  - id: getRealTimeReadingTypeById
    intent: Get a real-time reading type
    question: How do I look up one real-time reading type by id?
  phrasing_ops: 2
  slug: con-edison-realtimereadingtype-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The RetailCustomer API from Con Edison — 9 operation(s) for retailcustomer.
  name: Con Edison Retail Customer API
  phrasing_intents:
  - id: getCustomerInformationBySubscription
    intent: Get a customer's profile from a subscription
    question: How do I look up a customer's profile using their subscription ID?
  - id: getCustomerAccountInSubscription
    intent: Get the customer account for a subscription
    question: Which customer account is linked to a subscription?
  - id: getCustomerAccountByAccountIdInSubscription
    intent: Get a customer account by account ID
    question: How do I fetch one customer account by its account ID?
  - id: getCustomerAgreementByAccountIdInSubscription
    intent: Get a customer's agreement by account ID
    question: What agreement does a customer account have?
  - id: getCustomerAgreementByCustomerAgreementId
    intent: Get a customer's agreement
    question: What billing agreement does my account have?
  - id: getAllServiceLocationByCustomerAgreementIdAndAccountIdInSubscription
    intent: List service locations for an agreement
    question: What service locations are on a customer's agreement?
  - id: getServiceLocationByServiceLocationId
    intent: Get a service location
    question: Which service location is a customer agreement tied to?
  - id: getAllMetersForServiceLocationInSubscription
    intent: List meters at a service location
    question: Which meters are installed at a service location?
  phrasing_ops: 9
  slug: con-edison-retailcustomer-api
- baseURL: https://api.coned.com/gbc/espi/1_1
  baseurl_source: declared
  description: The UsagePoint API from Con Edison — 2 operation(s) for usagepoint.
  name: Con Edison Usage Point API
  phrasing_intents:
  - id: getAllUsagePointsBySubscription
    intent: List usage points for a subscription
    question: Which usage points are available for my subscription?
  - id: getUsagePointsForSubscription
    intent: Get one usage point for a subscription
    question: How do I look up a single usage point by ID?
  phrasing_ops: 2
  slug: con-edison-usagepoint-api
- description: 'Customer-driven file export that lets Con Edison residential and small commercial accounts download up to one year of smart-meter interval data as CSV or ESPI XML directly from the My Account portal. '
  name: Green Button Download My Data
  slug: green-button-download
- baseURL: https://services.arcgis.com/ciPnsNFi1JLWVjva/arcgis/rest/services
  baseurl_source: declared
  description: The Service Status API from Con Edison — 1 operation(s) for service status.
  name: Con Edison Service Status API
  phrasing_intents:
  - id: readServiceStatus
    intent: Read the service status
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: con-edison-service-status-api
artifact_total: 33
asyncapis:
- description: ''
  name: Con Edison Batch Notification Webhooks
  slug: con-edison-batch-notification-webhooks
collections:
- collection_type: open
  name: DCX GBC API V2
  slug: open-con-edison-green-button-connect-my-data-swagger
common:
- group: other
  href: https://artifacts.apis.io/con-edison/capabilities/con-edison-capability-edges.yml
  title: Con Edison Business Capability Map
  type: CapabilityMap
  url: capabilities/con-edison-capability-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coned.com/en/privacy-policy-and-notice
- group: design
  href: https://artifacts.apis.io/con-edison/rules/con-edison-rules.yml
  title: ''
  type: Spectral
  url: rules/con-edison-rules.yml
- group: design
  href: https://artifacts.apis.io/con-edison/json-ld/con-edison-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/con-edison-context.jsonld
- group: design
  href: https://artifacts.apis.io/con-edison/vocabulary/con-edison-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/con-edison-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/con-edison/hosts/con-edison-hosts.yml
  title: ''
  type: Hosts
  url: hosts/con-edison-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.coned.com/en/about-us/media-center/news
- group: operate
  href: https://artifacts.apis.io/con-edison/rate-limits/con-edison-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/con-edison-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coned.com/en/about-us/media-center/news
- group: other
  href: https://artifacts.apis.io/con-edison/overlays/con-edison-green-button-connect-my-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/con-edison-green-button-connect-my-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/con-edison/mcp/con-edison-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/con-edison-mcp.yml
- group: agent
  href: https://artifacts.apis.io/con-edison/agentic-access/con-edison-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/con-edison-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/con-edison/security/con-edison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/con-edison-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/con-edison/skills/_index.yml
  title: No first-party SDKs; one community Python package recorded
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: Become a Third Party — the Share My Data developer-facing portal (not self-serve)
  type: DeveloperPortal
  url: https://www.coned.com/en/accounts-billing/share-energy-usage-data/become-a-third-party
- group: operate
  title: Share My Data technical onboarding and production-issue support
  type: Support
  url: mailto:dlsharemydatatech@coned.com
- group: company
  title: ''
  type: Website
  url: https://www.coned.com/
- group: company
  title: ''
  type: About
  url: https://www.coned.com/en/about-us/company-information
- group: other
  title: ''
  type: ParentCompany
  url: https://www.conedison.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.coned.com/en/business-partners/access-customer-data
- group: docs
  title: ''
  type: Documentation
  url: https://www.coned.com/en/accounts-billing/share-energy-usage-data
- group: docs
  title: Green Button Download My Data
  type: Documentation
  url: https://www.coned.com/en/save-money/make-better-energychoices-with-green-button
- group: start
  title: ''
  type: SignUp
  url: https://www.coned.com/en/accounts-billing/share-energy-usage-data/become-a-third-party/registration-form
- group: auth
  title: ''
  type: Authentication
  url: https://www.coned.com/en/accounts-billing/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coned.com/en/accounts-billing/dashboard/billing-and-usage/terms-of-use
- group: other
  title: Share My Data technical onboarding team
  type: Email
  url: mailto:dlsharemydatatech@coned.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/con-edison
- group: other
  title: New York State Department of Public Service / Public Service Commission
  type: Regulator
  url: https://dps.ny.gov/
- group: other
  title: ''
  type: Standard
  url: https://www.greenbuttonalliance.org/
- group: other
  title: ''
  type: Standard
  url: https://www.naesb.org/espi_standards.asp
- group: other
  title: Orange & Rockland Utilities Green Button Connect My Data
  type: SisterCompany
  url: https://www.oru.com/en/accounts-billing/share-energy-usage-data/become-a-third-party
- group: commercial
  href: https://artifacts.apis.io/con-edison/plans/con-edison-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/con-edison-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/con-edison/finops/con-edison-finops.yml
  title: ''
  type: FinOps
  url: finops/con-edison-finops.yml
- group: build
  href: https://artifacts.apis.io/con-edison/integrations/con-edison-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/con-edison-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/con-edison/terms/con-edison-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/con-edison-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/con-edison/privacy/con-edison-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/con-edison-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/con-edison/eligibility/con-edison-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/con-edison-eligibility.yml
created: '2026-07-27'
description: 'Consolidated Edison Company of New York, Inc. (CECONY, trading as Con Edison) is the investor-owned electric, gas and steam utility that serves New York City and Westchester County, and together with its sibling Orange & Rockland Utilities (ORU) forms the regulated utility core of Consolidated Edison, Inc. It is a wires-and-pipes distribution utility rather than a competitive retailer: it owns and operates the distribution system, meters the customer and bills the customer, while wholesale energy markets are run by NYISO and competitive supply is sold by ESCOs. It is rate-regulated by the New York State Public Service Commission. Its API posture is the most interesting in the United States sample because both halves are real and they are gated completely differently. On the consumer side Con Edison runs a genuine, verified Green Button Connect My Data implementation — the NAESB REQ.21 ESPI standard, branded "Share My Data" — with a live production base URI at https://api.coned.com/gbc/espi/1_1
  that answers anonymously with HTTP 401 "Unauthorized. Access token is missing or invalid.", a publicly downloadable 37-path Swagger 2.0 definition ("DCX GBC API V2"), a public Postman collection titled "GBC Certification Third party V3.3", OAuth 2.0 authorization-code and client-credentials flows, ESPI functional-block scopes, batch and real-time interval endpoints, and a 35-page technical onboarding document last revised 2026-05-07. The United States has no federal energy consumer data right; Con Edison''s adoption sits under New York PSC supervision (the Joint Utilities DSIP proceeding, Case 16-M-0411, in which it committed to implement the first phase of GBC by end of 2017, the Data Access Framework in Case 20-M-0082, and a Customer Data Access Tariff) rather than under a statutory mandate like Australia''s Consumer Data Right or Ontario Regulation 633/21. That data is not self-serve: a third party must register, sign a Data Security Agreement, submit a technical onboarding form and
  pass 30 to 60 days of supervised testing before production credentials are issued, and Con Edison states plainly that it "is unable to support API development for third parties." On the market side, by contrast, Con Edison publishes distribution-grid data openly and anonymously: the Hosting Capacity Map documents REST API access, and its ArcGIS feature services for segmented and network hosting capacity, EV transformer capacity, 33kV feeders, non-wires-solutions networks and disadvantaged communities all answer unauthenticated. Open on the grid, accredited on the customer — that split is the finding.'
finops:
- has_sources: true
  method: derived
  name: Con Edison Finops
  primary_unit: ''
  service_category: ''
  slug: con-edison-finops
  template: true
json_schemas:
- name: TokenRequest
  property_count: 7
  slug: con-edison-token-request
jsonld:
- class_count: 1
  name: Con Edison Context
  property_count: 7
  slug: con-edison-context
layout: provider
modified: '2026-10-06'
name: Con Edison
nav: Providers
network: true
overview: 'Con Edison publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Application Information API, Authorization API, Batch API, and 13 more. Tagged areas include Energy, United States, New York, Utilities, and Electricity.


  The Con Edison catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Con Edison''s developer surface includes engineering blog, support, documentation, signup flow, authentication, and 32 more developer resources.'
plans:
- name: Con Edison Plans Pricing
  plan_count: 1
  slug: con-edison-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Con Edison Rate Limits
  slug: con-edison-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Con Edison API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: con-edison-rules
scopes:
- name: Con Edison Scopes
  scope_count: 17
  slug: con-edison-scopes
  summary_line: 17 scopes · authorizationCode/refreshToken/clientCredentials
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 13.2
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.07
  coverage:
    artifact_dirs: 40
    catalog_earned: 67.2
    catalog_earned_first_party: 16.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 49.5
    developer_ergonomics: 68.7
    discoverability: 64.3
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: espi
    - jurisdiction: US
      standard: green-button
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/con-edison/con-edison-2026-08-07T163921.png
security:
- kind: authentication
  name: Con Edison Authentication
  slug: con-edison-authentication
  summary_line: oauth2/http · 5 schemes
- kind: domain-security
  name: Con Edison Domain Security
  slug: con-edison-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: con-edison-authorize-customer-and-read-usage
  slug: con-edison-authorize-customer-and-read-usage
  url: https://artifacts.apis.io/con-edison/skills/con-edison-authorize-customer-and-read-usage.md
- name: con-edison-billing-and-retail-customer
  slug: con-edison-billing-and-retail-customer
  url: https://artifacts.apis.io/con-edison/skills/con-edison-billing-and-retail-customer.md
- name: con-edison-bulk-batch-and-notifications
  slug: con-edison-bulk-batch-and-notifications
  url: https://artifacts.apis.io/con-edison/skills/con-edison-bulk-batch-and-notifications.md
- name: con-edison-hosting-capacity-grid-data
  slug: con-edison-hosting-capacity-grid-data
  url: https://artifacts.apis.io/con-edison/skills/con-edison-hosting-capacity-grid-data.md
- name: con-edison-real-time-electric-readings
  slug: con-edison-real-time-electric-readings
  url: https://artifacts.apis.io/con-edison/skills/con-edison-real-time-electric-readings.md
slug: con-edison
tags:
- Energy
- United States
- New York
- Utilities
- Electricity
- Gas
- Steam
- Smart Metering
- Green Button
- Energy Data
- Grid
- Distribution
- Hosting Capacity
- Distributed Energy Resources
- Solar
- EV Charging
- Demand Response
website: https://www.coned.com/
---
