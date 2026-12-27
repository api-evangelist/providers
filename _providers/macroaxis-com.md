---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation listed at /api-docs providing various data endpoints (e.g., /metrics.json, /sectors.json). No machine-readable contract found.
  name: Macroaxis API
  slug: macroaxis-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/macroaxis-com/authentication/macroaxis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macroaxis-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/macroaxis-com/llms/macroaxis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macroaxis-com-llms.txt
- group: other
  href: https://artifacts.apis.io/macroaxis-com/hosts/macroaxis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macroaxis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/macroaxis-com/vendors/macroaxis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macroaxis-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: http://support.macroaxis.com
- group: start
  title: ''
  type: Login
  url: https://www.macroaxis.com/invest/signIn
- group: company
  title: ''
  type: Blog
  url: https://blog.macroaxis.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.macroaxis.com/api-docs/quickstart
- group: auth
  href: https://artifacts.apis.io/macroaxis-com/security/macroaxis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macroaxis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.macroaxis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.macroaxis.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.macroaxis.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.macroaxis.com/invest/portfolio-optimization
coverage:
  checked: '2026-11-17'
  detail: API documentation page lists JSON endpoints but no OpenAPI/Swagger spec is provided.
  evidence:
  - status: 200
    url: https://www.macroaxis.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Macroaxis provides portfolio origination, research, analytics, and optimization tools for educational purposes, emphasizing risk diversification and allocation. It offers AI-driven portfolio optimization, market analysis across stocks, ETFs, mutual funds, commodities, and economic indicators. The platform is not a registered investment advisor; all investments are speculative and involve risk of loss.
image: https://www.macroaxis.com/images/stories/indicatorView/macroaxis_22.jpg
layout: provider
modified: '2026-11-17'
name: Macroaxis
nav: Providers
network: true
overview: 'Macroaxis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Portfolio, Analytics, and Artificial Intelligence.


  Macroaxis'' developer surface includes authentication, support, engineering blog, getting-started guide, documentation, API reference, pricing, and 6 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macroaxis-com/macroaxis-com-2026-12-08T225713.png
security:
- kind: authentication
  name: Macroaxis Authentication
  slug: macroaxis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Macroaxis Domain Security
  slug: macroaxis-com-domain-security
  summary_line: TLSv1.3
slug: macroaxis-com
tags:
- Finance
- Investment
- Portfolio
- Analytics
- Artificial Intelligence
website: https://www.macroaxis.com/
---
