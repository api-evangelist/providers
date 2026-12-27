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
api_count: 0
artifact_total: 2
common:
- group: other
  title: Lyten
  type: ParentCompany
  url: https://apis.io/providers/lyten/
- group: auth
  href: https://artifacts.apis.io/northvolt/security/northvolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northvolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northvolt.com/
- group: company
  title: ''
  type: About
  url: https://northvolt.com/about/
- group: company
  title: ''
  type: Blog
  url: https://northvolt.com/news/
- group: company
  title: ''
  type: PressRoom
  url: https://northvolt.com/press-resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/northvolt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northvolt.com/articles/privacy/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://northvolt.com/articles/code-of-conduct/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/northvolt_stock/
- group: build
  href: https://artifacts.apis.io/northvolt/packages/northvolt-packages.yml
  title: ''
  type: Packages
  url: packages/northvolt-packages.yml
- group: auth
  href: https://artifacts.apis.io/northvolt/security/northvolt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/northvolt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/northvolt/security/northvolt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/northvolt-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/northvolt/lifecycle/northvolt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northvolt-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/northvolt/llms/northvolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northvolt-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Northvolt AB filed for bankruptcy on 12 March 2025 and its Swedish, German and Polish assets were sold to Lyten during 2025; northvolt.com is now a frozen Gatsby archive whose latest news item is dated 30 January 2025, and api.northvolt.com -- the only host the company ever named that looks like an API host -- still resolves to a CloudFront distribution but returns HTTP 502 "Failed to contact the origin" on every path.
  evidence:
  - status: 502
    url: https://api.northvolt.com/openapi.json
  - status: 502
    url: https://api.northvolt.com/
  - status: 200
    url: https://northvolt.com/news/
  reason: defunct
  state: none
created: '2026-08-26'
description: Northvolt AB is a Swedish lithium-ion battery developer and manufacturer, founded in Stockholm in 2016, that built and operated the Northvolt Ett gigafactory in Skelleftea and the Northvolt Labs R&D and qualification campus in Vasteras, with further sites in Heide (Germany), Gdansk (Poland) and Montreal (Canada). Its product line covered lithium-ion, sodium-ion and lithium-metal cells, the Voltpack Core and Voltpack Mobile System battery energy storage systems, the Revolt battery recycling operation, and a Connected Battery telemetry and fleet-management service. Northvolt AB filed for bankruptcy in Sweden on 12 March 2025; through 2025 its remaining assets in Sweden, Germany and Poland were acquired by Lyten. The company never published a public developer program, API reference or machine-readable API contract; its only named developer-facing surface, api.northvolt.com, no longer has a reachable origin.
image: https://northvolt.com/icons/icon-512x512.png
layout: provider
modified: '2026-08-26'
name: Northvolt
nav: Providers
network: true
overview: 'Northvolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Manufacturing, and Electric Vehicles.


  Northvolt''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northvolt/northvolt-2026-09-02T150802.png
security:
- kind: domain-security
  name: Northvolt Domain Security
  slug: northvolt-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Northvolt Vulnerability Disclosure
  slug: northvolt-vulnerability-disclosure
  summary_line: no policy recorded
slug: northvolt
tags:
- Company
- Batteries
- Energy Storage
- Manufacturing
- Electric Vehicles
- Recycling
- Sustainability
- Industrial
- Energy
- Sweden
website: https://northvolt.com/
---
