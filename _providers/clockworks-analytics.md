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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Base container of the Clockworks REST API. Serves static asset information — clients, buildings, building types and variables, equipment, equipment classes / types / variables, points, point class
  name: Clockworks Base API
  slug: clockworks-base-api
- description: The core-diag container. POST /diagnostics returns the diagnostic records produced by the Clockworks analysis engine for a set of client IDs, building IDs, a date range and an analysis interval, inclu
  name: Clockworks Diagnostics API
  slug: clockworks-diagnostics-api
- description: The core-kpis container. POST /AggregatedData accepts a Kusto Query Language (KQL) expression plus a dataset list and returns server-side aggregated results across the Clockworks datasets (Diagnostics
  name: Clockworks Key Performance Indicators API
  slug: clockworks-key-performance-indicators-api
- description: The workorders container. Carries the Task records Clockworks users create from diagnostic results and synchronizes them to work orders in a CMMS. Uses a bearer token obtained from POST /workorders/au
  name: Clockworks Work Orders API
  slug: clockworks-work-orders-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://clockworksanalytics.com/feed/
- group: company
  title: ''
  type: Website
  url: https://clockworksanalytics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clockworks.developer.azure-api.net/
- group: docs
  title: ''
  type: Documentation
  url: https://cw.clockworksanalytics.com/APIDocumentation.aspx
- group: docs
  title: ''
  type: APIReference
  url: https://cw.clockworksanalytics.com/APIDocumentation.aspx
- group: start
  title: ''
  type: GettingStarted
  url: https://clockworksanalytics.atlassian.net/wiki/spaces/ClockworksAnalyticsUM/pages/5742297089/CMMS+Integration+Developer+Guide+version+2
- group: operate
  title: ''
  type: Support
  url: https://kgsbuildings.atlassian.net/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://clockworksanalytics.com/blog/
- group: start
  title: ''
  type: Login
  url: https://portal.clockworksanalytics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clockworksanalytics.com/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clockworksanalytics.com/website-terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clockworksanalytics.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://clockworksanalytics.com/product-updates/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clockworksanalytics.com/
- group: auth
  href: https://artifacts.apis.io/clockworks-analytics/security/clockworks-analytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clockworks-analytics-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/clockworks-analytics/changelog/clockworks-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clockworks-analytics-changelog.yml
- group: auth
  href: https://artifacts.apis.io/clockworks-analytics/authentication/clockworks-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clockworks-analytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/clockworks-analytics/conventions/clockworks-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clockworks-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/clockworks-analytics/lifecycle/clockworks-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clockworks-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clockworks-analytics/conformance/clockworks-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clockworks-analytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/clockworks-analytics/data-model/clockworks-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clockworks-analytics-data-model.yml
- group: start
  href: https://artifacts.apis.io/clockworks-analytics/sandbox/clockworks-analytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clockworks-analytics-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clockworks-analytics/security/clockworks-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockworks-analytics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clockworks-analytics/llms/clockworks-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clockworks-analytics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clockworks-analytics/terms/clockworks-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clockworks-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clockworks-analytics/privacy/clockworks-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clockworks-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clockworks-analytics/eligibility/clockworks-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clockworks-analytics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clockworks-analytics/ai-preferences/clockworks-analytics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clockworks-analytics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clockworks-analytics/data-license/clockworks-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clockworks-analytics-data-license.yml
created: '2026-08-09'
description: Clockworks Analytics is a Boston-area building-analytics company whose cloud platform performs automated fault detection and diagnostics (FDD) on HVAC and building systems. It ingests interval data from Building Management Systems through the Clockworks Connect gateway, runs a curated library of root-cause diagnostics, and quantifies each performance issue by avoidable energy cost plus energy, comfort and maintenance priority on a 0-10 scale. Its public REST API is delivered through Azure API Management on rest.buildingsapi.net as four containers — core-base (clients, buildings, equipment, points, users), core-diag (diagnostic records), core-kpis (KQL-driven aggregated datasets) and workorders (Tasks / CMMS work-order sync) — and is documented publicly at cw.clockworksanalytics.com plus a public Confluence developer guide set for CMMS and KPI integration.
image: https://clockworksanalytics.com/wp-content/themes/Clockworks/images/clockworks-logo.svg
layout: provider
modified: '2026-10-06'
name: Clockworks Analytics
nav: Providers
network: true
overview: 'Clockworks Analytics is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Building Analytics, Fault Detection and Diagnostics, HVAC, and Energy Management.


  Clockworks Analytics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 22 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.2
      score: 20.6
      weight: 0.15
    base: 35.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 36.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clockworks-analytics/clockworks-analytics-2026-09-02T145108.png
security:
- kind: authentication
  name: Clockworks Analytics Authentication
  slug: clockworks-analytics-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Clockworks Analytics Domain Security
  slug: clockworks-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clockworks Analytics Trust Center
  slug: clockworks-analytics-trust-center
  summary_line: trust center published
slug: clockworks-analytics
tags:
- Company
- Building Analytics
- Fault Detection and Diagnostics
- HVAC
- Energy Management
- Facilities Management
- Smart Buildings
- CMMS Integration
- Analytics
- IoT
website: https://clockworksanalytics.com/
---
