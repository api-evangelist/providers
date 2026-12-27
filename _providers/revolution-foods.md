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
- group: auth
  href: https://artifacts.apis.io/revolution-foods/security/revolution-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revolution-foods-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/revolution-foods/llms/revolution-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revolution-foods-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.revolutionfoods.com/
- group: company
  title: ''
  type: About
  url: https://www.revolutionfoods.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.revolutionfoods.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.revolutionfoods.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revolutionfoods.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.revolutionfoods.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://recruiting.ultipro.com/REV1004REVO/JobBoard/050bac60-1fcb-4b41-b850-38dc45d48f4b/
- group: start
  title: Centro ordering portal (login required)
  type: CustomerPortal
  url: https://centro.order.revfoods.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revolution-foods/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/RevolutionFoods/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/revolutionfoods/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@revolutionfoods8340
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/revolution-foods_stock/
- group: other
  href: https://artifacts.apis.io/revolution-foods/privacy/revolution-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revolution-foods-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Revolution Foods is a food manufacturer and meal-service operator — its product is 35 million prepared school and senior meals a year, not software — and its only digital surface is Centro, a customer ordering portal whose root 302s straight to an ASP.NET Identity login with no /swagger, /api or /openapi.json behind it.
  evidence:
  - status: 404
    url: https://www.revolutionfoods.com/developers
  - status: 404
    url: https://www.revolutionfoods.com/openapi.json
  - status: 302
    url: https://centro.order.revfoods.com/
  - status: 404
    url: https://centro.order.revfoods.com/swagger/v1/swagger.json
  - status: 404
    url: https://www.revolutionfoods.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/revolutionfoods
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Revolution Foods is an Oakland, California food company founded in 2006 by Kristin Groos Richmond and Kirsten Saenz Tobey that manufactures and delivers nutritious, freshly prepared meals to schools and senior communities. It is the largest K-12 school meal vendor in California, serving more than 35 million meals a year across 800+ schools and senior centers, with programs spanning district and charter school food service, after-school and summer meals, senior center dining and homebound delivery. The company has been a Certified B Corporation since 2009 and a Public Benefit Corporation since 2021, and reports a 100% audit pass rate across NSLP, SBP, CACFP, SFSP and Title III compliance. Customers order through Centro, a login-gated web ordering portal; Revolution Foods publishes no public developer program, API documentation, or machine-readable specification of any kind.
image: https://www.revolutionfoods.com/wp-content/uploads/2025/10/revolution-foods-color.svg
layout: provider
modified: '2026-08-05'
name: Revolution Foods
nav: Providers
network: true
overview: 'Revolution Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Food Service, Nutrition, and Meal Delivery.


  Revolution Foods'' developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revolution-foods/revolution-foods-2026-09-02T153725.png
security:
- kind: domain-security
  name: Revolution Foods Domain Security
  slug: revolution-foods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: revolution-foods
tags:
- Company
- Food
- Food Service
- Nutrition
- Meal Delivery
- Education
- K-12
- Schools
- Senior Services
- B Corporation
- Public Benefit Corporation
website: https://www.revolutionfoods.com/
---
