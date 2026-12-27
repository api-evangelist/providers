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
  href: https://artifacts.apis.io/getbirdie-io/plans/getbirdie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getbirdie-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/getbirdie-io/hosts/getbirdie-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbirdie-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbirdie-io/vendors/getbirdie-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbirdie-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getbirdie-io/security/getbirdie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbirdie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbirdie.io
- group: start
  title: ''
  type: Login
  url: https://app.getbirdie.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbirdie.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbirdie.io/privacy
created: '2026-12-16'
description: Birdie (getbirdie.io) is an AI copilot for social selling on LinkedIn, backed by Y Combinator (Summer 2021) and based in San Francisco. Delivered as a Chrome extension that connects to an existing sales stack and CRM, it researches leads and their companies, qualifies them against an ideal customer profile, generates hyper-personalized outreach copy from templates and LLM prompts, schedules messages and follow-up tasks, surfaces engagement signals, and tracks LinkedIn outreach activity for sales reps and managers. Its website links no public developer API or API documentation.
image: https://cdn.prod.website-files.com/6750face7fdf7f4aad046990/682905cb4f2a5385bd5274ba_Logo%20Icon%20256x256.webp
layout: provider
modified: '2026-12-16'
name: Birdie
nav: Providers
network: true
overview: Birdie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Social Selling, LinkedIn, and Artificial Intelligence.
plans:
- name: Birdie Plans Pricing
  plan_count: 2
  slug: getbirdie-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Birdie Rate Limits
  slug: getbirdie-io-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Birdie Domain Security
  slug: getbirdie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getbirdie-io
tags:
- Company
- Sales
- Social Selling
- LinkedIn
- Artificial Intelligence
- Sales Engagement
- CRM
- Lead Research
website: https://www.getbirdie.io
---
