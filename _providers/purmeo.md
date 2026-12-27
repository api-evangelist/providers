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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://purmeo.de/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/purmeo/security/purmeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purmeo-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://purmeo.de/blogs/news
- group: company
  title: ''
  type: Website
  url: https://purmeo.de
created: '2026-07-17'
description: PURMEO GmbH is a German ("Made in Germany") manufacturer and direct-to-consumer retailer of high-quality nutritional supplements, vitamins, and minerals, with a focus on digestive health (including H. pylori support), energy, immunity, cognitive function, vision, bone and joint support, and cardiovascular health. Products are formulated without artificial additives, GMOs, or magnesium stearate and are distributed via the company's own online shop as well as Amazon, DocMorris, Medpex, and Shop-Apotheke. Surfaced as a portfolio company of point-nine and added to the API Evangelist network. As of the enrichment pass this is a B2C e-commerce business with no public API, developer portal, or developer documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/purmeo.png
layout: provider
modified: '2026-10-06'
name: Purmeo
nav: Providers
network: true
overview: 'Purmeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutritional Supplements, Health and Wellness, Vitamins, and E-Commerce.


  Purmeo''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/purmeo/purmeo-2026-09-02T152339.png
security:
- kind: domain-security
  name: Purmeo Domain Security
  slug: purmeo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: purmeo
tags:
- Company
- Nutritional Supplements
- Health and Wellness
- Vitamins
- E-Commerce
- Consumer Health
- Germany
website: https://purmeo.de
---
