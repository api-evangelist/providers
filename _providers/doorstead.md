---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/doorstead/rate-limits/doorstead-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doorstead-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.doorstead.com/
- group: company
  title: ''
  type: Blog
  url: https://www.doorstead.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doorstead.com/compare-plans
- group: commercial
  href: https://artifacts.apis.io/doorstead/plans/doorstead-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doorstead-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: https://www.doorstead.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://tenants.doorstead.com/help
- group: start
  title: ''
  type: Login
  url: https://tenants.doorstead.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorstead.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doorstead.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doorstead
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.doorstead.com/knowledge
- group: agent
  href: https://artifacts.apis.io/doorstead/llms/doorstead-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doorstead-llms.txt
- group: auth
  href: https://artifacts.apis.io/doorstead/security/doorstead-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorstead-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/doorstead/terms/doorstead-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doorstead-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doorstead/privacy/doorstead-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doorstead-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doorstead/eligibility/doorstead-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doorstead-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doorstead/ai-preferences/doorstead-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doorstead-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doorstead/data-license/doorstead-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doorstead-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'Doorstead ships only end-user products — an owner app and a tenant portal — and the single API-shaped host, https://api.doorstead.com/graphql, is the private backend for those apps: it answers anonymous GraphQL introspection with HTTP 403 {"message":"Unauthorized"}, and no docs, developer or developers subdomain resolves at all.'
  evidence:
  - status: 403
    url: https://api.doorstead.com/graphql
  - status: 404
    url: https://api.doorstead.com/openapi.json
  - status: 0
    url: https://docs.doorstead.com/
  - status: 200
    url: https://www.doorstead.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Doorstead is a technology-enabled residential property management and tenant placement company headquartered in San Francisco, serving single-family and small multifamily rental owners across California, Washington, Florida, Texas, North Carolina, South Carolina, Ohio, Virginia and Massachusetts. It sells two productized services: Doorstead Place, a tenant-placement-only offering covering rental pricing guidance, listing syndication, professional photography, agent-led tours, tenant screening and digital lease signing; and Doorstead Manage, full-service property management that adds rent collection and distribution, security-deposit holding, income and expense tracking, annual 1099s, 24/7 maintenance coordination, move-in/move-out evaluations, lease renewals and turnovers. The company markets a data-driven rental pricing model and an owner and tenant portal, but publishes no public developer API, SDK, webhook surface or developer portal; its production GraphQL endpoint at api.doorstead.com
  serves its own first-party applications and rejects anonymous requests. Doorstead discontinued its legacy Rent Guarantee product in early 2025.'
image: https://cdn.doorstead.com/images/logo/logo-horizontal-dark-mode.png
layout: provider
modified: '2026-08-12'
name: Doorstead
nav: Providers
network: true
overview: 'Doorstead is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Real Estate, PropTech, and Rentals.


  Doorstead''s developer surface includes engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Doorstead Plans Pricing
  plan_count: 2
  slug: doorstead-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Doorstead Rate Limits
  slug: doorstead-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.4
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
screenshot: https://apis.io/screenshots/doorstead/doorstead-2026-09-02T145302.png
security:
- kind: domain-security
  name: Doorstead Domain Security
  slug: doorstead-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: doorstead
tags:
- Company
- Property Management
- Real Estate
- PropTech
- Rentals
- Leasing
- Residential
- Tenant Screening
website: https://www.doorstead.com/
---
