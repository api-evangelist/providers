---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Vortexa's energy and freight market data (cargo movements, voyages, vessel availability, onshore inventories, freight pricing, canal transits, reference data and vessel signals), served f
  name: Vortexa Energy Data API
  slug: vortexa-energy-data-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/vortexa/changelog/vortexa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vortexa-changelog.yml
- group: design
  href: https://artifacts.apis.io/vortexa/conventions/vortexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vortexa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vortexa/authentication/vortexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vortexa-authentication.yml
- group: design
  href: https://artifacts.apis.io/vortexa/lifecycle/vortexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vortexa-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vortexa/llms/vortexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vortexa-llms.txt
- group: agent
  href: https://artifacts.apis.io/vortexa/well-known/vortexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vortexa-well-known.yml
- group: other
  href: https://artifacts.apis.io/vortexa/hosts/vortexa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vortexa-hosts.yml
- group: build
  href: https://artifacts.apis.io/vortexa/integrations/vortexa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vortexa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vortexa/vendors/vortexa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vortexa-vendors.yml
- group: build
  href: https://artifacts.apis.io/vortexa/packages/vortexa-packages.yml
  title: ''
  type: Packages
  url: packages/vortexa-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.vortexa.com/press
- group: auth
  href: https://artifacts.apis.io/vortexa/security/vortexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vortexa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vortexa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vortexa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.vortexa.com/product/integrations/energy-data-api-integration
- group: build
  title: ''
  type: SDKs
  url: https://vortechsa.github.io/python-sdk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VorTECHsa
- group: start
  title: ''
  type: Login
  url: https://analytics.vortexa.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vortexa.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.vortexa.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vortexa.com/about/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vortexa/
- group: other
  title: ''
  type: X
  url: https://x.com/Vortexa
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Vortexa
created: '2026-12-24'
description: Vortexa is a London-based energy and freight market intelligence company founded in 2016. It builds energy market data bottom-up, cargo by cargo and vessel by vessel, tracking waterborne flows of crude oil, refined petroleum products, LPG and LNG, along with floating storage, onshore inventories, dark activity and freight rates. Traders, analysts, charterers and shipowners use it through the Vortexa Analytics web platform, an Excel integration, an energy data API and the open-source VortexaSDK Python library.
image: https://images.ctfassets.net/flb0vcva9nx7/2irm82NEZym0A7qFfB2eiS/0b847d99d5754ad1650df02f1c4fd3b1/Oil-tanker-on-water-1200x638-7x4-10__1_.jpg
layout: provider
modified: '2026-12-24'
name: Vortexa
nav: Providers
network: true
overview: 'Vortexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Commodities, Shipping, and Freight.


  Vortexa''s developer surface includes changelog, authentication, documentation, API reference, support, engineering blog, YouTube channel, and 17 more developer resources.'
plans:
- name: Vortexa Plans Pricing
  plan_count: 0
  slug: vortexa-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Vortexa Rate Limits
  slug: vortexa-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vortexa Authentication
  slug: vortexa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vortexa Domain Security
  slug: vortexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vortexa
tags:
- Company
- Energy
- Commodities
- Shipping
- Freight
- Market Data
- Oil and Gas
- Analytics
website: https://www.vortexa.com/
---
