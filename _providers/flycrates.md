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
- group: company
  title: ''
  type: Blog
  url: https://flycrates.com/blog/
- group: auth
  href: https://artifacts.apis.io/flycrates/security/flycrates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flycrates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flycrates.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flycrates.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:team@flycrates.com
- group: other
  href: https://artifacts.apis.io/flycrates/privacy/flycrates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flycrates-privacy-policy.yml
created: '2026-07-17'
description: Flycrates is an international shipping service, founded in 2015 and headquartered in San Francisco, that lets shoppers outside the United States buy US Amazon.com Prime items and have them delivered worldwide. Instead of filling an Amazon cart, customers fill a fixed-size crate (small, medium, or large); Flycrates then purchases the items, consolidates them, clears customs, and pays import duty and tax on the buyer's behalf before shipping via DHL, FedEx, or UPS to more than 117 countries. It also offers a Chrome browser extension that adds "Add to Flycrates" buttons directly onto Amazon product pages. Flycrates raised a seed round led by 500 Global. As of this enrichment pass the company operates a consumer web application only and exposes no public API, developer portal, or partner integration program.
image: https://flycrates.com/static/images/icons/android-icon-192x192.png
layout: provider
modified: '2026-10-06'
name: Flycrates
nav: Providers
network: true
overview: 'Flycrates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, International Shipping, and Cross-border eCommerce.


  Flycrates'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flycrates/flycrates-2026-07-25T214851.png
security:
- kind: domain-security
  name: Flycrates Domain Security
  slug: flycrates-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flycrates
tags:
- Company
- Shipping
- Logistics
- International Shipping
- Cross-border eCommerce
- Amazon
- Package Forwarding
- Freight Forwarding
- Consumer
website: https://flycrates.com
---
