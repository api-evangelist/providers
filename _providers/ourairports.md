---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Daily-updated CSV dataset containing information on 85,000+ airports worldwide, including ICAO/IATA codes, coordinates, elevation, type, scheduled service status, and links to official and Wikipedia p
  name: OurAirports Airports Dataset
  slug: ourairports-airports-dataset
- description: Daily-updated CSV dataset describing runway surfaces, dimensions, lighting, and endpoint coordinates for airports in the OurAirports database. Includes both low-end and high-end runway designators wit
  name: OurAirports Runways Dataset
  slug: ourairports-runways-dataset
- description: Daily-updated CSV dataset of radio navigation aids (VOR, NDB, DME, TACAN, VORTAC, and combinations) associated with airports worldwide. Includes frequency, position, power level, usage type, and DME p
  name: OurAirports Navaids Dataset
  slug: ourairports-navaids-dataset
- description: Daily-updated CSV dataset of radio communication frequencies for airports, including tower (TWR), ground (GND), ATIS, UNICOM, and remote communications outlet (RCO) frequencies in megahertz.
  name: OurAirports Airport Frequencies Dataset
  slug: ourairports-airport-frequencies-dataset
- description: Reference CSV dataset of sovereign states and country-like entities used to cross-reference the iso_country field in other OurAirports datasets. Includes ISO 3166-1 alpha-2 codes, continent assignment
  name: OurAirports Countries Dataset
  slug: ourairports-countries-dataset
- description: Reference CSV dataset of high-level administrative subdivisions (states, provinces, territories) used to cross-reference the iso_region field in the airports dataset. Includes ISO 3166-2 codes and loc
  name: OurAirports Regions Dataset
  slug: ourairports-regions-dataset
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/ourairports/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/ourairports/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ourairports/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://ourairports.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/davidmegginson/ourairports-data/issues
- group: auth
  href: https://artifacts.apis.io/ourairports/security/ourairports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ourairports-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ourairports.com/about.html
- group: commercial
  title: ''
  type: License
  url: https://unlicense.org/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/davidmegginson/ourairports-data
- group: build
  title: ''
  type: GitHubPagesData
  url: https://davidmegginson.github.io/ourairports-data/
- group: other
  title: ''
  type: DataDictionary
  url: https://ourairports.com/help/data-dictionary.html
- group: operate
  title: ''
  type: Community
  url: https://ourairports.com
created: '2026-06-13'
description: OurAirports is an open airport data platform maintained by a global community of aviation enthusiasts. It provides a comprehensive, community-maintained database of 85,000+ airports, runways, radio navigation aids (navaids), and communication frequencies worldwide. All data is released to the public domain and is available as daily-updated CSV datasets hosted on GitHub Pages. The platform covers airports of every type — from large commercial hubs to small private airstrips, heliports, seaplane bases, and balloon ports — across every country and territory on Earth.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://ourairports.com/favicon.ico
jsonld:
- class_count: 0
  name: Dataset Context
  property_count: 0
  slug: dataset
layout: provider
modified: '2026-09-16'
name: OurAirports
nav: Providers
network: true
overview: 'OurAirports is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Airports, Open Data, CSV, and Geospatial.


  The OurAirports catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 26
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 14.0
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ourairports/ourairports-2026-06-20T191224.png
security:
- kind: domain-security
  name: OurAirports Domain Security
  slug: ourairports-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ourairports
tags:
- Aviation
- Airports
- Open Data
- CSV
- Geospatial
- Transportation
- Runways
- Navaids
- Public Domain
website: https://ourairports.com
---
