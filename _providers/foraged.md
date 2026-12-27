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
- group: company
  title: ''
  type: Website
  url: https://www.foraged.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.foraged.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://help.foraged.com/
- group: company
  title: ''
  type: Blog
  url: https://www.foraged.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://explore.foraged.com/sell/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.foraged.com/api/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foraged.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foraged.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/foraged/llms/foraged-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foraged-llms.txt
- group: auth
  href: https://artifacts.apis.io/foraged/security/foraged-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foraged-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/foraged/terms/foraged-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foraged-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foraged/privacy/foraged-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foraged-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foraged/eligibility/foraged-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foraged-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foraged/ai-preferences/foraged-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foraged-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foraged/data-license/foraged-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foraged-data-license.yml
created: '2026-07-17'
description: Foraged is a community marketplace for wild and specialty foods, connecting independent foragers, farmers, fishers, and artisan food producers directly with home cooks and professional chefs across the United States. Founded in 2021 and built on a custom Medusa commerce stack, Foraged provides an end-to-end platform covering vendor storefronts, product listings, shipping logistics, and secure payment processing for hard-to-source ingredients like wild mushrooms, truffles, foraged berries, sea vegetables, and other specialty foods. Sellers manage their entire shop from a vendor dashboard while buyers discover seasonal wild foods through the marketplace website and mobile app. Backed by Bessemer Venture Partners. This profile was surfaced as a portfolio-company lead and enriched by the API Evangelist pipeline; Foraged publishes no public developer API.
image: https://cdn.foraged.com/assets/foraged-pattern-header.jpg
layout: provider
modified: '2026-07-19'
name: Foraged
nav: Providers
network: true
overview: 'Foraged is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Food, E-Commerce, and Specialty Food.


  Foraged''s developer surface includes getting-started guide, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foraged/foraged-2026-07-25T214924.png
security:
- kind: domain-security
  name: Foraged Domain Security
  slug: foraged-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foraged
tags:
- Company
- Marketplace
- Food
- E-Commerce
- Specialty Food
- Consumer
- Wild Food
website: https://www.foraged.com/
---
