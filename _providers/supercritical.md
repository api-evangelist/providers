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
  href: https://artifacts.apis.io/supercritical/security/supercritical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercritical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gosupercritical.com
- group: company
  title: ''
  type: About
  url: https://gosupercritical.com/about-us
- group: other
  title: ''
  type: CarbonRemoval
  url: https://gosupercritical.com/carbon-removal
- group: other
  title: ''
  type: ForBuyers
  url: https://gosupercritical.com/for-buyers
- group: other
  title: ''
  type: ForSuppliers
  url: https://gosupercritical.com/for-suppliers
- group: other
  title: ''
  type: Marketplace
  url: https://climate.gosupercritical.com/marketplace/
- group: other
  title: ''
  type: Resources
  url: https://gosupercritical.com/resources
- group: company
  title: ''
  type: Blog
  url: https://gosupercritical.com/blog
- group: company
  title: ''
  type: Careers
  url: https://gosupercritical.com/jobs
- group: operate
  title: ''
  type: Contact
  url: https://gosupercritical.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gosupercritical
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/supercritical
- group: other
  title: ''
  type: CDRfyi
  url: https://www.cdr.fyi/marketplace/supercritical
created: '2026-05-24'
description: Supercritical is a London-based carbon removal marketplace founded in 2021 by Michelle You and Aaron Randall, the team behind Songkick. The company builds the market infrastructure that turns carbon dioxide removal (CDR) commitments into delivered tonnes, connecting corporate buyers with vetted suppliers of durable, engineered, and nature-engineered carbon removal. Supercritical's marketplace covers the major durable CDR pathways — biochar, BECCS, enhanced weathering, direct air capture (DAC), DAC with ocean storage, woody biomass sinking, and bio-oil — with published per-tonne pricing and live availability data. The platform layers a proprietary 118-point vetting protocol on top of supplier listings, spanning climate science, environmental impact, delivery risk, and social benefits, and reports that 84% of assessed projects fail to meet its standards. Supercritical also provides supply sourcing and creation services to originate new CDR projects, buffer-pool-based delivery-risk
  mitigation, and policy and science advisory work (its team advises SBTi on CDR guidance). Customers include Virgin Atlantic, The Economist Group, Rothschild & Co, XTX Markets, and Tide, with reported coverage of roughly 80% of the global durable CDR market and 1.3M tonnes contracted across 200+ corporate buyers and 600+ tracked suppliers. The business is funded by Lightspeed Venture Partners, MMC Ventures, and GreenCode Ventures. Supercritical does not currently publish a public developer API, SDK, or open-source repository; transactions, supplier discovery, and pricing data are delivered through its hosted marketplace, advisor relationships, and contracted buyer accounts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supercritical.png
layout: provider
modified: '2026-05-24'
name: Supercritical
nav: Providers
network: true
overview: 'Supercritical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Removal, Durable CDR, Engineered Carbon Removal, Carbon Markets, and Climate Tech.


  Supercritical''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.49
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supercritical/supercritical-2026-06-20T194711.png
security:
- kind: domain-security
  name: Supercritical Domain Security
  slug: supercritical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supercritical
tags:
- Carbon Removal
- Durable CDR
- Engineered Carbon Removal
- Carbon Markets
- Climate Tech
- Net Zero
- Biochar
- BECCS
- Enhanced Weathering
- Direct Air Capture
- Woody Biomass Sinking
- Bio-Oil
- Marketplace
- Sustainability
- ESG
website: https://gosupercritical.com
---
