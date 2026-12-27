---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    markdown_negotiation: true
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for developers providing access to Nolio platform features.
  name: Nolio API
  slug: nolio-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/nolio/rate-limits/nolio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nolio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nolio/plans/nolio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nolio-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nolio/authentication/nolio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nolio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nolio/llms/nolio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nolio-llms.txt
- group: auth
  href: https://artifacts.apis.io/nolio/well-known/nolio-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nolio-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nolio/well-known/nolio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nolio-well-known.yml
- group: other
  href: https://artifacts.apis.io/nolio/hosts/nolio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nolio-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.nolio.io/fr/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nolio.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nolio.io/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nolio.io/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.nolio.io/blog/
- group: auth
  href: https://artifacts.apis.io/nolio/security/nolio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nolio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nolio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nolio.io/api/v2/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.nolio.io/api/v2/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nolio.io/en/api-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nolio.io/data/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.nolio.io/account/signup/
coverage:
  checked: '2026-12-15'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI, GraphQL schema is only reachable via a GraphQL endpoint without introspection.
  evidence:
  - status: 200
    url: https://www.nolio.io/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Nolio is a French‑language SaaS platform that provides training‑planning, performance‑tracking and communication tools for coaches, clubs and athletes. It offers workout builders, automated data sync with wearables, AI‑assisted scheduling, and a marketplace of courses and resources. Users can manage teams, analyse training loads, and access premium features through subscription plans.
image: https://static.cdn.nolio.io/nolio/images/nolio_social.jpg?v=2af56
layout: provider
modified: '2026-12-14'
name: Nolio
nav: Providers
network: true
overview: 'Nolio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Software-as-a-Service, Training, and Coaching.


  Nolio''s developer surface includes authentication, support, pricing, engineering blog, documentation, API reference, signup flow, and 12 more developer resources.'
plans:
- name: Nolio Plans Pricing
  plan_count: 7
  slug: nolio-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: Nolio Rate Limits
  slug: nolio-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 35.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nolio Authentication
  slug: nolio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nolio Domain Security
  slug: nolio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nolio
tags:
- Company
- Sports
- Software-as-a-Service
- Training
- Coaching
website: https://www.nolio.io/
---
