---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Marque Blanche, audit AEO white-label pour agences
  name: Everlange API
  slug: everlange-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/everlange-com/rate-limits/everlange-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everlange-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everlange-com/plans/everlange-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everlange-com-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/everlange-com/sandbox/everlange-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/everlange-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/everlange-com/authentication/everlange-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everlange-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/everlange-com/llms/everlange-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everlange-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/everlange-com/well-known/everlange-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everlange-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/everlange-com/hosts/everlange-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everlange-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/everlange-com/vendors/everlange-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everlange-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/everlange-com/security/everlange-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everlange-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everlange.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://everlange.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://everlange.com/api
- group: company
  title: ''
  type: Blog
  url: https://everlange.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://everlange.com/blog/aeo-page-tarifs-pricing
- group: start
  title: ''
  type: SignUp
  url: https://everlange.com/login
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on everlange.com or api.everlange.com.
  evidence:
  - status: 200
    url: https://everlange.com/api
  - status: 404
    url: https://api.everlange.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Everlange is the AEO software that audits your website against 67 criteria and gets it cited by ChatGPT, Claude, Gemini, Perplexity, Copilot, Grok and Google AI Overviews. AEO, GEO and AIO in one tool. First audit free.
image: https://everlange.com/og-image.png
layout: provider
modified: '2026-11-07'
name: Everlange
nav: Providers
network: true
overview: 'Everlange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Answer Engine Optimization, Audit, Artificial Intelligence, Websites, and Tool.


  Everlange''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, signup flow, and 9 more developer resources.'
plans:
- name: Everlange Plans Pricing
  plan_count: 0
  slug: everlange-com-plans-pricing
- name: Everlange Pricing
  plan_count: 2
  slug: everlange-com-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Everlange Rate Limits
  slug: everlange-com-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 24.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Everlange Authentication
  slug: everlange-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Everlange Domain Security
  slug: everlange-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: everlange-com
tags:
- Answer Engine Optimization
- Audit
- Artificial Intelligence
- Websites
- Tool
website: https://everlange.com/
---
