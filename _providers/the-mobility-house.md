---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Two-way WebSocket-Secure interface between ChargePilot (acting as the Charging Management System, CMS) and an upstream Depot Management, Fleet Management or ITCS system, implemented against the VDV 46
  name: ChargePilot VDV 463 Interface
  slug: the-mobility-house-chargepilot-vdv-463
- description: Outbound cloud-to-cloud push of billing-relevant charging session records. On completion of a charging session ChargePilot POSTs a JSON payload over HTTPS to a customer-supplied endpoint, batched by d
  name: ChargePilot Charging Data Push-API
  slug: the-mobility-house-chargepilot-charging-data-push-api
artifact_total: 8
asyncapis:
- description: ''
  name: The Mobility House Webhooks
  slug: the-mobility-house-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.mobilityhouse.com/int_en/
- group: docs
  title: ''
  type: Documentation
  url: https://tmh-help.freshdesk.com/en/support/solutions/203000060458
- group: docs
  title: ''
  type: APIReference
  url: https://vdv-docs.tmh.energy/
- group: start
  title: ''
  type: GettingStarted
  url: https://vdv-docs.tmh.energy/initial-connection/initial-connection/
- group: operate
  title: ''
  type: Support
  url: https://tmh-help.freshdesk.com/en/support/home
- group: operate
  title: ''
  type: HelpCenter
  url: https://tmh-help.freshdesk.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.mobilityhouse.com/int_en/unser-unternehmen/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobilityhouse
- group: start
  title: ''
  type: SignUp
  url: https://www.mobilityhouse.com/int_en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mobilityhouse.com/int_en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobilityhouse.com/int_en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tmh.energy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mobilityhouse.com/int_en/chargepilot/product-updates
- group: agent
  href: https://artifacts.apis.io/the-mobility-house/llms/the-mobility-house-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-mobility-house-llms.txt
- group: build
  href: https://artifacts.apis.io/the-mobility-house/packages/the-mobility-house-packages.yml
  title: ''
  type: Packages
  url: packages/the-mobility-house-packages.yml
- group: build
  href: https://artifacts.apis.io/the-mobility-house/packages/the-mobility-house-packages.yml
  title: ''
  type: SDKs
  url: packages/the-mobility-house-packages.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/asyncapi/the-mobility-house-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/the-mobility-house-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/the-mobility-house/authentication/the-mobility-house-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-mobility-house-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/errors/the-mobility-house-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-mobility-house-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/conventions/the-mobility-house-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-mobility-house-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/conventions/the-mobility-house-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-mobility-house-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/conformance/the-mobility-house-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-mobility-house-conformance.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/lifecycle/the-mobility-house-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-mobility-house-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-mobility-house/data-model/the-mobility-house-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-mobility-house-data-model.yml
- group: operate
  href: https://artifacts.apis.io/the-mobility-house/changelog/the-mobility-house-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/the-mobility-house-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/the-mobility-house/plans/the-mobility-house-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-mobility-house-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-mobility-house/rate-limits/the-mobility-house-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-mobility-house-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/the-mobility-house/security/the-mobility-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-mobility-house-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/the-mobility-house/terms/the-mobility-house-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-mobility-house-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-mobility-house/privacy/the-mobility-house-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-mobility-house-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-mobility-house/eligibility/the-mobility-house-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-mobility-house-eligibility.yml
created: '2026-08-30'
description: 'The Mobility House (TMH) is a Munich-headquartered electric-mobility and energy technology company, founded in 2009, with offices in Zurich, Montreal, Paris, Singapore and Belmont (USA). Its ChargePilot smart charging and energy management system pairs an on-site controller with a cloud dashboard to run dynamic load management across mixed-vendor AC and DC charging infrastructure, and its Vehicle-to-Grid (V2G) platform markets electric-vehicle battery capacity into energy and grid-balancing markets. ChargePilot integrates with third-party systems over open, standards-based interfaces rather than a public REST developer program: OCPP to charging stations, a VDV 463 WebSocket interface to depot and fleet management systems, a Modbus TCP/IP server for building and site energy management systems, and an outbound Charging Data Push-API that delivers completed charging sessions as JSON to a customer endpoint.'
finops:
- has_sources: true
  method: derived
  name: The Mobility House Finops
  primary_unit: ''
  service_category: ''
  slug: the-mobility-house-finops
  template: true
image: https://cdn-website.mobilityhouse.com/Open-Graph-Image_575018da3f191243c105ceb22aba34e4.png
layout: provider
modified: '2026-08-30'
name: The Mobility House
nav: Providers
network: true
overview: 'The Mobility House is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Vehicles, EV Charging, and Smart Charging.


  The The Mobility House catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  The Mobility House''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 24 more developer resources.'
plans:
- name: The Mobility House Plans Pricing
  plan_count: 0
  slug: the-mobility-house-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: The Mobility House Rate Limits
  slug: the-mobility-house-rate-limits
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 44.0
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/the-mobility-house/the-mobility-house-2026-09-02T163358.png
security:
- kind: authentication
  name: The Mobility House Authentication
  slug: the-mobility-house-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: The Mobility House Domain Security
  slug: the-mobility-house-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-mobility-house
tags:
- Company
- Energy
- Electric Vehicles
- EV Charging
- Smart Charging
- Energy Management
- Vehicle-to-Grid
- Load Management
- Fleet Management
- OCPP
- VDV 463
- Modbus
- Germany
website: https://www.mobilityhouse.com/int_en/
---
