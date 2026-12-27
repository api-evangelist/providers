---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Create and manage shipments and receive status-based data updates, including risk summaries, driver details and next-delivery insights. Marketed as part of Overhaul's tiered API subscription. No publi
  name: Overhaul Shipment API
  slug: overhaul-shipment-api
- description: Real-time tracking across modes and regions using customer-owned IoT devices, loggers, tags and sensors or Overhaul's recommended hardware, returning device status, location and associated shipment de
  name: Overhaul Device API
  slug: overhaul-device-api
- description: Delivers shipment risk events and actionable insight, with configurable alerting driven by thresholds for hot zones and route deviations. Part of Overhaul's tiered API subscription; no public referenc
  name: Overhaul Risk Event API
  slug: overhaul-risk-event-api
- description: Predictive estimated-time-of-arrival service used to identify delivery delays in advance and optimise routing to meet delivery windows. Marketed as a standalone offering rather than part of the tiered
  name: Overhaul ETA API
  slug: overhaul-eta-api
- description: 'Carrier and driver verification and risk-scoring service that lets shippers vet carriers before booking, receive immediate notification when a suspicious driver or carrier is added to a shipment, and '
  name: Overhaul FraudWatch API
  slug: overhaul-fraudwatch-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.over-haul.com/
- group: company
  title: ''
  type: Blog
  url: https://www.over-haul.com/resources?category_equal=%5B%22Blogs%22%5D
- group: operate
  title: ''
  type: Support
  url: https://www.over-haul.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.over-haul.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.over-haul.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.over-haul.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.over-haul.com/product-updates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.over-haul.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.over-haul.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Over-haul
- group: design
  href: https://artifacts.apis.io/overhaul/lifecycle/overhaul-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overhaul-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/overhaul/changelog/overhaul-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/overhaul-changelog.yml
- group: agent
  href: https://artifacts.apis.io/overhaul/llms/overhaul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overhaul-llms.txt
- group: design
  href: https://artifacts.apis.io/overhaul/conformance/overhaul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overhaul-conformance.yml
- group: auth
  href: https://artifacts.apis.io/overhaul/security/overhaul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overhaul-domain-security.yml
- group: build
  href: https://artifacts.apis.io/overhaul/packages/overhaul-packages.yml
  title: ''
  type: Packages
  url: packages/overhaul-packages.yml
- group: commercial
  href: https://artifacts.apis.io/overhaul/terms/overhaul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/overhaul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/overhaul/privacy/overhaul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overhaul-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/overhaul/eligibility/overhaul-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/overhaul-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/overhaul/data-license/overhaul-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/overhaul-data-license.yml
created: '2026-08-02'
description: Overhaul is an Austin, Texas based supply-chain visibility, integrity and risk-management platform founded in 2016 that monitors and protects in-transit cargo for global enterprises across pharmaceuticals and life sciences, consumer electronics, AI hardware, automotive, manufacturing, retail and food and beverage. The platform combines data-agnostic multi-modal tracking (customer-owned or Overhaul-supplied IoT loggers, tags and sensors), real-time risk scoring, cold-chain and compliance monitoring, and a 24/7 global risk operations response capability. Product surfaces include Shipment Manager, Shipment Connect and Shipment Connect Go, Risk Monitor, FraudWatch carrier and driver verification, PartView, VINView, InventoryView, DamageView, Asset Manager, SecureBOL and RiskGPT. Overhaul markets a family of transportation and logistics APIs — Shipment, Device, Risk Event, ETA, and FraudWatch carrier performance and risk scoring — sold as a tiered subscription plus standalone offerings,
  but publishes no public developer portal, OpenAPI definition or self-serve API documentation; API access is provisioned to customers.
image: https://cdn.prod.website-files.com/6949339236f925032ea775ce/697401be90430833dbdb2e13_OG%20-%20B.jpg
layout: provider
modified: '2026-08-02'
name: Overhaul
nav: Providers
network: true
overview: 'Overhaul is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Supply Chain Visibility, Logistics, Transportation, and Cargo Security.


  Overhaul''s developer surface includes engineering blog, support, changelog, and 17 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 23.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/overhaul/overhaul-2026-08-07T191132.png
security:
- kind: authentication
  name: Overhaul Authentication
  slug: overhaul-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Overhaul Domain Security
  slug: overhaul-domain-security
  summary_line: TLSv1.3 · DMARC
slug: overhaul
tags:
- Supply Chain
- Supply Chain Visibility
- Logistics
- Transportation
- Cargo Security
- Risk Management
- Fraud Prevention
- Cold Chain
- IoT
- Track and Trace
- Freight
- Compliance
website: https://www.over-haul.com/
---
