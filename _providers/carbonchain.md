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
- group: auth
  href: https://artifacts.apis.io/carbonchain/security/carbonchain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carbonchain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/carbonchain/security/carbonchain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonchain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carbonchain.com
- group: other
  title: ''
  type: Platform
  url: https://platform.carbonchain.io
- group: company
  title: ''
  type: About
  url: https://www.carbonchain.com/about
- group: other
  title: ''
  type: Measure
  url: https://www.carbonchain.com/measure
- group: other
  title: ''
  type: Comply
  url: https://www.carbonchain.com/product-releases/carbonchain-comply
- group: other
  title: ''
  type: ProcurementSolution
  url: https://www.carbonchain.com/solutions/carbonchain-for-procurement
- group: commercial
  title: ''
  type: CostReductionSolution
  url: https://www.carbonchain.com/solutions/cost-reduction
- group: company
  title: ''
  type: Blog
  url: https://www.carbonchain.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CarbonChain
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/carbonchain-io
- group: other
  href: https://artifacts.apis.io/carbonchain/compliance/carbonchain-compliance.yml
  title: ''
  type: Attestations
  url: compliance/carbonchain-compliance.yml
created: '2026-05-25'
description: CarbonChain is a London- and New York-based carbon accounting platform founded in 2019 that is purpose-built for the highest-emitting, hardest-to- track commodity supply chains — metals and mining, energy, manufacturing, and agriculture. Its AI-assisted platform builds asset- and transaction- level emissions pictures using activity-based emission factors, and packages those calculations into modules for supply-chain emissions, corporate carbon footprints (Scope 1, 2, 3), product carbon footprints, scenario analysis, and regulatory compliance. The flagship CarbonChain Comply release ships a Carbon Reporting Hub aligned with EU CSRD, UK SECR, US SEC, and CDP, along with EU/UK CBAM declaration validation, automated CBAM XML generation, and a Supplier Engagement Module for collecting and validating supplier emissions data. CarbonChain Connect links producers and importers through shared installation-level CBAM infrastructure. The company is a CDP Accredited Provider (2024), is ISO
  27001 certified, and is backed by Y Combinator, Union Square Ventures, Voyager VC, and Aera VC, with $10M Series A funding (2023). CarbonChain serves manufacturers, commodity traders, banks, and procurement teams, and offers system-to-system API integration for delivering activity data in and pulling gold-standard emissions calculations out — but it does not publish a public developer portal, OpenAPI specification, SDK, or open-source client library. API access is offered as part of customer integration projects rather than as a self-serve developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbonchain.png
layout: provider
modified: '2026-05-25'
name: CarbonChain
nav: Providers
network: true
overview: 'CarbonChain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Accounting, Emissions Tracking, Supply Chain, Heavy Industry, and Commodities.


  CarbonChain''s developer surface includes engineering blog, GitHub presence, and 11 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbonchain/carbonchain-2026-06-20T173952.png
security:
- kind: domain-security
  name: CarbonChain Domain Security
  slug: carbonchain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CarbonChain Trust Center
  slug: carbonchain-trust-center
  summary_line: SOC 2, ISO 27001
slug: carbonchain
tags:
- Carbon Accounting
- Emissions Tracking
- Supply Chain
- Heavy Industry
- Commodities
- Metals And Mining
- Manufacturing
- CBAM
- Scope 3 Emissions
- Product Carbon Footprint
- Sustainability
- ESG
- Climate
- Regulatory Compliance
- CSRD
- CDP
website: https://www.carbonchain.com
---
