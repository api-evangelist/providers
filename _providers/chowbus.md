---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
  href: https://artifacts.apis.io/chowbus/plans/chowbus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chowbus-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.chowbus.com/
- group: company
  title: ''
  type: About
  url: https://www.chowbus.com/about-us
- group: other
  title: ''
  type: Products
  url: https://www.chowbus.com/products/point-of-sale
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chowbus.com/pos-plans/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.chowbus.com/free-pos-demo
- group: start
  title: ''
  type: Login
  url: https://pos.chowbus.com/dashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chowbus.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.chowbus.com/blog
- group: company
  title: ''
  type: News
  url: https://www.chowbus.com/news
- group: other
  title: ''
  type: CaseStudies
  url: https://www.chowbus.com/success-story
- group: other
  title: ''
  type: Events
  url: https://www.chowbus.com/events
- group: company
  title: ''
  type: Partners
  url: https://www.chowbus.com/resources/become-a-referral-partner
- group: build
  title: ''
  type: Integrations
  url: https://www.chowbus.com/products/third-party-delivery-integration
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/chowbus
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chowbus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chowbus
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/chowbus
- group: agent
  href: https://artifacts.apis.io/chowbus/llms/chowbus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chowbus-llms.txt
- group: design
  href: https://artifacts.apis.io/chowbus/conventions/chowbus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chowbus-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chowbus/security/chowbus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chowbus-domain-security.yml
- group: other
  href: https://artifacts.apis.io/chowbus/privacy/chowbus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chowbus-privacy-policy.yml
created: '2026-08-02'
description: 'Chowbus is a Chicago-headquartered restaurant technology company founded in 2016 by Linxin Wen and Suyu Zhang. It began as an online food ordering, payment and delivery marketplace for Asian restaurants and has since pivoted to a cloud-based, AI-assisted restaurant operating platform: point of sale, self-ordering kiosks, handheld and tablet ordering, kitchen display systems, waitlist and reservations, online ordering, branded restaurant websites and mobile apps, loyalty, gift cards, SMS marketing, a promotions engine, multi-location management, and an AI suite covering digital ads, social media, creative assets and review insights. Chowbus states it serves 9,000+ restaurants across all 50 U.S. states and Canada with 24/7 bilingual (EN/ZH/ES) support, and raised an $81M growth round in March 2026 led by Prysm Capital and Left Lane Capital. Its POS advertises two-way third-party delivery integration with 45+ marketplaces (DoorDash, Uber Eats, Grubhub and others), and partner-side
  aggregators such as Deliverect publish Chowbus POS connectors — but as of August 2026 Chowbus publishes no public developer portal, API reference, OpenAPI/AsyncAPI contract, SDK, or sandbox. Its only machine-readable public agent surface is a hand-authored bilingual llms.txt at chowbus.com/llms.txt; a JSON API host (pos-api.chowbus.com) is live and returns a structured error envelope but is undocumented and gated.'
image: https://cdn.prod.website-files.com/6779a2f99727a85f07c60031/6820433f65a36dfb5f461788_ChowbusLogo.png
layout: provider
modified: '2026-08-02'
name: Chowbus
nav: Providers
network: true
overview: 'Chowbus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Point-of-Sale, Restaurant Technology, and Food and Beverage.


  Chowbus'' developer surface includes pricing, signup flow, engineering blog, product news, and 18 more developer resources.'
plans:
- name: Chowbus Plans Pricing
  plan_count: 3
  slug: chowbus-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.03
      facet: regulatory
      mean: 19.5
      score: 6.0
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chowbus/chowbus-2026-08-07T163334.png
security:
- kind: domain-security
  name: Chowbus Domain Security
  slug: chowbus-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: chowbus
tags:
- Company
- Restaurant
- Point-of-Sale
- Restaurant Technology
- Food and Beverage
- Online Ordering
- Payments
- Loyalty
- Hospitality
- Software-as-a-Service
- Artificial Intelligence
- United States
website: https://www.chowbus.com/
---
