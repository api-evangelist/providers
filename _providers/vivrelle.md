---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/vivrelle/rate-limits/vivrelle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vivrelle-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.vivrelle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vivrelle.com/join-the-club
- group: start
  title: ''
  type: SignUp
  url: https://www.vivrelle.com/apply/account
- group: start
  title: ''
  type: Login
  url: https://www.vivrelle.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vivrelle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivrelle.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.vivrelle.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/vivrelle/plans/vivrelle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vivrelle-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vivrelle/security/vivrelle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivrelle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vivrelle/llms/vivrelle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vivrelle-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vivrelle/terms/vivrelle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vivrelle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vivrelle/privacy/vivrelle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vivrelle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vivrelle/eligibility/vivrelle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vivrelle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vivrelle/ai-preferences/vivrelle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vivrelle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vivrelle/data-license/vivrelle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vivrelle-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: 'Vivrelle is a direct-to-consumer luxury-accessory rental membership club that clearly builds software — a Next.js storefront, an iOS/Android app, and the "Ella AI" styling tool built with Revolve and FWRD — but ships all of it strictly as an end-user product: api.vivrelle.com does not resolve at all, every contract path on www.vivrelle.com (/openapi.json, /swagger.json, /graphql, /api-docs, /developers, /llms.txt) returns a genuine Next.js 404, all nine well-known paths 404 on every reachable host, no first-party package exists on npm, PyPI, RubyGems or crates.io, and the company''s own GitHub organization has zero public repositories, so the only backend is the private Next.js /api namespace that robots.txt disallows and that serves Vivrelle''s own clients.'
  evidence:
  - status: 404
    url: https://www.vivrelle.com/openapi.json
  - status: 404
    url: https://www.vivrelle.com/graphql
  - status: 404
    url: https://www.vivrelle.com/developers
  - status: 404
    url: https://www.vivrelle.com/llms.txt
  - status: 404
    url: https://www.vivrelle.com/.well-known/agent-card.json
  - status: 200
    url: https://www.vivrelle.com/robots.txt
  - status: 200
    url: https://github.com/Vivrelle
  - status: 200
    url: https://www.vivrelle.com/faqs
  reason: no-developer-program
  state: none
created: '2026-09-04'
description: 'Vivrelle is a New York City based members-only club, founded in 2018, that lends luxury accessories — designer handbags, fine and designer jewelry, watches and diamonds from houses including Chanel, Hermès, Louis Vuitton, Gucci, Dior and Van Cleef & Arpels — to members for a recurring monthly fee rather than selling them. Membership is sold in published consumer tiers (Classique, Couture, Classique+, Couture+, plus the Premier and invite-only Réservé add-ons), and the product reaches members through vivrelle.com and a first-party iOS/Android app that includes "Ella AI", an AI styling tool built with Revolve and FWRD. Vivrelle is a direct-to-consumer subscription retail business, not a software vendor: it publishes no developer portal, no API documentation, no OpenAPI/GraphQL/AsyncAPI contract, no SDK in any public package registry, and no webhook or MCP surface. Its GitHub organization exists but carries zero public repositories, and its application backend is private to its
  own web and mobile clients.'
image: https://www.vivrelle.com/opengraph-image.jpg
layout: provider
modified: '2026-09-04'
name: Vivrelle
nav: Providers
network: true
overview: 'Vivrelle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Luxury, Retail, and E-Commerce.


  Vivrelle''s developer surface includes pricing, signup flow, support, and 13 more developer resources.'
plans:
- name: Vivrelle Plans Pricing
  plan_count: 6
  slug: vivrelle-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Vivrelle Rate Limits
  slug: vivrelle-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.1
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
screenshot: https://apis.io/screenshots/vivrelle/vivrelle-2026-10-11T133101.png
security:
- kind: domain-security
  name: Vivrelle Domain Security
  slug: vivrelle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vivrelle
tags:
- Company
- Fashion
- Luxury
- Retail
- E-Commerce
- Subscription
- Membership
- Rentals
- Jewelry
- Accessories
website: https://www.vivrelle.com/
---
