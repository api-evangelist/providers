---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: The IESO's open market and system data surface. A flat HTTPS file repository publishing 139 report directories — hourly Ontario and market demand, HOEP and nodal/zonal prices, day-ahead and pre-dispat
  name: IESO Public Reports Repository
  slug: ieso-public-reports-repository
- description: A RESTful file-access API provided by Axway SecureTransport, used to automate retrieval of reports from the IESO Reports Site. Accepts and returns both JSON and XML, and exposes file and directory lis
  name: IESO Reports Site REST API
  slug: ieso-reports-site-rest-api
- description: SOAP web services that let registered Ontario market participants submit and retrieve market information programmatically. The published WSDL (service name emim-web-service, target namespace http://we
  name: IESO Market Information Management (MIM) Web Services
  slug: ieso-mim-web-services
- description: 'A REST API on the Appian-based Online IESO platform for retrieving and maintaining facility registration data. SPEC-249 documents the base path https://online.ieso.ca/suite/webapi/ and the facilities '
  name: IESO Registration System Facilities API
  slug: ieso-registration-facilities-api
- description: A web service API for the Retrofit program under Save on Energy, IESO's conservation and demand management portfolio, allowing participants to integrate with the Retrofit application and project workf
  name: IESO Retrofit System API
  slug: ieso-retrofit-api
- description: A companion web service API documented in SPEC-232 for service providers participating in the Save on Energy Retrofit program, covering the service-provider side of project submission and management o
  name: IESO Retrofit Service Provider API
  slug: ieso-retrofit-service-provider-api
- description: A web service, specified in SPEC-154, through which registered market participants retrieve dispatch instructions issued by the IESO and send back acknowledgements and responses. This is the machine i
  name: IESO Dispatch Service Web Service
  slug: ieso-dispatch-service-web-service
- description: 'A push-notification web service, specified in SPEC-155, that delivers automated notifications of dispatch instructions to registered market participants rather than requiring them to poll. The design '
  name: IESO Dispatch Notification Service Web Service
  slug: ieso-dispatch-notification-service
- description: A web service, specified in SPEC-113, for submitting and managing transmission and generation outage requests in IESO's Outage Coordination and Scheduling System. The design specification is public; t
  name: IESO Outage Coordination and Scheduling System (OCSS) Web Service
  slug: ieso-ocss-web-service
artifact_total: 17
asyncapis:
- description: ''
  name: Ieso Dispatch Notification Webhooks
  slug: ieso-dispatch-notification-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.ieso.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ieso.ca/sector-participants/technical-interfaces
- group: docs
  title: ''
  type: Documentation
  url: https://www.ieso.ca/sector-participants/technical-interfaces
- group: docs
  title: ''
  type: Documentation
  url: https://www.ieso.ca/en/Power-Data/Data-Directory
- group: docs
  title: ''
  type: APIReference
  url: https://www.ieso.ca/-/media/Files/IESO/technical-interfaces/xml-automated-docs/IMO_SPEC_0100.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.ieso.ca/Corporate-IESO/Contact
- group: start
  title: ''
  type: SignUp
  url: https://www.ieso.ca/Sector-Participants/Connection-Process/Overview
- group: start
  title: ''
  type: Login
  url: https://online.ieso.ca/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ieso.ca/sector-participants/change-management/it-release-schedule
- group: operate
  title: ''
  type: Deprecation
  url: https://www.ieso.ca/sector-participants/change-management/it-release-schedule
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ieso.ca/Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ieso.ca/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.ieso.ca/Sector-Participants/Cyber-Security/Cyber-Security-Incident-Reporting
- group: company
  title: ''
  type: Blog
  url: https://www.ieso.ca/en/Corporate-IESO/Blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ieso
- group: other
  title: ''
  type: Email
  url: mailto:customer.relations@ieso.ca
- group: auth
  href: https://artifacts.apis.io/ieso/authentication/ieso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ieso-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ieso/scopes/ieso-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ieso-scopes.yml
- group: design
  href: https://artifacts.apis.io/ieso/conventions/ieso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ieso-conventions.yml
- group: design
  href: https://artifacts.apis.io/ieso/errors/ieso-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ieso-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ieso/data-model/ieso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ieso-data-model.yml
- group: design
  href: https://artifacts.apis.io/ieso/lifecycle/ieso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ieso-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ieso/changelog/ieso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ieso-changelog.yml
- group: start
  href: https://artifacts.apis.io/ieso/sandbox/ieso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ieso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ieso/conformance/ieso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ieso-conformance.yml
- group: build
  href: https://artifacts.apis.io/ieso/packages/ieso-packages.yml
  title: ''
  type: Packages
  url: packages/ieso-packages.yml
- group: build
  href: https://artifacts.apis.io/ieso/packages/ieso-packages.yml
  title: ''
  type: SDKs
  url: packages/ieso-packages.yml
- group: design
  href: https://artifacts.apis.io/ieso/asyncapi/ieso-dispatch-notification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ieso-dispatch-notification-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ieso/well-known/ieso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ieso-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ieso/mcp/ieso-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ieso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ieso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ieso/llms/ieso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ieso-llms.txt
- group: auth
  href: https://artifacts.apis.io/ieso/security/ieso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ieso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ieso/security/ieso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ieso-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ieso/terms/ieso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ieso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ieso/privacy/ieso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ieso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ieso/eligibility/ieso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ieso-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ieso/data-license/ieso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ieso-data-license.yml
created: '2026-07-27'
description: 'The Independent Electricity System Operator (IESO) is the Crown corporation that operates Ontario''s bulk electricity system and administers the province''s wholesale electricity market, balancing supply and demand in real time, running the day-ahead and real-time energy and operating reserve markets, procuring capacity and transmission rights, planning the provincial grid, and delivering the Save on Energy conservation programs. It sits at the top of Canada''s largest provincial electricity value chain — upstream of the licensed local distribution companies that bill retail customers — which is why its API posture splits cleanly in two. Its market and system data surface is genuinely open: a public report repository at reports-public.ieso.ca serves 139 report directories of demand, price, generation-by-fuel, intertie flow, outage, adequacy and settlement data as CSV, XML and XLSX over anonymous HTTPS with no account, key or registration, backed by published XSD schemas and
  a public interface specification. Its programmatic APIs are the opposite: the Axway SecureTransport REST API at reports.ieso.ca/api/v1.4, the SOAP Market Information Management web services, and the Appian-based Online IESO registration, retrofit, dispatch and outage web services are all reserved for registered Ontario market participants with IESO-issued machine accounts. IESO publishes no consumer energy-data API: Ontario''s Green Button mandate (O. Reg. 633/21) binds licensed electricity and gas distributors, not the system operator, so there is no retail usage or billing surface here at all.'
image: https://www.ieso.ca/-/media/Images/IESO/Logo/ieso-logo-lrg.png
layout: provider
modified: '2026-07-27'
name: IESO
nav: Providers
network: true
overview: 'IESO is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Electricity, Energy Markets, and Grid.


  The IESO catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  IESO''s developer surface includes documentation, API reference, support, signup flow, engineering blog, authentication, changelog, and 31 more developer resources.'
random_paper: 32
scopes:
- name: IESO Scopes
  scope_count: 7
  slug: ieso-scopes
  summary_line: 7 scopes · authorizationCode/implicit/password/deviceCode/refreshToken
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.2
      score: 33.0
      weight: 0.15
    base: 43.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.26
  coverage:
    artifact_dirs: 27
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 45.3
    developer_ergonomics: 57.6
    discoverability: 62.5
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.3
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ieso/ieso-2026-08-07T170612.png
security:
- kind: authentication
  name: IESO Authentication
  slug: ieso-authentication
  summary_line: none/http/apiKey/oauth2/openIdConnect · 6 schemes
- kind: domain-security
  name: IESO Domain Security
  slug: ieso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IESO Vulnerability Disclosure
  slug: ieso-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: ieso-dispatch-notification-receiver
  slug: ieso-dispatch-notification-receiver
  url: https://artifacts.apis.io/ieso/skills/ieso-dispatch-notification-receiver.md
- name: ieso-mim-bid-submission
  slug: ieso-mim-bid-submission
  url: https://artifacts.apis.io/ieso/skills/ieso-mim-bid-submission.md
- name: ieso-public-market-data
  slug: ieso-public-market-data
  url: https://artifacts.apis.io/ieso/skills/ieso-public-market-data.md
slug: ieso
tags:
- Energy
- Canada
- Electricity
- Energy Markets
- Grid
- System Operator
- Market Data
- Open Data
- Ontario
- Demand Response
- Renewables
website: https://www.ieso.ca/
---
