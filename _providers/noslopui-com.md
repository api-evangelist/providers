---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/noslopui-com/plans/noslopui-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noslopui-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/noslopui-com/well-known/noslopui-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noslopui-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/noslopui-com/hosts/noslopui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noslopui-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noslopui.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noslopui.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://noslopui.com/pricing
- group: start
  title: ''
  type: Login
  url: https://noslopui.com/signin
- group: company
  title: ''
  type: Blog
  url: https://noslopui.com/blog
- group: auth
  href: https://artifacts.apis.io/noslopui-com/security/noslopui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noslopui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noslopui.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://noslopui.com/api/mcp
  - status: 200
    url: https://noslopui.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: noslopUI provides a catalog of UI design blocks and design system components for AI‑assisted coding agents. The site offers thousands of reusable UI blocks across categories such as marketing, application UI, e‑commerce, motion effects, and design‑system tokens. It includes pricing information, a developer portal (MCP), and documentation for integrating the blocks into applications. The company positions itself as a resource for designers and developers building AI‑driven interfaces.
image: https://noslopui.com/og-default.png
layout: provider
modified: '2026-11-19'
name: noslopUI
nav: Providers
network: true
overview: 'noslopUI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include UI, Design, Blocks, Artificial Intelligence, and Catalog.


  noslopUI''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: noslopUI Plans Pricing
  plan_count: 3
  slug: noslopui-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: noslopUI Domain Security
  slug: noslopui-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noslopui-com
tags:
- UI
- Design
- Blocks
- Artificial Intelligence
- Catalog
website: https://noslopui.com/
---
