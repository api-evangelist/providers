---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for automated queries against STATcube data cubes. Requires an API key available only to STATcube subscribers; the technical description is the software manufacturer's (WingArc SuperSTAR) Ope
  name: STATcube Open Data API
  slug: statcube-open-data-api
- description: 'Open data catalog of Statistik Austria: datasets published as CSV with per-dataset JSON metadata served at data.statistik.gv.at/ogd/json?dataset=<id>, usable without restriction for personal and comme'
  name: Statistik Austria Open Government Data
  slug: open-government-data
- description: GeoServer OGC services publishing Austrian regional classification boundaries (municipalities, districts, labour market districts, statistical units) as WMS 1.3.0 layers and WFS 2.0.0 feature types.
  name: Statistik Austria open.data Regional Classifications (WMS/WFS)
  slug: geodata-ogc
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/statistik-at/plans/statistik-at-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statistik-at-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/statistik-at/authentication/statistik-at-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statistik-at-authentication.yml
- group: design
  href: https://artifacts.apis.io/statistik-at/conformance/statistik-at-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statistik-at-conformance.yml
- group: other
  href: https://artifacts.apis.io/statistik-at/hosts/statistik-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statistik-at-hosts.yml
- group: build
  href: https://artifacts.apis.io/statistik-at/packages/statistik-at-packages.yml
  title: ''
  type: SDKs
  url: packages/statistik-at-packages.yml
- group: build
  href: https://artifacts.apis.io/statistik-at/packages/statistik-at-packages.yml
  title: ''
  type: Packages
  url: packages/statistik-at-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.statistik.at
- group: auth
  href: https://artifacts.apis.io/statistik-at/security/statistik-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statistik-at-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.statistik.at/
- group: docs
  title: ''
  type: Documentation
  url: https://www.statistik.at/en/services/tools/data-access/open-data
- group: commercial
  title: ''
  type: Pricing
  url: https://www.statistik.at/en/databases/statcube-statistical-database/subscription-access
- group: start
  title: ''
  type: SignUp
  url: https://www.statistik.at/PortalAdminSelfregistration/start.jsp?formSprache=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/statistikat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statistik.at/en/databases/statcube-statistical-database/legal-points
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statistik.at/en/about-us/responsibilities-and-principles/legal-basis/data-protection-information
created: '2026-11-11'
description: Statistik Austria (Bundesanstalt Statistik Österreich) is the Austrian federal statistics office, producing official statistics on population, labour market, economy, trade, energy, agriculture and tourism. It publishes machine-readable Open Government Data at data.statistik.gv.at (CSV datasets with JSON metadata, mirrored weekly to data.gv.at and data.europa.eu), OGC WMS/WFS geodata services for Austrian regional boundaries, and the STATcube statistical database, whose Open Data API (a WingArc SuperSTAR product) is available to paying subscribers with an API key.
image: https://www.statistik.at/fileadmin/extensions/images/statistikAustria_twittercard.jpg
layout: provider
modified: '2026-11-11'
name: Statistik Austria
nav: Providers
network: true
overview: 'Statistik Austria is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Official Statistics, Government, Open Data, and Austria.


  Statistik Austria''s developer surface includes authentication, documentation, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Statistik Austria Plans Pricing
  plan_count: 11
  slug: statistik-at-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Statistik Austria Rate Limits
  slug: statistik-at-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Statistik Austria Authentication
  slug: statistik-at-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Statistik Austria Domain Security
  slug: statistik-at-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: statistik-at
tags:
- Company
- Official Statistics
- Government
- Open Data
- Austria
- Statistics
- Geospatial
- OGC
website: https://www.statistik.at
---
