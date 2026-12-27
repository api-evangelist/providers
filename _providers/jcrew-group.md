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
  href: https://artifacts.apis.io/jcrew-group/security/jcrew-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jcrew-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/j-crew
- group: company
  title: ''
  type: Website
  url: https://www.jcrew.com
- group: other
  title: ''
  type: SisterBrand
  url: https://www.madewell.com
created: '2025-01-01'
description: J.Crew Group, Inc. is an American multi-brand specialty retailer offering women's, men's, and children's apparel, shoes, and accessories under the J.Crew, Madewell, and Crewcuts brands. The company operates retail stores, factory outlet stores, and direct-to-consumer e-commerce sites.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jcrew-group.png
layout: provider
modified: '2026-04-28'
name: J.Crew Group
nav: Providers
network: true
overview: J.Crew Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Apparel, Specialty Retailer, Fashion, and E-Commerce.
press:
- date: ''
  title: J.Crew hires new CIO in bid to revitalize fading brand
  url: https://www.cio.com/article/240751/j-crew-hires-new-cio-in-bid-to-revitalize-fading-brand.html
- date: ''
  title: J.Crew | Latest news, analysis and jobs
  url: https://www.businessoffashion.com/organisations/j-crew-1/
- date: ''
  title: J.Crew Group boosts efficiency with custom AI agents and AWS
  url: https://www.linkedin.com/posts/kathleenaschneider_jcrew-group-streamlines-it-vendor-and-customer-activity-7358526503615172608-wSop
- date: ''
  title: J.Crew Group, Inc. Announces Comprehensive Agreement ...
  url: https://www.prnewswire.com/news-releases/jcrew-group-inc-announces-comprehensive-agreement-to-deleverage-balance-sheet-and-position-jcrew-and-madewell-for-long-term-profitable-growth-301051688.html
- date: ''
  title: 'Research Update: J. Crew Group Inc. Downgraded To'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/11477263
random_paper: 21
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 7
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jcrew-group/jcrew-group-2026-06-20T183714.png
security:
- kind: domain-security
  name: J.Crew Group Domain Security
  slug: jcrew-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jcrew-group
tags:
- Retail
- Apparel
- Specialty Retailer
- Fashion
- E-Commerce
website: https://www.jcrew.com
---
