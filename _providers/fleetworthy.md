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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Read-only API to retrieve compliance reports and their associated files for your fleet, exposed through the Fleetworthy Compliance API portal (Azure API Management).
  name: Fleetworthy Read Reports API
  slug: fleetworthy-read-reports-api
- description: Create, read, update, and delete asset (vehicle/equipment) information to sync fleet asset data with external systems, exposed through the Fleetworthy Compliance API portal.
  name: Fleetworthy Asset Management API
  slug: fleetworthy-asset-management-api
- description: Create, read, update, and delete driver records and driver compliance data, exposed through the Fleetworthy Compliance API portal.
  name: Fleetworthy Driver Management API
  slug: fleetworthy-driver-management-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/fleetworthy/security/fleetworthy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fleetworthy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fleetworthy/security/fleetworthy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetworthy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetworthy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fleetworthy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fleetworthy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fleetworthy.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fleetworthy.com/
- group: auth
  href: https://artifacts.apis.io/fleetworthy/authentication/fleetworthy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetworthy-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://fleetworthy.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://fleetworthy.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://fleetworthy.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://bestpass01.my.site.com/help/s/?language=en_US
- group: company
  title: ''
  type: Blog
  url: https://fleetworthy.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetworthy.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetworthy.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleetworthy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fleetworthy.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fleetworthy.com/
- group: commercial
  href: https://artifacts.apis.io/fleetworthy/terms/fleetworthy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fleetworthy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fleetworthy/privacy/fleetworthy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fleetworthy-privacy-policy.yml
created: '2026-07-17'
description: Fleetworthy is a North American fleet compliance, safety, and technology company (Madison, WI) that combines the Bestpass, Drivewyze, and related brands into a single integrated platform for commercial trucking fleets. Its products span safety and compliance management (driver and asset compliance with real-time alerts, Driver Qualification File management, DOT audit readiness, IFTA and Form 2290 tax filing), unified toll management with nationwide coverage and dispute resolution, and weigh-station bypass across 925+ inspection sites. Fleetworthy exposes a RESTful Compliance API through an Azure API Management developer portal (developer.fleetworthy.com) with three published APIs — Read Reports, Asset Management, and Driver Management — letting integrators retrieve report data and files and create, read, update, and delete asset and driver records to automate compliance workflows and sync with external systems.
image: https://fleetworthy.com/wp-content/uploads/2024/01/fleetworthy-logo.png
layout: provider
modified: '2026-07-19'
name: Fleetworthy
nav: Providers
network: true
overview: 'Fleetworthy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Compliance, Transportation, and Trucking.


  Fleetworthy''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, pricing, support, and 13 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 34.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetworthy/fleetworthy-2026-07-25T214740.png
security:
- kind: authentication
  name: Fleetworthy Authentication
  slug: fleetworthy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fleetworthy Domain Security
  slug: fleetworthy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fleetworthy Trust Center
  slug: fleetworthy-trust-center
  summary_line: SOC 2, ISO/IEC 27001:2022, PCI DSS v4.0.1
slug: fleetworthy
tags:
- Company
- Fleet Management
- Compliance
- Transportation
- Trucking
- Safety
- Toll Management
- Weigh Station Bypass
- Logistics
website: https://fleetworthy.com/
---
