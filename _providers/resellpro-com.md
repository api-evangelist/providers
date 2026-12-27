---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API access to aggregate resale market signals and data.
  name: Resell Pro API
  slug: resell-pro-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/resellpro-com/plans/resellpro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resellpro-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/resellpro-com/llms/resellpro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resellpro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resellpro-com/well-known/resellpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resellpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resellpro-com/hosts/resellpro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resellpro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resellpro-com/vendors/resellpro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resellpro-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resellpro.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://resellpro.com/pricing
- group: start
  title: ''
  type: Login
  url: https://resellpro.com/login
- group: company
  title: ''
  type: Blog
  url: https://resellpro.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://resellpro.com/login?returnTo=%2Fmcp%2Fsetup
- group: auth
  href: https://artifacts.apis.io/resellpro-com/security/resellpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resellpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resellpro.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://resellpro.com/mcp
  - status: 200
    url: https://resellpro.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Resell Pro provides market intelligence for Vinted resellers, aggregating data on listings, sales, pricing, and brand performance. Their platform offers tools such as a Chrome extension, AI‑powered research, and API access to integrate resale market signals into products. It helps users discover fast‑selling items, understand demand trends, and make data‑driven sourcing decisions.
image: https://resellpro.com/og-image.png
layout: provider
modified: '2026-11-23'
name: Resell Pro
nav: Providers
network: true
overview: 'Resell Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Intelligence, Vinted, and Reseller Tools.


  Resell Pro''s developer surface includes pricing, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Resell Pro Plans Pricing
  plan_count: 2
  slug: resellpro-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resell Pro Domain Security
  slug: resellpro-com-domain-security
  summary_line: TLSv1.3
slug: resellpro-com
tags:
- Company
- Market Intelligence
- Vinted
- Reseller Tools
website: https://resellpro.com/
---
