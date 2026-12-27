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
- group: company
  title: ''
  type: Blog
  url: https://www.urc.com/news
- group: auth
  href: https://artifacts.apis.io/united-refining/security/united-refining-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-refining-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.urc.com
- group: other
  title: ''
  type: Retail Brand
  url: https://www.kwikfill.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-refining-company
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/united-refining/main/json-ld/united-refining-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/united-refining/main/vocabulary/united-refining-vocabulary.yml
created: '2026-03-24'
description: United Refining Company is an independent, integrated petroleum company headquartered in Warren, Pennsylvania. The company owns and operates a petroleum refinery and a network of retail gasoline stations and convenience stores under the Kwik Fill and Country Fair brands in the northeastern United States. United Refining does not offer publicly documented APIs or developer resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-refining.png
jsonld:
- class_count: 0
  name: United Refining Context
  property_count: 13
  slug: united-refining-context
layout: provider
modified: '2026-10-06'
name: United Refining Company
nav: Providers
network: true
overview: 'United Refining Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Petroleum, Refining, Fuel, Retail, and Energy.


  The United Refining Company catalog on APIs.io includes 1 JSON-LD context.


  United Refining Company''s developer surface includes engineering blog and 6 more developer resources.'
press:
- date: ''
  title: Pain at the pumps will ease in a month or two, billionaire ...
  url: https://www.reuters.com/sustainability/climate-energy/pain-pumps-will-ease-month-or-two-billionaire-catsimatidis-says-2026-03-11/
- date: ''
  title: Kwik Fill recognized by Forbes as one of America's Best ...
  url: https://www.wbng.com/2026/02/24/kwik-fill-recognized-by-forbes-one-americas-best-midsized-employers/
- date: ''
  title: United Refining 2026 Company Profile
  url: https://pitchbook.com/profiles/company/94329-01
- date: ''
  title: United Refining Company Hourly Pay in 2026
  url: https://www.payscale.com/research/US/Employer=United_Refining_Company/Hourly_Rate
- date: ''
  title: Manufacturer - 🔥Fueling Growth is almost here! Join Paul ...
  url: https://m.facebook.com/ManufacturerandBusinessAssociation/photos/fueling-growth-is-almost-herejoin-paul-rankin-of-united-refining-company-and-ste/1148620823948063/
random_paper: 24
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/united-refining/united-refining-2026-06-20T200045.png
security:
- kind: domain-security
  name: United Refining Company Domain Security
  slug: united-refining-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: united-refining
tags:
- Petroleum
- Refining
- Fuel
- Retail
- Energy
website: https://www.urc.com
---
