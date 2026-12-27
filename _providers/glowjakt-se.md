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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Glowjakt Agentic Access
  operation_count: 17
  slug: glowjakt-se-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Attributes API from Glowjakt — 1 operation(s) for attributes.
  name: Glowjakt Attributes API
  slug: glowjakt-se-attributes-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Brands API from Glowjakt — 3 operation(s) for brands.
  name: Glowjakt Brands API
  slug: glowjakt-se-brands-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Categories API from Glowjakt — 1 operation(s) for categories.
  name: Glowjakt Categories API
  slug: glowjakt-se-categories-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Guides API from Glowjakt — 2 operation(s) for guides.
  name: Glowjakt Guides API
  slug: glowjakt-se-guides-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Ingredients API from Glowjakt — 2 operation(s) for ingredients.
  name: Glowjakt Ingredients API
  slug: glowjakt-se-ingredients-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Products API from Glowjakt — 5 operation(s) for products.
  name: Glowjakt Products API
  slug: glowjakt-se-products-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Stats API from Glowjakt — 1 operation(s) for stats.
  name: Glowjakt Stats API
  slug: glowjakt-se-stats-api
- baseURL: https://api.glowjakt.se
  baseurl_source: declared
  description: The Themes API from Glowjakt — 2 operation(s) for themes.
  name: Glowjakt Themes API
  slug: glowjakt-se-themes-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/glowjakt-se/capabilities/glowjakt-se-capability-edges.yml
  title: Glowjakt Business Capability Map
  type: CapabilityMap
  url: capabilities/glowjakt-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/glowjakt-se/agentic-access/glowjakt-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glowjakt-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/glowjakt-se/rules/glowjakt-se-rules.yml
  title: ''
  type: Spectral
  url: rules/glowjakt-se-rules.yml
- group: design
  href: https://artifacts.apis.io/glowjakt-se/json-ld/glowjakt-se-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glowjakt-se-context.jsonld
- group: design
  href: https://artifacts.apis.io/glowjakt-se/vocabulary/glowjakt-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glowjakt-se-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glowjakt-se/data-model/glowjakt-se-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glowjakt-se-data-model.yml
- group: design
  href: https://artifacts.apis.io/glowjakt-se/errors/glowjakt-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glowjakt-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glowjakt-se/conformance/glowjakt-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glowjakt-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glowjakt-se/llms/glowjakt-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glowjakt-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/glowjakt-se/well-known/glowjakt-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glowjakt-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/glowjakt-se/hosts/glowjakt-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glowjakt-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/glowjakt-se/vendors/glowjakt-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glowjakt-se-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.glowjakt.se/docs
- group: auth
  href: https://artifacts.apis.io/glowjakt-se/security/glowjakt-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glowjakt-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glowjakt.se/
created: '2026-11-10'
description: Glowjakt is a Swedish price comparison service for beauty products, offering users the ability to compare prices across skincare, makeup, fragrance, haircare and other cosmetics from leading retailers. Founded in 2025, the platform aggregates product data, provides detailed product information, and never charges merchants for listings, aiming to help consumers find the best deals while supporting transparent pricing.
image: https://glowjakt.se/og-image-se.png
json_schemas:
- name: BrandDetail
  property_count: 9
  slug: glowjakt-se-brand-detail
- name: BrandMarket
  property_count: 21
  slug: glowjakt-se-brand-market
- name: Category
  property_count: 0
  slug: glowjakt-se-category
- name: GuideSummary
  property_count: 4
  slug: glowjakt-se-guide-summary
- name: OfferList
  property_count: 6
  slug: glowjakt-se-offer-list
- name: PriceHistory
  property_count: 5
  slug: glowjakt-se-price-history
- name: ProductDetail
  property_count: 26
  slug: glowjakt-se-product-detail
- name: ThemePage
  property_count: 11
  slug: glowjakt-se-theme-page
jsonld:
- class_count: 12
  name: Glowjakt Se Context
  property_count: 63
  slug: glowjakt-se-context
layout: provider
modified: '2026-11-10'
name: Glowjakt
nav: Providers
network: true
overview: 'Glowjakt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attributes API, Brands API, Categories API, and 5 more. Tagged areas include Makeup, Hair Care, Beauty, and Cosmetics.


  The Glowjakt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glowjakt''s developer surface includes API reference and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Glowjakt API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: glowjakt-se-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/glowjakt-se/glowjakt-se-2026-12-08T212546.png
security:
- kind: domain-security
  name: Glowjakt Domain Security
  slug: glowjakt-se-domain-security
  summary_line: TLSv1.3 · DMARC
slug: glowjakt-se
tags:
- Makeup
- Hair Care
- Beauty
- Cosmetics
website: https://glowjakt.se/
---
