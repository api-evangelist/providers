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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/puget-energy/security/puget-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puget-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/puget-energy
- group: company
  title: ''
  type: Website
  url: https://www.pse.com
- group: other
  title: ''
  type: Corporate
  url: https://www.pugetenergy.com
created: '2026-03-24'
description: Puget Energy is the parent company of Puget Sound Energy (PSE), a regulated electric and natural gas utility serving customers across Washington state. Headquartered in Bellevue, Washington, the company provides electricity and natural gas service, energy efficiency programs, outage management, and customer billing services. No public developer APIs or developer portal have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/puget-energy.png
layout: provider
modified: '2026-04-28'
name: Puget Energy
nav: Providers
network: true
overview: Puget Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electric Utility, Natural Gas, and Pacific Northwest.
press:
- date: ''
  title: Newsroom
  url: https://perkinscoie.com/newsroom
- date: ''
  title: Puget Energy seeks $1.5B multiyear rate plan for power ...
  url: https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/03/puget-energy-seeks-1-5-b-multiyear-rate-plan-for-power-costs-clean-energy
- date: ''
  title: Annual Report for Fiscal Year Ending December 31, 2025 ...
  url: https://www.publicnow.com/view/1EEC60760BF05D128FB02C96D63BD64936E0D1CA
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/81100/000108539220000003/psd-20191231.htm
- date: ''
  title: SUSTAINABILITY REPORT
  url: https://www.pse.com/-/media/PDFs/Sustainability/2025_PSERY24SustainabilityReport.pdf
random_paper: 4
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/puget-energy/puget-energy-2026-06-20T192252.png
security:
- kind: domain-security
  name: Puget Energy Domain Security
  slug: puget-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: puget-energy
tags:
- Energy
- Electric Utility
- Natural Gas
- Pacific Northwest
website: https://www.pse.com
---
