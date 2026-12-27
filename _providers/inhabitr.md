---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/inhabitr/security/inhabitr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inhabitr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inhabitr.com/home
- group: company
  title: ''
  type: Blog
  url: https://inhabitr.ai/blog-news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inhabitr.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inhabitr.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://inhabitr.com/register
- group: start
  title: ''
  type: Login
  url: https://inhabitr.com/login
- group: operate
  title: ''
  type: Support
  url: https://inhabitr.ai/contact-us
- group: agent
  href: https://artifacts.apis.io/inhabitr/llms/inhabitr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inhabitr-llms.txt
- group: commercial
  href: https://artifacts.apis.io/inhabitr/plans/inhabitr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inhabitr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inhabitr/rate-limits/inhabitr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inhabitr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inhabitr/terms/inhabitr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inhabitr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inhabitr/privacy/inhabitr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inhabitr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inhabitr/eligibility/inhabitr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inhabitr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inhabitr/ai-preferences/inhabitr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inhabitr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inhabitr/data-license/inhabitr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inhabitr-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Inhabitr ships no developer surface at all — inhabitr.com is a Slim/PHP furniture-rental storefront that 302s /openapi.json, /api-docs, /docs, /graphql and /llms.txt to /home, and inhabitr.ai returns an honest 404 for every one of them, with no api./docs./developer. subdomain resolving on either domain and no github.com/inhabitr organization.
  evidence:
  - status: 302
    url: https://inhabitr.com/openapi.json
  - status: 404
    url: https://inhabitr.ai/openapi.json
  - status: 404
    url: https://inhabitr.ai/llms.txt
  - status: 404
    url: https://inhabitr.ai/.well-known/agent-card.json
  - status: 0
    url: https://api.inhabitr.com/
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: Inhabitr is a Chicago-founded furnishing company that operates an AI-assisted furniture rental and procurement platform for commercial real estate and residential customers. Its business side (inhabitr.ai) furnishes hospitality, multifamily, student housing, short-term rental, co-living, senior living and office properties end to end — design, sourcing, procurement, delivery, installation and asset tracking — while its consumer storefront (inhabitr.com) rents furniture, sets and decor to households on flexible terms with a browser-based Home Designer tool. The company describes real-time connectivity to warehouses, manufacturers and retailers as the "furniture cloud" behind its bidding and fulfillment, but it publishes no public developer program, API documentation, or machine-readable contract of any kind as of this profiling pass.
image: https://inhabitr.ai/logo.png
layout: provider
modified: '2026-08-23'
name: Inhabitr
nav: Providers
network: true
overview: 'Inhabitr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Furniture Rental, Commercial Real Estate, PropTech, and Hospitality.


  Inhabitr''s developer surface includes engineering blog, signup flow, support, and 13 more developer resources.'
plans:
- name: Inhabitr Plans Pricing
  plan_count: 0
  slug: inhabitr-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Inhabitr Rate Limits
  slug: inhabitr-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inhabitr/inhabitr-2026-09-02T145855.png
security:
- kind: domain-security
  name: Inhabitr Domain Security
  slug: inhabitr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inhabitr
tags:
- Company
- Furniture Rental
- Commercial Real Estate
- PropTech
- Hospitality
- Multifamily
- Interior Design
- Procurement
- E-Commerce
- Furnishing
website: https://inhabitr.com/home
---
