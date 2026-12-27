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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/notco/security/notco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notco-domain-security.yml
- group: company
  title: NotCo Website
  type: Website
  url: https://notco.com/
- group: company
  title: NotCo AI Platform
  type: Website
  url: https://www.notco.ai/
- group: company
  title: About NotCo
  type: About
  url: https://notco.com/about-us
- group: other
  title: NotCo Products
  type: Products
  url: https://notco.com/products
- group: other
  title: NotCo AI Case Studies
  type: CaseStudies
  url: https://www.notco.ai/case-studies
- group: operate
  title: Contact NotCo AI
  type: Support
  url: https://www.notco.ai/contact-us
- group: auth
  title: NotCo Trust Center
  type: TrustCenter
  url: https://trust.notco.com/
- group: auth
  href: https://artifacts.apis.io/notco/security/notco-trust-center.yml
  title: NotCo Trust Center (artifact)
  type: TrustCenter
  url: security/notco-trust-center.yml
created: '2026-07-17'
description: NotCo (The Not Company) is a food-technology company founded in 2015 in Santiago, Chile that uses artificial intelligence — its proprietary "Giuseppe" platform — to reverse-engineer animal-based foods from plant ingredients. Its consumer brand at notco.com sells plant-based products including NotMilk, NotMayo, NotBurger and NotIceCream across the Americas, while NotCo AI (notco.ai) licenses the Giuseppe AI R&D platform to global CPG manufacturers such as PepsiCo, Magnum and Barry Callebaut to accelerate food-product innovation. The company is backed by General Catalyst and other investors. NotCo publishes no public developer API; this profile captures its corporate, product, AI-platform and trust/compliance web surface for the API Evangelist network.
image: https://cdn.prod.website-files.com/66196b3c9d88038dad5caa07/69c4156c61985c7665abed53_favicon-256x256.png
layout: provider
modified: '2026-07-20'
name: Notco
nav: Providers
network: true
overview: 'Notco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Technology, Artificial Intelligence, Plant-Based, and Consumer Packaged Goods.


  Notco''s developer surface includes support and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/notco/notco-2026-08-07T185540.png
security:
- kind: domain-security
  name: Notco Domain Security
  slug: notco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Notco Trust Center
  slug: notco-trust-center
  summary_line: trust center published
slug: notco
tags:
- Company
- Food Technology
- Artificial Intelligence
- Plant-Based
- Consumer Packaged Goods
- Food and Beverage
- Machine Learning
- Sustainability
website: https://notco.com/
---
