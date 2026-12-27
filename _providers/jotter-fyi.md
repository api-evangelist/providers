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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/jotter-fyi/plans/jotter-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jotter-fyi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jotter-fyi/llms/jotter-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jotter-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/jotter-fyi/well-known/jotter-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jotter-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/jotter-fyi/hosts/jotter-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jotter-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/jotter-fyi/vendors/jotter-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jotter-fyi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://jotter.fyi/help
- group: auth
  href: https://artifacts.apis.io/jotter-fyi/security/jotter-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jotter-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jotter.fyi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jotter.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jotter.fyi/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://jotter.fyi/pro
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://jotter.fyi/mcp
  - status: 200
    url: https://jotter.fyi/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Jotter is a ChatGPT and Claude plugin that lets users save and continue conversations across sessions. Users can “jot” important points, plans, or ideas in a chat, then later resume them in a new conversation with the same or different AI assistant. The service offers a free tier with 10 saved items and a Pro plan under $2 per month for higher limits. It emphasizes privacy, storing only user‑provided data without training AI models.
image: https://jotter.fyi/og.jpg
layout: provider
modified: '2026-11-13'
name: Jotter
nav: Providers
network: true
overview: 'Jotter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, ChatGPT, Claude, Plugins, and Productivity.


  Jotter''s developer surface includes support, pricing, and 9 more developer resources.'
plans:
- name: Jotter Plans Pricing
  plan_count: 2
  slug: jotter-fyi-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jotter-fyi/jotter-fyi-2026-12-08T222013.png
security:
- kind: domain-security
  name: Jotter Domain Security
  slug: jotter-fyi-domain-security
  summary_line: TLSv1.3
slug: jotter-fyi
tags:
- Artificial Intelligence
- ChatGPT
- Claude
- Plugins
- Productivity
website: https://jotter.fyi/
---
