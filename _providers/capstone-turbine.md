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
  href: https://artifacts.apis.io/capstone-turbine/security/capstone-turbine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capstone-turbine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.capstoneenergyplus.com/
- group: company
  title: ''
  type: Blog
  url: https://www.capstoneenergyplus.com/news/blog
- group: operate
  title: ''
  type: Support
  url: https://www.capstoneenergyplus.com/about/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capstoneenergyplus.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capstoneenergyplus.com/site-info/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/capstone-turbine/terms/capstone-turbine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capstone-turbine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capstone-turbine/privacy/capstone-turbine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capstone-turbine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capstone-turbine/eligibility/capstone-turbine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capstone-turbine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/capstone-turbine/data-license/capstone-turbine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capstone-turbine-data-license.yml
created: '2026-07-17'
description: Capstone Turbine Corporation, now operating as Capstone Green Energy (and its operating entity Capstone Energy+), is a California-based manufacturer of low-emission microturbine energy systems founded in 1988. The company designs and builds oil-free, air-bearing microturbines ranging from 65 kW to multi-megawatt configurations for on-site and on-demand power, combined heat and power (CHP), and combined cooling, heat and power (CCHP). Its systems power data centers, microgrids, ports, EV charging, oil and gas operations, critical power, and renewable energy applications. Capstone was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network. It is an industrial energy manufacturer with no public developer API, SDK, or developer portal; this profile captures company identity and public web properties only.
image: https://d1io3yog0oux5.cloudfront.net/_27287bfd6a3ba09cb58a2b5926dfbe2e/capstonegreenenergy/files/images/logo-white.svg
layout: provider
modified: '2026-07-18'
name: Capstone Turbine
nav: Providers
network: true
overview: 'Capstone Turbine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Microturbines, Clean Energy, and Power Generation.


  Capstone Turbine''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capstone-turbine/capstone-turbine-2026-07-25T204436.png
security:
- kind: domain-security
  name: Capstone Turbine Domain Security
  slug: capstone-turbine-domain-security
  summary_line: TLSv1.3 · DMARC
slug: capstone-turbine
tags:
- Company
- Energy
- Microturbines
- Clean Energy
- Power Generation
- Microgrid
- Combined Heat and Power
- Manufacturing
website: https://www.capstoneenergyplus.com/
---
