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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API endpoints discovered but no machine-readable contract found.
  name: Iris & Romeo API
  slug: iris-romeo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iris-romeo/llms/iris-romeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iris-romeo-llms.txt
- group: agent
  href: https://artifacts.apis.io/iris-romeo/well-known/iris-romeo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iris-romeo-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.irisandromeo.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.irisandromeo.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.irisandromeo.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.irisandromeo.com/account/login
- group: other
  href: https://artifacts.apis.io/iris-romeo/hosts/iris-romeo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iris-romeo-hosts.yml
- group: other
  href: https://artifacts.apis.io/iris-romeo/vendors/iris-romeo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iris-romeo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iris-romeo/security/iris-romeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iris-romeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.irisandromeo.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec could be retrieved from the provider's hosts.
  evidence:
  - status: 404
    url: https://irisandromeo.com/openapi.json
  - status: 200
    url: https://irisandromeo.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Iris&Romeo offers tinted skincare essentials that combine makeup and daily skincare into easy-to-use formulas. Their products aim to simplify morning routines by providing moisturizers with built-in color, delivering a natural look with less makeup. The brand focuses on minimalist beauty, emphasizing effortless application and skin health. Through their Shopify-powered online store, they provide a range of tinted moisturizers, foundations, and related skincare items, catering to consumers seeking a streamlined beauty regimen.
image: https://cdn.shopify.com/s/files/1/0222/2401/1328/files/Untitled_design_1.jpg?v=1737830927
layout: provider
modified: '2026-12-04'
name: Iris&Romeo
nav: Providers
network: true
overview: Iris&Romeo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Tinted, and Minimalist.
random_paper: 30
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iris-romeo/iris-romeo-2026-12-08T221301.png
security:
- kind: domain-security
  name: Iris&Romeo Domain Security
  slug: iris-romeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iris-romeo
tags:
- Company
- Skincare
- Beauty
- Tinted
- Minimalist
website: https://www.irisandromeo.com
---
