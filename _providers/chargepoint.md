---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Retrieve detailed information about ChargePoint charging stations, including location, address, GPS coordinates, power specifications, port counts, pricing, and station model details. Supports filteri
  name: ChargePoint Stations API
  slug: chargepoint-stations-api
- description: Query real-time status of ChargePoint charging station ports. Returns port availability states including AVAILABLE, INUSE, UNREACHABLE, and UNKNOWN with timestamps, enabling applications to display li
  name: ChargePoint Station Status API
  slug: chargepoint-station-status-api
- description: Monitor and control power load at ChargePoint charging stations. Retrieve current load in kilowatts, issue load shedding commands to limit station power by percentage or maximum load for a specified t
  name: ChargePoint Load Management API
  slug: chargepoint-load-management-api
- description: 'Access charging session data for ChargePoint stations, including energy consumed (kWh), session start and end timestamps, session identifiers, and driver information. Supports fleet and home charging '
  name: ChargePoint Charging Sessions API
  slug: chargepoint-charging-sessions-api
- description: Retrieve and manage alarms from ChargePoint charging stations. Returns alarm type, alarm timestamp, and station identifier for the most recent alarm condition. Supports clearing all active alarms on a
  name: ChargePoint Alarms API
  slug: chargepoint-alarms-api
- description: 'Manage and query ChargePoint station groups that organize charging infrastructure by location, fleet, or organizational unit. Retrieve group hierarchies, station rights profiles, and CPN (ChargePoint '
  name: ChargePoint Station Groups API
  slug: chargepoint-station-groups-api
- description: Manage electric vehicle fleet charging through ChargePoint's platform. Access vehicle registration, driver assignment, charging schedules, and fleet-level usage reporting. Integrates with fleet telema
  name: ChargePoint Fleet Management API
  slug: chargepoint-fleet-management-api
artifact_total: 24
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.chargepoint.com/
- group: agent
  href: https://artifacts.apis.io/chargepoint/well-known/chargepoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chargepoint-well-known.yml
- group: other
  href: https://artifacts.apis.io/chargepoint/hosts/chargepoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargepoint-hosts.yml
- group: build
  href: https://artifacts.apis.io/chargepoint/integrations/chargepoint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chargepoint-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chargepoint/vendors/chargepoint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chargepoint-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://na.chargepoint.com/privacy_policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.chargepoint.com/about/media
- group: start
  title: ''
  type: Login
  url: https://partner.chargepoint.com/s/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.chargepoint.com/about/leadership
- group: commercial
  href: https://artifacts.apis.io/chargepoint/plans/chargepoint-plans.yml
  title: ''
  type: Plans
  url: plans/chargepoint-plans.yml
- group: operate
  href: https://artifacts.apis.io/chargepoint/rate-limits/chargepoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chargepoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chargepoint/finops/chargepoint-finops.yml
  title: ''
  type: FinOps
  url: finops/chargepoint-finops.yml
- group: auth
  href: https://artifacts.apis.io/chargepoint/security/chargepoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chargepoint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chargepoint/security/chargepoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargepoint-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chargepoint
- group: company
  title: ''
  type: Website
  url: https://www.chargepoint.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://na.chargepoint.com/terms_web
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chargepoint.com/download-file/chargepoint-api-services-terms-and-conditions-na
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chargepoint.com
- group: other
  title: ''
  type: WSDL
  url: https://webservices.chargepoint.com/cp_api_5.1.wsdl
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chargepoint.com/ref-docs-sec/content/pdfs/4-software/api/cp_api5.1.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://na.chargepoint.com/UI/s3docs/docs/help/SetupWebServicesAPI.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://chargepoint-fleet-telematics.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://www.chargepoint.com/blog
- group: company
  title: ''
  type: Blog
  url: https://www.chargepoint.com/engineering/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chargepoint.com/businesses/software
- group: start
  title: ''
  type: Portal
  url: https://partner.chargepoint.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChargePoint
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/mbillow/python-chargepoint
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/chargepoint
- group: auth
  title: ''
  type: Authentication
  url: https://docs.chargepoint.com
- group: operate
  title: ''
  type: Support
  url: mailto:devsupport@chargepoint.com
- group: commercial
  href: https://artifacts.apis.io/chargepoint/terms/chargepoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargepoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargepoint/eligibility/chargepoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargepoint-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chargepoint/data-license/chargepoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chargepoint-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.statuspage.io/mcp
  - status: 200
    url: https://www.chargepoint.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: ChargePoint operates one of the world's largest EV charging networks, providing a Web Services API for finding stations, checking real-time availability, managing load, initiating and monitoring charging sessions, and accessing usage data for fleet and home charging deployments. The platform supports enterprise fleet electrification through open APIs and 40+ integrations.
features:
- SOAP/WSDL Web Services API v5.1 with WS-Security authentication
- Real-time station availability and status monitoring
- Load management and demand response (shed/clear load commands)
- Charging session data with energy usage and timestamps
- Station alarm monitoring and management
- Fleet management with vehicle and driver assignment
- Station group hierarchy for enterprise deployments
- Open Charge Point Protocol (OCPP) hardware compatibility
- 40+ turnkey integrations including building and energy management systems
- Fleet telematics integration and fuel card system connectivity
- Dynamic pricing controls by driver type, session length, and time-of-use
- 385,000+ activated ports across the ChargePoint network
finops:
- has_sources: true
  method: generated
  name: ChargePoint Finops
  primary_unit: ''
  service_category: Transportation / Energy Infrastructure
  slug: chargepoint-finops
  template: false
image: https://www.chargepoint.com/themes/chargepoint/images/chargepoint-logo.svg
layout: provider
modified: '2026-06-13'
name: ChargePoint
nav: Providers
network: true
overview: 'ChargePoint is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Electric Vehicles, Fleet Management, Energy Management, and Transportation.


  ChargePoint''s developer surface includes documentation, API reference, getting-started guide, engineering blog, developer portal, authentication, support, and 28 more developer resources.'
plans:
- name: ChargePoint Plans
  plan_count: 3
  slug: chargepoint-plans
random_paper: 12
rate_limits:
- limit_count: 1
  name: ChargePoint Rate Limits
  slug: chargepoint-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 32.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chargepoint/chargepoint-2026-06-20T174221.png
security:
- kind: domain-security
  name: ChargePoint Domain Security
  slug: chargepoint-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: ChargePoint Trust Center
  slug: chargepoint-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP
slug: chargepoint
tags:
- EV Charging
- Electric Vehicles
- Fleet Management
- Energy Management
- Transportation
- Mobility
website: https://www.chargepoint.com
---
