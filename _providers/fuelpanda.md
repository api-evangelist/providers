---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fuelpanda/security/fuelpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuelpanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetpanda.com
- group: start
  title: ''
  type: Login
  url: https://app.fleetpanda.com
- group: company
  title: ''
  type: Blog
  url: https://fleetpanda.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://fleetpanda.freshdesk.com/support/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleetpanda
- group: commercial
  title: ''
  type: Pricing
  url: https://fleetpanda.com/get-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetpanda.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetpanda.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://fleetpanda.com/blog/protecting-what-matters-fleetpanda-achieves-soc-2---type-1-compliance
- group: design
  href: https://artifacts.apis.io/fuelpanda/conformance/fuelpanda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuelpanda-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fuelpanda/well-known/fuelpanda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuelpanda-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fuelpanda/llms/fuelpanda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuelpanda-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fuelpanda/terms/fuelpanda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fuelpanda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fuelpanda/compliance/fuelpanda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fuelpanda-compliance.yml
- group: other
  href: https://artifacts.apis.io/fuelpanda/eligibility/fuelpanda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fuelpanda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fuelpanda/data-license/fuelpanda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fuelpanda-data-license.yml
created: '2026-07-17'
description: FleetPanda is a cloud-based dispatch and delivery platform for fuel distributors, describing itself as "the operating system for fuel distributors." It manages fuel distribution operations across multiple business lines including tank wagon / wet hosing, truck & trailer, transport, lubricants, and propane delivery. The platform provides a dispatch dashboard with real-time driver and inventory visibility, order management, same-day billing and invoicing with auto-BOL linking, automated reconciliation, pricing and fee management, reporting and analytics, an iOS/Android driver app, and a customer portal. FleetPanda is SOC 2 Type 1 compliant and is backed by 500 Global. The company is catalogued in the API Evangelist network; it does not currently publish a public API, developer portal, or SDKs.
image: https://fleetpanda.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: FleetPanda
nav: Providers
network: true
overview: 'FleetPanda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fuel Distribution, Fleet Management, Dispatch, and Delivery Logistics.


  FleetPanda''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 20.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fuelpanda/fuelpanda-2026-07-25T215251.png
security:
- kind: domain-security
  name: FleetPanda Domain Security
  slug: fuelpanda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fuelpanda
tags:
- Company
- Fuel Distribution
- Fleet Management
- Dispatch
- Delivery Logistics
- Energy
- Transportation
- Software-as-a-Service
website: https://fleetpanda.com
---
