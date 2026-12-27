---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.pattern.ag/'', ''status'': 301, ''note'': ''declared website redirects to https://earthoptics.com/ — a different registrable domain (pattern.ag -> earthoptics.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/pattern-ag/security/pattern-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pattern-ag-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pattern-ag/llms/pattern-ag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pattern-ag-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.pattern.ag/
- group: other
  title: ''
  type: ParentCompany
  url: https://earthoptics.com/
- group: company
  title: ''
  type: Blog
  url: https://earthoptics.com/news-insights
- group: operate
  title: ''
  type: Support
  url: https://earthoptics.com/contact-us
coverage:
  checked: '2026-08-26'
  detail: Pattern Ag merged into EarthOptics in August 2024 and the brand was retired — https://www.pattern.ag/ now issues an HTTP 301 to www.earthoptics.com, every Pattern Ag deep link 404s, and the company never published a developer portal or API contract under its own domain before the merger.
  evidence:
  - status: 301
    url: https://www.pattern.ag/
  - status: 404
    url: https://www.pattern.ag/about
  - status: 404
    url: https://www.pattern.ag/.well-known/security.txt
  - status: 404
    url: https://www.pattern.ag/openapi.json
  - status: 200
    url: https://www.linkedin.com/company/pattern-ag/
  reason: defunct
  state: none
created: '2026-08-26'
description: Pattern Ag was a predictive-agronomy company founded in 2018 and headquartered in Emeryville, California, that applied DNA sequencing and soil metagenomics to forecast agronomic outcomes twelve months ahead of a growing season. Its Complete Bio and Pattern 360 products profiled the soil microbiome to predict pest, pathogen and nutrient-deficiency pressure, informing crop-protection, seed-selection and fertility decisions for corn and soybean growers, and in 2023 the company announced what it described as the world's largest single-ecosystem metagenomics database. In August 2024 Pattern Ag merged with soil-sensing company EarthOptics; the combined business operates under the EarthOptics name and the Pattern Ag brand has been retired. As of this profile the pattern.ag website issues an HTTP 301 to www.earthoptics.com, every Pattern Ag deep link returns 404, and the Pattern Ag LinkedIn page redirects to an EarthOptics company page. Pattern Ag never published a public developer
  program, API documentation, SDKs or a machine-readable API contract under its own brand, and no Pattern Ag API surface survives. The successor company's private REST API is profiled separately at all/earth-optics.
layout: provider
modified: '2026-08-26'
name: Pattern Ag
nav: Providers
network: true
overview: 'Pattern Ag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Soil, and Soil Biology.


  Pattern Ag''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pattern-ag/pattern-ag-2026-09-02T150916.png
security:
- kind: domain-security
  name: Pattern Ag Domain Security
  slug: pattern-ag-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pattern-ag
tags:
- Company
- Agriculture
- AgTech
- Soil
- Soil Biology
- Metagenomics
- Predictive Agronomy
- Precision Agriculture
- Agronomy
- Soil Health
- Acquired
- Retired Brand
website: https://www.pattern.ag/
---
