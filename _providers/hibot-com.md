---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hibot-com/plans/hibot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hibot-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hibot-com/well-known/hibot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hibot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hibot-com/hosts/hibot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hibot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hibot-com/vendors/hibot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hibot-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://hibot.com/login
- group: auth
  href: https://artifacts.apis.io/hibot-com/security/hibot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hibot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hibot.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hibot.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hibot.com/developers
- group: operate
  title: ''
  type: Support
  url: https://hibot.com/faq
- group: company
  title: ''
  type: Blog
  url: https://hibot.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hibot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hibot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hibot.com/privacy
- group: auth
  href: https://artifacts.apis.io/hibot-com/security/hibot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hibot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hibot.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hibot.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hibot.com/developers
- group: operate
  title: ''
  type: Support
  url: https://hibot.com/faq
- group: company
  title: ''
  type: Blog
  url: https://hibot.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hibot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hibot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hibot.com/privacy
coverage:
  checked: '2026-11-11'
  detail: MCP endpoint https://hibot.com/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://hibot.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-11'
description: HiBot (hibot.com) is a human‑run AI visibility audit service that measures how ChatGPT, Perplexity, Google, Claude, and Grok describe and recommend a brand, scored with the ANSWER framework. It offers free audits, detailed reports, and consulting to help brands understand AI‑driven perception and improve their AI share of voice.
layout: provider
modified: '2026-11-11'
name: HiBot
nav: Providers
network: true
overview: 'HiBot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Auditing, Marketing, Analytics, and Visibility.


  HiBot''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: HiBot Plans Pricing
  plan_count: 4
  slug: hibot-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 23.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hibot-com/hibot-com-2026-12-08T214552.png
security:
- kind: domain-security
  name: HiBot Domain Security
  slug: hibot-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hibot-com
tags:
- Artificial Intelligence
- Auditing
- Marketing
- Analytics
- Visibility
website: https://hibot.com/
---
