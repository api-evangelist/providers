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
- group: commercial
  href: https://artifacts.apis.io/stuf/plans/stuf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stuf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stuf/rate-limits/stuf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stuf-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/stuf/security/stuf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stuf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stufstorage.com/
- group: agent
  href: https://artifacts.apis.io/stuf/llms/stuf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stuf-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.stufstorage.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.stufstorage.com/hc/en-us/categories/45138030216340-Stuf-Storage-Member-Help-Center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stuf-storage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stufstorage.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stufstorage.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/stuf/terms/stuf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stuf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stuf/privacy/stuf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stuf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stuf/eligibility/stuf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stuf-eligibility.yml
coverage:
  checked: '2026-08-29'
  detail: Stuf Storage is a consumer self-storage operator with no developer program of any kind — /developers, /developer, /api, /docs, /api-docs, /openapi.json and /swagger.json all return 404 on www.stufstorage.com, the sitemap lists no developer or API page, no api./developer./docs. subdomain resolves in DNS, and the github.com/stuf-storage organization is real but has zero public repos.
  evidence:
  - status: 404
    url: https://www.stufstorage.com/developers
  - status: 404
    url: https://www.stufstorage.com/openapi.json
  - status: 404
    url: https://www.stufstorage.com/.well-known/agent-card.json
  - status: 0
    url: https://api.stufstorage.com/
  - status: 200
    url: https://www.stufstorage.com/llms.txt
  - status: 200
    url: https://github.com/stuf-storage
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Stuf is a next-generation, tech-enabled self-storage operator that partners with commercial real estate owners to convert underutilized space — basements, garages and retail vacancies — into modern neighborhood storage facilities. Stuf runs 36 facilities across seven US metros (New York City, Los Angeles, the San Francisco Bay Area, Seattle, Atlanta, Boston and Washington, DC). Members search and book units online, pay month-to-month with all-inclusive pricing and no hidden fees, and open facility doors with a digital key issued through the Stuf Member Dashboard. Stuf publishes no public developer program, API, or machine-readable API contract; the one machine-readable surface it does serve is a substantial, actively maintained llms.txt at https://www.stufstorage.com/llms.txt, alongside an AI-crawler-permissive robots.txt.
image: https://www.stufstorage.com/stuf-family-move-in-og.jpg
layout: provider
modified: '2026-08-29'
name: Stuf Storage
nav: Providers
network: true
overview: 'Stuf Storage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self Storage, Real Estate, PropTech, and Logistics.


  Stuf Storage''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Stuf Storage Plans Pricing
  plan_count: 0
  slug: stuf-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Stuf Storage Rate Limits
  slug: stuf-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stuf/stuf-2026-09-02T161038.png
security:
- kind: domain-security
  name: Stuf Storage Domain Security
  slug: stuf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stuf
tags:
- Company
- Self Storage
- Real Estate
- PropTech
- Logistics
- Consumer Marketplace
- Urban Infrastructure
- IoT
website: https://www.stufstorage.com/
---
