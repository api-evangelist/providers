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
  href: https://artifacts.apis.io/instaport-ai/plans/instaport-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instaport-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/instaport-ai/llms/instaport-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instaport-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/instaport-ai/hosts/instaport-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instaport-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/instaport-ai/security/instaport-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaport-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instaport.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://instaport.ai/about
- group: start
  title: ''
  type: GettingStarted
  url: https://instaport.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://instaport.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instaport.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instaport.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://instaport.ai/contact
created: '2026-11-12'
description: Instaport is a free AI investing app that consolidates stock, fund, option, and crypto data into a single portfolio view. It uses AI to turn hours of research into plain‑English ratings, alerts users to smart‑money moves, and provides real‑time insights on market activity, insider trades, and social sentiment, all without requiring a credit card.
image: https://instaport.ai/og-2026-11-11.jpg
layout: provider
modified: '2026-11-12'
name: Instaport
nav: Providers
network: true
overview: 'Instaport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Investing, Finance, Portfolio, and Stocks.


  Instaport''s developer surface includes documentation, getting-started guide, pricing, support, and 7 more developer resources.'
plans:
- name: Instaport Plans Pricing
  plan_count: 2
  slug: instaport-ai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.42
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instaport-ai/instaport-ai-2026-12-08T220815.png
security:
- kind: domain-security
  name: Instaport Domain Security
  slug: instaport-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instaport-ai
tags:
- Artificial Intelligence
- Investing
- Finance
- Portfolio
- Stocks
website: https://instaport.ai/
---
