---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Tiffany & Co.'s direct-to-consumer e-commerce platform at tiffany.com, enabling online browsing, customization, and purchase of jewelry, watches, accessories, and home items. The platform supports pro
  name: Tiffany & Co. E-Commerce Platform
  provenance: unpublished
  slug: tiffany-ecommerce
- description: Tiffany & Co.'s B2B corporate gifting and recognition program platform, providing procurement and delivery of corporate gifts and recognition items. The platform includes order management system integ
  name: Tiffany & Co. Corporate Gifting Platform
  slug: tiffany-corporate-gifting
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/tiffany/plans/tiffany-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiffany-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiffany/rate-limits/tiffany-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiffany-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiffany/finops/tiffany-finops.yml
  title: ''
  type: FinOps
  url: finops/tiffany-finops.yml
- group: other
  title: LVMH
  type: ParentCompany
  url: https://apis.io/providers/lvmh/
- group: auth
  href: https://artifacts.apis.io/tiffany/security/tiffany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiffany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiffany.com
- group: other
  title: ''
  type: Corporate Gifting
  url: https://www.tiffany.com/en-us/gifts/corporate-gifting/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiffany.com/accessibility/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiffany.com/accessibility/terms-and-conditions/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tiffanyandco
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tiffanyandco/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/tiffanyandco/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiffany-co/
- group: design
  href: https://artifacts.apis.io/tiffany/json-ld/tiffany-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiffany-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tiffany/json-schema/tiffany-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tiffany-product-schema.json
- group: company
  title: ''
  type: Blog
  url: https://press.tiffany.com/feed
created: '2024'
description: Tiffany & Co. is a global luxury jeweler and specialty retailer founded in 1837, acquired by LVMH in 2021. The company designs, manufactures, and sells jewelry, watches, fragrances, and accessories under the Tiffany brand across over 300 stores worldwide and a robust e-commerce platform. Tiffany operates a B2B corporate gifting platform and retail e-commerce site with back-end order management integration. The company does not currently offer a public developer API or partner developer program; integration is available through their corporate gifting portal and select enterprise channels.
examples:
- key_count: 14
  name: Tiffany & Co. Corporate Order Example
  slug: tiffany-corporate-order-example
- key_count: 18
  name: Tiffany & Co. Product Example
  slug: tiffany-product-example
finops:
- has_sources: false
  method: generated
  name: Tiffany & Co. Finops
  primary_unit: request
  service_category: API
  slug: tiffany-finops
  template: true
image: https://www.tiffany.com/favicon.ico
json_schemas:
- name: Tiffany Corporate Gift Order
  property_count: 13
  slug: tiffany-corporate-order
- name: Tiffany Product
  property_count: 17
  slug: tiffany-product
json_structures:
- name: Tiffany & Co. Product Structure
  property_count: 0
  slug: tiffany-product-structure
jsonld:
- class_count: 16
  name: Tiffany Context
  property_count: 19
  slug: tiffany-context
layout: provider
modified: '2026-05-03'
name: Tiffany & Co.
nav: Providers
network: true
overview: 'Tiffany & Co. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Corporate Gifting, E-Commerce, Jewelry, Luxury Retail, and Watches.


  The Tiffany & Co. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tiffany & Co.''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Tiffany & Co. Plans Pricing
  plan_count: 3
  slug: tiffany-plans-pricing
press:
- date: ''
  title: Tiffany & Co. boosts sales with AI-powered client advisory ...
  url: https://www.linkedin.com/posts/aimresearch-ai_tiffany-co-the-189-year-old-jewelry-brand-activity-7404905317022498820-A735
- date: ''
  title: Tiffany Demands PSC to Prioritize Baseload Power Sources ...
  url: http://tiffany.house.gov/media/press-releases/tiffany-demands-psc-prioritize-baseload-power-sources-ensure-affordable-energy
- date: ''
  title: Tiffany & Co. achieves sparkling revenue with online ...
  url: https://www.iabuk.com/case-studies/tiffany-co-achieves-sparkling-revenue-online-optimisation
- date: ''
  title: 'Ken Goldberg and Tiffany Shlain: Speculation, Like Nature ...'
  url: https://cclarkgallery.com/exhibitions/73-ken-goldberg-and-tiffany-shlain-speculation-like-nature-media-room/overview/
- date: ''
  title: Disclaimer missing on likely AI-generated Tom Tiffany ...
  url: https://isthmus.com/news/news/disclaimer-missing-on-likely-ai-generated-tom-tiffany-campaign-ad/
random_paper: 33
rate_limits:
- limit_count: 5
  name: Tiffany & Co. Rate Limits
  slug: tiffany-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tiffany & Co. — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tiffany-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiffany/tiffany-2026-06-20T195341.png
security:
- kind: domain-security
  name: Tiffany & Co. Domain Security
  slug: tiffany-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiffany
tags:
- Corporate Gifting
- E-Commerce
- Jewelry
- Luxury Retail
- Watches
- Fortune 1000
website: https://www.tiffany.com
---
