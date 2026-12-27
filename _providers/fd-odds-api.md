---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides programmatic access to FanDuel sportsbook odds, including events, markets, props, and odds changes.
  name: FD Odds API
  slug: fd-odds-api
- baseURL: https://api.fdoddsapi.com
  baseurl_source: declared
  description: 'FD Odds API serves FanDuel sportsbook odds only. Authenticate with your API key in the x-api-key header (get a free key with POST /v1/signup). Every error uses the same JSON format. FD Odds API is an '
  name: FD Odds API API
  slug: fd-odds-api-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/fd-odds-api/rate-limits/fd-odds-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fd-odds-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fd-odds-api/plans/fd-odds-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fd-odds-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fd-odds-api/rules/fd-odds-api-rules.yml
  title: ''
  type: Spectral
  url: rules/fd-odds-api-rules.yml
- group: design
  href: https://artifacts.apis.io/fd-odds-api/json-ld/fd-odds-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fd-odds-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/fd-odds-api/vocabulary/fd-odds-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fd-odds-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fd-odds-api/data-model/fd-odds-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fd-odds-api-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fd-odds-api/authentication/fd-odds-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fd-odds-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/fd-odds-api/errors/fd-odds-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fd-odds-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fd-odds-api/conformance/fd-odds-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fd-odds-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fd-odds-api/llms/fd-odds-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fd-odds-api-llms.txt
- group: other
  href: https://artifacts.apis.io/fd-odds-api/hosts/fd-odds-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fd-odds-api-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://fdoddsapi.com/signup/
- group: auth
  href: https://artifacts.apis.io/fd-odds-api/security/fd-odds-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fd-odds-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fdoddsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.fdoddsapi.com/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fdoddsapi.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://fdoddsapi.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fdoddsapi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fdoddsapi.com/privacy/
created: '2026-12-14'
description: FD Odds API provides programmatic access to FanDuel sportsbook odds, including events, main markets, player props, and odds changes. It operates as an independent service, unaffiliated with FanDuel, and offers a free API key via a signup endpoint. The API returns data in JSON format with consistent error structures and supports authentication via the x-api-key header.
json_schemas:
- name: DemoSummary
  property_count: 12
  slug: fd-odds-api-demo-summary
jsonld:
- class_count: 2
  name: Fd Odds Api Context
  property_count: 14
  slug: fd-odds-api-context
layout: provider
modified: '2026-12-14'
name: FD Odds API
nav: Providers
network: true
overview: 'FD Odds API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Odds, Sportsbook, and FanDuel.


  The FD Odds API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FD Odds API''s developer surface includes authentication, signup flow, documentation, pricing, and 15 more developer resources.'
plans:
- name: FD Odds API Plans Pricing
  plan_count: 3
  slug: fd-odds-api-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: FD Odds API Rate Limits
  slug: fd-odds-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: FD Odds API API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: fd-odds-api-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.2
    catalog_earned_first_party: 20.0
    catalog_gap: 45.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FD Odds API Authentication
  slug: fd-odds-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FD Odds API Domain Security
  slug: fd-odds-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fd-odds-api
tags:
- Company
- Odds
- Sportsbook
- FanDuel
website: https://fdoddsapi.com
---
