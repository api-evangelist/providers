---
access_model:
  confidence: low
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
- group: commercial
  href: https://artifacts.apis.io/cuanto/plans/cuanto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuanto-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cuanto/hosts/cuanto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuanto-hosts.yml
- group: build
  href: https://artifacts.apis.io/cuanto/integrations/cuanto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cuanto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cuanto/vendors/cuanto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuanto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cuanto/security/cuanto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuanto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cuanto.app
- group: company
  title: ''
  type: Blog
  url: https://web.cuanto.app/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://web.cuanto.app/en/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://web.cuanto.app/en/faq
- group: learn
  title: ''
  type: Tutorials
  url: https://web.cuanto.app/en/tutorials
- group: company
  title: ''
  type: About
  url: https://web.cuanto.app/en/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web.cuanto.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web.cuanto.app/en/privacy
- group: other
  title: ''
  type: Marketplace
  url: https://mercadito.cuanto.app/
- group: other
  title: ''
  type: X
  url: https://x.com/cuantoapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/16228455/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCCzcXBFNAqgZbzyNrdBMgNA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cuanto.app/
- group: company
  title: ''
  type: Facebook
  url: https://web.facebook.com/cuantoapp
created: '2026-12-14'
description: 'Cuanto (Cuanto, Inc.) is a Panamanian, Y Combinator-backed (2019) commerce platform that lets Latin American merchants sell online in minutes: a mobile app for creating an online store, sharing a catalog and taking orders and payments, plus Mercadito, a marketplace where those merchants'' stores are listed. Its stated mission is to transform physical entrepreneurs into online creators. No public developer API or documentation was found on its site.'
image: https://web.cuanto.app/images/og-image.png
layout: provider
modified: '2026-12-14'
name: Cuanto
nav: Providers
network: true
overview: 'Cuanto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Online Store, and Latin America.


  Cuanto''s developer surface includes engineering blog, pricing, YouTube channel, and 16 more developer resources.'
plans:
- name: Cuanto Plans Pricing
  plan_count: 7
  slug: cuanto-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - panama
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cuanto Domain Security
  slug: cuanto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cuanto
tags:
- Company
- E-Commerce
- Marketplace
- Online Store
- Latin America
- Payments
- Small Business
- Y Combinator
website: https://www.cuanto.app
---
