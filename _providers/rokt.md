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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Comprehensive reporting API for querying account and campaign performance data with flexible filtering, metrics selection, and date range specification.
  name: Rokt Query API
  slug: rokt-query-api
- description: Enables sending conversion data and client events to Rokt to close the attribution loop for campaign performance tracking.
  name: Rokt Event API
  slug: rokt-event-api
- description: Supports integration of Rokt into ecommerce transaction flows, enabling placement of personalized offers during the checkout and confirmation moment.
  name: Rokt Cart API
  slug: rokt-cart-api
- description: Allows importing custom audience segments into Rokt for targeted offer delivery and campaign personalization.
  name: Rokt Custom Audience Import API
  slug: rokt-custom-audience-import-api
- description: Manages data removal requests within Rokt systems to support privacy compliance and data governance requirements.
  name: Rokt Data Deletion API
  slug: rokt-data-deletion-api
- description: Handles unsubscribe management for Rokt nurture campaigns, enabling partners to honor customer opt-outs.
  name: Rokt Nurture Unsubscribe API
  slug: rokt-nurture-unsubscribe-api
- description: Supports third-party integrations including mParticle for connecting Rokt with partner data platforms.
  name: Rokt Partnerships API
  slug: rokt-partnerships-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/rokt/security/rokt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rokt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rokt/security/rokt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rokt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rokt.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rokt.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ROKT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rokt
- group: company
  title: ''
  type: Blog
  url: https://www.rokt.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rokt.com/products/product-overview
- group: other
  title: ''
  type: X
  url: https://x.com/rokt
- group: commercial
  href: https://artifacts.apis.io/rokt/plans/rokt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rokt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rokt/rate-limits/rokt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rokt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rokt/finops/rokt-finops.yml
  title: ''
  type: FinOps
  url: finops/rokt-finops.yml
created: '2026-06-13'
description: Rokt is an eCommerce technology platform that uses AI and machine learning to serve personalized non-endemic offers and ads during transaction moments. APIs cover ecommerce placement integrations, conversion event tracking, reporting and analytics, custom audience management, and data governance.
finops:
- has_sources: false
  method: generated
  name: Rokt Finops
  primary_unit: ''
  service_category: ''
  slug: rokt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rokt.png
jsonld:
- class_count: 36
  name: Rokt Context
  property_count: 8
  slug: rokt-context
layout: provider
modified: '2026-06-13'
name: Rokt
nav: Providers
network: true
overview: 'Rokt is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Query API, and 6 more. Tagged areas include E-Commerce, Advertising, Transaction Moment, Personalization, and Offers.


  The Rokt catalog on APIs.io includes 1 JSON-LD context.


  Rokt''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Rokt Plans Pricing
  plan_count: 0
  slug: rokt-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Rokt Rate Limits
  slug: rokt-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rokt/rokt-2026-06-20T193204.png
security:
- kind: domain-security
  name: Rokt Domain Security
  slug: rokt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rokt Vulnerability Disclosure
  slug: rokt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rokt
tags:
- E-Commerce
- Advertising
- Transaction Moment
- Personalization
- Offers
- Analytics
- Reporting
website: https://www.rokt.com
---
