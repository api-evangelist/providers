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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.kaizan.ai/
- group: commercial
  href: https://artifacts.apis.io/kaizan-ai/plans/kaizan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaizan-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.kaizan.ai/
- group: agent
  href: https://artifacts.apis.io/kaizan-ai/llms/kaizan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaizan-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaizan-ai/well-known/kaizan-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaizan-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kaizan-ai/well-known/kaizan-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaizan-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaizan-ai/hosts/kaizan-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaizan-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaizan-ai/vendors/kaizan-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaizan-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.kaizan.ai/en/
- group: auth
  title: ''
  type: Security
  url: https://kaizan.ai/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://kaizan.ai/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://kaizan.ai/for/leadership/
- group: company
  title: ''
  type: Blog
  url: https://kaizan.ai/blog/
- group: auth
  href: https://artifacts.apis.io/kaizan-ai/security/kaizan-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kaizan-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kaizan-ai/security/kaizan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaizan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaizan.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaizan.ai/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://kaizan.ai/about/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kaizan.ai/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Kaizan provides client intelligence software that captures and summarizes every call, email, and chat to generate AI‑drafted follow‑ups, CRM updates, and account briefs. It flags at‑risk accounts, surfaces upsell and cross‑sell signals, and delivers health scores and early warnings for client‑facing teams. The platform integrates with ChatGPT, Claude, and Copilot and is marketed to client services, account management, and sales operations teams.
layout: provider
modified: '2026-11-13'
name: Kaizan
nav: Providers
network: true
overview: 'Kaizan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Client Intelligence and Customer Success Software.


  Kaizan''s developer surface includes documentation, support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Kaizan Plans Pricing
  plan_count: 4
  slug: kaizan-ai-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaizan-ai/kaizan-ai-2026-12-08T222338.png
security:
- kind: domain-security
  name: Kaizan Domain Security
  slug: kaizan-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Kaizan Trust Center
  slug: kaizan-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: kaizan-ai
tags:
- Client Intelligence
- Customer Success Software
website: https://kaizan.ai/
---
