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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bellwether-coffee/security/bellwether-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bellwether-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bellwethercoffee.com
- group: other
  title: ''
  type: Product
  url: https://bellwethercoffee.com/shop-roaster
- group: other
  title: ''
  type: Marketplace
  url: https://bellwethercoffee.com/marketplace
- group: commercial
  title: ''
  type: Pricing
  url: https://bellwethercoffee.com/order-now
- group: start
  title: ''
  type: Login
  url: https://admin.bellwethercoffee.com/
- group: operate
  title: ''
  type: Support
  url: https://help.bellwethercoffee.com/
- group: company
  title: ''
  type: Blog
  url: https://bellwethercoffee.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://bellwethercoffee.com/faq
- group: company
  title: ''
  type: Careers
  url: https://bellwethercoffee.com/careers
- group: company
  title: ''
  type: Press
  url: https://bellwethercoffee.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bellwethercoffee.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bellwethercoffee.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bellwether-coffee
- group: agent
  href: https://artifacts.apis.io/bellwether-coffee/llms/bellwether-coffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bellwether-coffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/bellwether-coffee/well-known/bellwether-coffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bellwether-coffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/bellwether-coffee/well-known/bellwether-coffee-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/bellwether-coffee-api-catalog.json
- group: other
  href: https://artifacts.apis.io/bellwether-coffee/well-known/bellwether-coffee-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/bellwether-coffee-robots.txt
- group: build
  href: https://artifacts.apis.io/bellwether-coffee/packages/bellwether-coffee-packages.yml
  title: ''
  type: Packages
  url: packages/bellwether-coffee-packages.yml
- group: design
  href: https://artifacts.apis.io/bellwether-coffee/conformance/bellwether-coffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bellwether-coffee-conformance.yml
- group: design
  href: https://artifacts.apis.io/bellwether-coffee/lifecycle/bellwether-coffee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bellwether-coffee-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/bellwether-coffee/terms/bellwether-coffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bellwether-coffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bellwether-coffee/privacy/bellwether-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bellwether-coffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bellwether-coffee/eligibility/bellwether-coffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bellwether-coffee-eligibility.yml
created: '2026-08-02'
description: 'Bellwether Coffee is a Berkeley, California coffee-technology company founded in 2013 by Ricardo Lopez that designs and manufactures an all-electric, ventless, automatic commercial coffee roaster. The Bellwether Shop Roaster (SCA Best New Product 2024) roasts 1.5 kg per batch on a standard 240V/30A circuit with no gas line, exhaust, or construction, and is paired with a complete coffee business program: a traceable Green Coffee Marketplace with ready-made roast profiles, cloud-connected roast automation and inventory software, custom retail packaging and labels, and ongoing service. Bellwether has raised roughly $92.7M across eight rounds and serves 500+ customers across 26 countries. It publishes no public developer API, but does maintain a genuine machine-readable web surface: an RFC 9727 /.well-known/api-catalog linkset, a structured facts.json, an llms.txt, and Content Signals AI-usage declarations in robots.txt.'
image: https://bellwethercoffee.com/og-image.jpg
layout: provider
modified: '2026-08-02'
name: Bellwether Coffee
nav: Providers
network: true
overview: 'Bellwether Coffee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Coffee Roasting, Food and Beverage, and Hardware.


  Bellwether Coffee''s developer surface includes pricing, support, engineering blog, FAQ, and 20 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.2
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/bellwether-coffee/bellwether-coffee-2026-08-07T162304.png
security:
- kind: domain-security
  name: Bellwether Coffee Domain Security
  slug: bellwether-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bellwether-coffee
tags:
- Company
- Coffee
- Coffee Roasting
- Food and Beverage
- Hardware
- Manufacturing
- Climate Tech
- Sustainability
- Marketplace
- Retail
website: https://bellwethercoffee.com
---
