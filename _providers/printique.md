---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/printique/security/printique-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printique-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printique-by-adorama
- group: company
  title: ''
  type: Website
  url: https://www.printique.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.printique.com/company/printique-pro-photo-lab-for-businesses/
- group: build
  title: ''
  type: Integrations
  url: https://support.photoshelter.com/hc/en-us/articles/203373130-Printique-formerly-known-as-AdoramaPix
- group: commercial
  href: https://artifacts.apis.io/printique/plans/printique-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printique-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.printique.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.printique.com/company/faq/
created: '2026-07-11'
description: Printique (An Adorama Company, formerly AdoramaPix) is a professional online photo lab based in Brooklyn, NYC that produces photo prints, fine-art giclee prints, photo books, albums, wall decor (metal, acrylic, canvas, glass, framed, wood), cards, calendars, and photo gifts. Printique does NOT publish a documented public developer or fulfillment API. There is no developer portal, no published REST reference, no API keys, and no OpenAPI definition on the open web. Programmatic and automated ordering is instead delivered through prebuilt partner-platform integrations - a Squarespace integration that syncs products and automates order fulfillment, a PhotoShelter wholesale print-and-product integration for professional photographers, Fundy Designer album integration, and desktop plugins for Adobe Lightroom and Capture One that publish images directly to Printique. A Pro membership tier ($14.95/month or $159.95/year) unlocks tiered wholesale savings, white-label blind shipping, and
  dedicated support for photography businesses. The logical API surfaces below (catalog, orders, order status) are honestly modeled from Printique's public product, Pro, and integration pages to describe how ordering works conceptually; they are NOT transcribed from any released or documented Printique API. No public endpoints, paths, or request/response schemas are published, so endpointsModeled is true and no endpoint surface has been fabricated beyond these named, integration-delivered capabilities.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printique.png
layout: provider
modified: '2026-07-25'
name: Printique
nav: Providers
network: true
overview: 'Printique is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photo Printing, Print Fulfillment, Photo Lab, Photography, and Print.


  Printique''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Printique Plans Pricing
  plan_count: 0
  slug: printique-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.4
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
screenshot: https://apis.io/screenshots/printique/printique-2026-09-02T152038.png
security:
- kind: domain-security
  name: Printique Domain Security
  slug: printique-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: printique
tags:
- Photo Printing
- Print Fulfillment
- Photo Lab
- Photography
- Print
- Albums
- Wall Art
- Print on Demand
website: https://www.printique.com
---
