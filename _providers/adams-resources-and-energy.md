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
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/adams-resources-and-energy/security/adams-resources-and-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adams-resources-and-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adams-resources-and-energy/llms/adams-resources-and-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adams-resources-and-energy-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.adamsresources.com
- group: operate
  title: ''
  type: Contact
  url: https://www.adamsresources.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adams-resources-&-energy-inc
coverage:
  checked: '2026-08-30'
  detail: Adams Resources & Energy is a crude oil marketing, trucking, terminalling and pipeline operator whose entire public surface is an 11-page Squarespace corporate and investor- relations site; there is no api. or developer. subdomain (both fail to resolve), no /openapi.json, /swagger.json, /api-docs, /docs or /graphql, no GitHub organization, and every /.well-known/ path including agent-card.json returns an honest 404.
  evidence:
  - status: 404
    url: https://www.adamsresources.com/openapi.json
  - status: 404
    url: https://www.adamsresources.com/.well-known/agent-card.json
  - status: 0
    url: https://api.adamsresources.com/
  - status: 200
    url: https://www.adamsresources.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: Adams Resources & Energy is a diversified energy company engaged in the marketing, transportation, terminalling, and storage of crude oil and other related petroleum products in select markets across the United States. Through its subsidiaries GulfMark Energy, Firebird Bulk Carriers, Phoenix Oil, and Victoria Express Pipeline, the company purchases approximately 90,000 barrels per day at the wellhead and operates over 260 tractor-trailers and 112 pipeline inventory locations. Adams Resources & Energy serves multiple U.S. petroleum basins including the Gulf Coast, Eagle Ford Shale, Permian Basin, Bakken Shale, and Michigan, with over $1 billion in annual revenues and 400+ employees.
features:
- description: Purchases and markets crude oil at the wellhead across multiple U.S. petroleum basins including the Gulf Coast, Eagle Ford Shale, Permian Basin, Bakken Shale, and Michigan.
  name: Crude Oil Marketing
- description: Operates a fleet of over 260 tractor-trailers for the physical transportation of crude oil and petroleum products across the United States.
  name: Crude Oil Transportation
- description: Provides terminalling and storage services with approximately 425,000 barrels of capacity across dock facilities and 112 pipeline inventory locations.
  name: Crude Oil Terminalling And Storage
- description: Through Firebird Bulk Carriers, provides bulk liquid transportation services for liquid chemicals and dry bulk commodities.
  name: Specialty Chemical Transportation
- description: Through Phoenix Oil, provides recycling and repurposing services for off-spec fuels, lubricants, and chemicals.
  name: Off-Spec Fuel Recycling
- description: Through Victoria Express Pipeline, operates pipeline infrastructure for crude oil transportation and delivery.
  name: Pipeline Operations
image: https://www.adamsresources.com/favicon.ico
layout: provider
modified: '2026-08-30'
name: Adams Resources & Energy
nav: Providers
network: true
overview: Adams Resources & Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Crude Oil, Transportation, and Logistics.
press:
- date: ''
  title: ADAMS RESOURCES & ENERGY, INC. ANNOUNCES ...
  url: https://www.prnewswire.com/news-releases/adams-resources--energy-inc-announces-acquisition-of-land-for-phoenix-oil-relocation-and-expansion-301816578.html
- date: ''
  title: Jim Simons Adds Adams Resources & Energy Inc to Portfolio
  url: https://www.gurufocus.com/news/2325226/jim-simons-adds-adams-resources-energy-inc-to-portfolio?mobile=true
- date: ''
  title: Locke Lord Advises Adams Resources in $138.9 Million ...
  url: https://www.troutman.com/experience/locke-lord-advises-adams-resources-in-dollar1389-million-take-private-acquisition-by-affiliate-of-tres-energy/
- date: ''
  title: Agreement and Plan of Merger by and among Adams ...
  url: https://www.sec.gov/Archives/edgar/data/2178/000000217824000090/a4q2024_ex21xmergeragreeme.htm
- date: ''
  title: An Affiliate of Tres Energy LLC to Acquire Adams ...
  url: https://www.kslaw.com/news-and-insights/an-affiliate-of-tres-energy-llc-to-acquire-adams-resources-energy-inc-in-take-private-transaction
random_paper: 37
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adams-resources-and-energy/adams-resources-and-energy-2026-06-20T164525.png
security:
- kind: domain-security
  name: Adams Resources & Energy Domain Security
  slug: adams-resources-and-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adams-resources-and-energy
tags:
- Energy
- Oil and Gas
- Crude Oil
- Transportation
- Logistics
- Midstream
- Petroleum
use_cases:
- description: Energy producers and exploration companies can sell crude oil at the wellhead to Adams Resources for marketing and distribution across multiple U.S. basins.
  name: Wellhead Crude Oil Purchase And Sale
- description: Refiners and end-users can contract Adams Resources for the transportation and delivery of crude oil from production sites to refineries or storage facilities.
  name: Crude Oil Logistics And Delivery
- description: Companies requiring temporary or long-term storage of crude oil and petroleum products can utilize Adams Resources terminalling capabilities.
  name: Petroleum Product Storage
- description: Chemical manufacturers and distributors can use Firebird Bulk Carriers for the safe transportation of liquid chemicals and dry bulk materials.
  name: Specialty Chemical Bulk Transport
- description: Refineries and industrial facilities can use Phoenix Oil services to recycle or repurpose off-spec fuels and lubricants rather than disposal.
  name: Off-Spec Fuel Management
website: https://www.adamsresources.com
---
