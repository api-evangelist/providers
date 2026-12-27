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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alpine-bio/security/alpine-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpine-bio-domain-security.yml
- group: company
  title: Alpine Bio Website
  type: Website
  url: https://www.alpbio.com/
- group: company
  title: About Alpine Bio
  type: About
  url: https://www.alpbio.com/about
- group: company
  title: Alpine Bio Intel (News & Insights)
  type: Blog
  url: https://www.alpbio.com/intel
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.alpbio.com/privacy
- group: operate
  title: Contact Alpine Bio
  type: Contact
  url: https://www.alpbio.com/contact
- group: company
  title: Alpine Bio on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/alpinebio
created: '2026-07-17'
description: Alpine Bio is a molecular-farming biotechnology company (formerly Nobell Foods and Alpine Roads), founded in 2016 and based in South San Francisco, California. It produces next-generation protein ingredients and bioactives from plants using advanced purification and molecular farming, having expressed more than 15 complex proteins including the world's first plant-derived casein, fractionated soy protein isolates, and activated iron-loaded lactoferrin. The company sells high-purity, clean-label ingredients to food and beverage formulators for applications such as protein shakes, bars, coffee creamers, iron supplements, yogurt, and clear protein sodas, and markets animal-free dairy products under the Nobell Foods brand. It is a portfolio company of a16z surfaced in the API Evangelist network; Alpine Bio publishes no public developer API, SDK, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alpine-bio.png
layout: provider
modified: '2026-07-17'
name: Alpine Bio
nav: Providers
network: true
overview: 'Alpine Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Molecular Farming, Food Ingredients, and Proteins.


  Alpine Bio''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpine-bio/alpine-bio-2026-07-25T195806.png
security:
- kind: domain-security
  name: Alpine Bio Domain Security
  slug: alpine-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alpine-bio
tags:
- Company
- Biotechnology
- Molecular Farming
- Food Ingredients
- Proteins
- Sustainability
- Alternative Dairy
- Bioactives
website: https://www.alpbio.com/
---
