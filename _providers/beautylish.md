---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/beautylish/security/beautylish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beautylish-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/beautylish/llms/beautylish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beautylish-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.beautylish.com/
- group: company
  title: ''
  type: About
  url: https://www.beautylish.com/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.beautylish.com/help
- group: operate
  title: ''
  type: Support
  url: https://www.beautylish.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.beautylish.com/articles
- group: operate
  title: ''
  type: Community
  url: https://www.beautylish.com/community
- group: start
  title: ''
  type: SignUp
  url: https://www.beautylish.com/join
- group: start
  title: ''
  type: Login
  url: https://www.beautylish.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beautylish.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beautylish.com/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.beautylish.com/cookie-policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.beautylish.com/accessibility
- group: company
  title: ''
  type: Careers
  url: https://www.beautylish.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beautylish
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/beautylish_stock/
- group: commercial
  href: https://artifacts.apis.io/beautylish/terms/beautylish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beautylish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beautylish/privacy/beautylish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beautylish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beautylish/eligibility/beautylish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beautylish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beautylish/ai-preferences/beautylish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beautylish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beautylish/data-license/beautylish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beautylish-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: 'Beautylish runs a first-party beauty storefront with no developer surface at all: developer.beautylish.com and developers.beautylish.com do not resolve, every /.well-known/ path and /llms.txt on www.beautylish.com return 404, and the only public JSON on the domain is /rest/interview-product/list, a static fixture of fake "Acme/Hooli" products served for their software-engineering hiring exercise rather than a product API.'
  evidence:
  - status: 404
    url: https://www.beautylish.com/llms.txt
  - status: 404
    url: https://www.beautylish.com/.well-known/agent-card.json
  - status: 404
    url: https://www.beautylish.com/.well-known/security.txt
  - status: 200
    url: https://www.beautylish.com/rest/interview-product/list
  - status: 200
    url: https://www.beautylish.com/help
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Beautylish is a San Francisco based online beauty retailer and community, founded in 2010 by Nils Johnson, Vu Nguyen and Sameer Iyengar. It began as a community where beauty enthusiasts shared tutorials, reviews and product knowledge, and launched its own e-commerce storefront in 2012. Beautylish curates makeup, skincare, hair, fragrance, nails, bath and body, wellness and tool brands from around the world, pairs them with editorial content and makeup-artist guidance, and operates its own fulfillment, rewards (Beautylish Rewards), flexible payments and Zero Day Delivery programs. The company runs a first-party storefront rather than a developer platform: as of this profile it publishes no developer portal, no public API reference, no OpenAPI or other machine-readable contract, and no SDKs. Its public partner surface is a ShareASale/Awin affiliate program rather than an API.'
layout: provider
modified: '2026-08-06'
name: Beautylish
nav: Providers
network: true
overview: 'Beautylish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Beauty, and Cosmetics.


  Beautylish''s developer surface includes support, engineering blog, signup flow, and 19 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beautylish/beautylish-2026-10-11T182710.png
security:
- kind: domain-security
  name: Beautylish Domain Security
  slug: beautylish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beautylish
tags:
- Company
- E-Commerce
- Retail
- Beauty
- Cosmetics
- Consumer
- Marketplace
- Direct to Consumer
website: https://www.beautylish.com/
---
