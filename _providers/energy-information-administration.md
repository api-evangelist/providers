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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Energy Information Administration Agentic Access
  operation_count: 13
  slug: energy-information-administration-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: CO2 emissions aggregates by state and sector.
  name: Energy Information Administration CO2 Emissions API
  slug: energy-information-administration-co2-emissions-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Coal production, shipments, consumption, and trade data.
  name: Energy Information Administration Coal API
  slug: energy-information-administration-coal-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Browse the API tree to discover available routes, facets, and metadata.
  name: Energy Information Administration Discovery API
  slug: energy-information-administration-discovery-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Electricity generation, retail sales, and balancing authority data.
  name: Energy Information Administration Electricity API
  slug: energy-information-administration-electricity-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: International energy statistics and projections.
  name: Energy Information Administration International API
  slug: energy-information-administration-international-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Natural gas production, prices, storage, and trade data.
  name: Energy Information Administration Natural Gas API
  slug: energy-information-administration-natural-gas-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Nuclear plant generator outage data.
  name: Energy Information Administration Nuclear API
  slug: energy-information-administration-nuclear-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Crude oil reserves, refining, consumption, and stocks data.
  name: Energy Information Administration Petroleum API
  slug: energy-information-administration-petroleum-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: State Energy Data System.
  name: Energy Information Administration SEDS API
  slug: energy-information-administration-seds-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Comprehensive energy summaries across all sources.
  name: Energy Information Administration Total Energy API
  slug: energy-information-administration-total-energy-api
artifact_total: 28
collections:
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions API
  slug: open-energy-information-administration-co2-emissions-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Coal API
  slug: open-energy-information-administration-coal-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Discovery API
  slug: open-energy-information-administration-discovery-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Electricity API
  slug: open-energy-information-administration-electricity-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions International API
  slug: open-energy-information-administration-international-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Natural Gas API
  slug: open-energy-information-administration-natural-gas-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Nuclear API
  slug: open-energy-information-administration-nuclear-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data API
  slug: open-energy-information-administration-open-data-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Petroleum API
  slug: open-energy-information-administration-petroleum-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions SEDS API
  slug: open-energy-information-administration-seds-api
- collection_type: open
  name: U.S. Energy Information Administration Open Data CO2 Emissions Total Energy API
  slug: open-energy-information-administration-total-energy-api
common:
- group: other
  href: https://artifacts.apis.io/energy-information-administration/capabilities/energy-information-administration-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/energy-information-administration-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/energy-information-administration/plans/energy-information-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/energy-information-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/energy-information-administration/rate-limits/energy-information-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energy-information-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/energy-information-administration/finops/energy-information-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/energy-information-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/energy-information-administration/agentic-access/energy-information-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/energy-information-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/energy-information-administration/security/energy-information-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energy-information-administration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/energy-information-administration/authentication/energy-information-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energy-information-administration-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eiagov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-energy-information-administration
- group: company
  title: ''
  type: Website
  url: https://www.eia.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/opendata/
- group: other
  title: ''
  type: API Browser
  url: https://www.eia.gov/opendata/browser/
- group: start
  title: ''
  type: Signup
  url: https://www.eia.gov/opendata/register.php
- group: other
  title: ''
  type: Bulk Downloads
  url: https://www.eia.gov/opendata/bulkfiles.php
- group: other
  title: ''
  type: Excel Add-in
  url: https://www.eia.gov/opendata/excel/
- group: company
  title: ''
  type: Blog
  url: https://www.eia.gov/rss/todayinenergy.xml
created: '2024-12-03'
description: The U.S. Energy Information Administration (EIA) is committed to its free and open data by making it available through an Application Programming Interface (API) and its open data tools. The EIA Open Data API v2 is multi-faceted and contains time-series datasets organized by the main energy categories, including electricity, natural gas, petroleum, coal, nuclear, renewables, total energy, international energy statistics, the State Energy Data System (SEDS), and CO2 emissions aggregates.
finops:
- has_sources: false
  method: generated
  name: Energy Information Administration Finops
  primary_unit: request
  service_category: API
  slug: energy-information-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/energy-information-administration.png
layout: provider
modified: '2026-05-19'
name: Energy Information Administration
nav: Providers
network: true
overview: 'Energy Information Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including CO2 Emissions API, Coal API, Discovery API, and 7 more. Tagged areas include Energy, Federal Government, and Open Data.


  The Energy Information Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  Energy Information Administration''s developer surface includes authentication, documentation, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: Energy Information Administration Plans Pricing
  plan_count: 3
  slug: energy-information-administration-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Energy Information Administration Rate Limits
  slug: energy-information-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Energy Information Administration API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: energy-information-administration-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 23.8
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/energy-information-administration/energy-information-administration-2026-06-20T180702.png
security:
- kind: authentication
  name: Energy Information Administration Authentication
  slug: energy-information-administration-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Energy Information Administration Domain Security
  slug: energy-information-administration-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: energy-information-administration
tags:
- Energy
- Federal Government
- Open Data
website: https://www.eia.gov
---
