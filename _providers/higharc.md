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
  href: https://artifacts.apis.io/higharc/security/higharc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higharc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.higharc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.higharc.com/resources/blog
- group: start
  title: ''
  type: Login
  url: https://app.higharc.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://learn.higharc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.higharc.com/legal/privacy
- group: other
  href: https://artifacts.apis.io/higharc/privacy/higharc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/higharc-privacy-policy.yml
created: '2026-07-17'
description: Higharc is an AI-powered homebuilding software platform founded in 2018 by Marc Minor and headquartered in Durham, North Carolina, with team members across San Francisco and Atlanta. Its design-to-construction cloud platform lets residential builders design homes from scratch, configure market-proven plans, and turn every home into shoppable 3D visuals, plan-based estimating data, and permit-ready construction documents. The product surface spans Studio (design), Config (plan configuration), Showroom (3D visualization), Estimate (material takeoffs), Build (construction documents), Photoreal (renderings), and enterprise AI Estimating, unifying architecture, sales, and construction operations. Higharc is a portfolio company of Fifth Wall and was added to the API Evangelist network for enrichment; as of this profiling it publishes no public developer API, reference, or documentation surface.
image: https://cdn.prod.website-files.com/65880fe1a6298c932c229007/65c5defaa01a14b103d67fb2_about-hero-image.webp
layout: provider
modified: '2026-07-19'
name: Higharc
nav: Providers
network: true
overview: 'Higharc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Technology, Homebuilding, Artificial Intelligence, and Construction.


  Higharc''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/higharc/higharc-2026-07-25T221159.png
security:
- kind: domain-security
  name: Higharc Domain Security
  slug: higharc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: higharc
tags:
- Company
- Construction Technology
- Homebuilding
- Artificial Intelligence
- Construction
- Design
- 3D Visualization
- Estimating
- PropTech
- Software-as-a-Service
website: https://www.higharc.com/
---
