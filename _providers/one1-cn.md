---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/one1-cn/plans/one1-cn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one1-cn-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/one1-cn/well-known/one1-cn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/one1-cn-well-known.yml
- group: other
  href: https://artifacts.apis.io/one1-cn/hosts/one1-cn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/one1-cn-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://one1.cn/help/
- group: start
  title: ''
  type: SignUp
  url: https://one1.cn/register.html
- group: start
  title: ''
  type: Sandbox
  url: https://one1.cn/console
- group: operate
  title: ''
  type: ChangeLog
  url: https://one1.cn/help/changelog
- group: company
  title: ''
  type: Blog
  url: https://one1.cn/blog/
- group: auth
  href: https://artifacts.apis.io/one1-cn/security/one1-cn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one1-cn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://one1.cn/
- group: commercial
  title: ''
  type: Pricing
  url: https://one1.cn/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://one1.cn/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://one1.cn/privacy
coverage:
  checked: '2026-11-20'
  detail: The provider's site returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://one1.cn/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: One1 provides an AI-powered trademark risk detection and search platform targeting cross‑border e‑commerce sellers. It scans global trademark databases, identifies potential conflicts in text and graphics, and offers monitoring services. Users receive minute‑level, traceable conclusions on brand compliance, with free credits and paid plans for broader coverage across over 30 countries.
image: https://one1.cn/one1-logo.svg
layout: provider
modified: '2026-11-19'
name: one1-cn
nav: Providers
network: true
overview: 'one1-cn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trademarks, Risk Detection, E-Commerce, and China.


  one1-cn''s developer surface includes support, signup flow, sandbox, changelog, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: one1-cn Plans Pricing
  plan_count: 3
  slug: one1-cn-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: one1-cn Rate Limits
  slug: one1-cn-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: one1-cn Domain Security
  slug: one1-cn-domain-security
  summary_line: TLSv1.3
slug: one1-cn
tags:
- Artificial Intelligence
- Trademarks
- Risk Detection
- E-Commerce
- China
website: https://one1.cn/
---
