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
- group: company
  title: ''
  type: Website
  url: https://www.breef.com/
- group: company
  title: ''
  type: About
  url: https://www.breef.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.breef.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.breef.com/onboarding
- group: start
  title: ''
  type: Login
  url: https://projects.breef.com/public/signin
- group: operate
  title: ''
  type: Support
  url: https://www.breef.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.breef.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.breef.com/breefingroom
- group: other
  title: ''
  type: CaseStudies
  url: https://www.breef.com/case-studies
- group: company
  title: ''
  type: Careers
  url: https://www.breef.com/careers
- group: start
  title: ''
  type: Demo
  url: https://www.breef.com/demo
- group: operate
  title: ''
  type: Community
  url: https://www.breef.com/community-standards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breef.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breef.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.breef.com/cookie-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/breef
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/breefwork
- group: commercial
  href: https://artifacts.apis.io/breef/plans/breef-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/breef-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/breef/security/breef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breef-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/breef/llms/breef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breef-llms.txt
- group: other
  href: https://artifacts.apis.io/breef/privacy/breef-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breef-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: 'Breef ships only an end-user SaaS product: its 483-URL sitemap carries no developer, API, docs or integrations page, no api./developer./docs./app./mcp.breef.com hostname resolves at all, and no npm, PyPI, RubyGems, crates.io or Packagist package exists — the only machine-readable contract on the estate is the customer application''s own Django REST Framework schema at projects.breef.com/api/schema/, which negotiates application/vnd.oai.openapi but answers anonymous callers with 403 "Authentication credentials were not provided", so it is an internal app backend rather than a published developer program.'
  evidence:
  - status: 200
    url: https://www.breef.com/sitemap.xml
  - status: 404
    url: https://www.breef.com/openapi.json
  - status: 404
    url: https://www.breef.com/developers
  - status: 404
    url: https://www.breef.com/integrations
  - status: 404
    url: https://www.breef.com/.well-known/api-catalog
  - status: 404
    url: https://www.breef.com/.well-known/agent-card.json
  - status: 404
    url: https://www.breef.com/llms.txt
  - status: 404
    url: https://projects.breef.com/graphql
  - status: 200
    url: https://projects.breef.com/api/
  - status: 401
    url: https://projects.breef.com/api/agencies/agency-case-studies
  - status: 403
    url: https://projects.breef.com/api/schema/
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: 'Breef is an online agency marketplace and payments platform that connects brands with vetted marketing, creative, digital and web agencies. Founded in New York in 2019 as Curated and rebranded to Breef in 2021, the company is now headquartered in Denver. Brands scope a project on the platform, receive curated pitches from hand-picked agencies across 50+ project types in days rather than months, and then run contracts, milestones and payments through Breef — including Breef(Pay), its agency-now-pay-later payment product. The network spans roughly 25,000 vetted agencies across 27 countries. Breef is a hosted end-user SaaS product: it publishes no public developer program, API reference, SDK or webhook surface.'
image: https://cdn.prod.website-files.com/5e4d24d0d11c7440ba421ee3/695fecd6ab2c876120054eb4_855332ca372b2b87e1b97fff133e4083_breef.com.jpg
layout: provider
modified: '2026-08-12'
name: Breef
nav: Providers
network: true
overview: 'Breef is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Agencies, and Marketplace.


  Breef''s developer surface includes pricing, signup flow, support, engineering blog, and 17 more developer resources.'
plans:
- name: Breef Plans Pricing
  plan_count: 3
  slug: breef-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breef/breef-2026-09-02T144943.png
security:
- kind: domain-security
  name: Breef Domain Security
  slug: breef-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: breef
tags:
- Company
- Marketing
- Advertising
- Agencies
- Marketplace
- Creative Services
- Procurement
- Payments
- Software-as-a-Service
website: https://www.breef.com/
---
