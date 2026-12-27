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
  href: https://artifacts.apis.io/utensildesk-com/plans/utensildesk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/utensildesk-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/utensildesk-com/llms/utensildesk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utensildesk-com-llms.txt
- group: other
  href: https://artifacts.apis.io/utensildesk-com/hosts/utensildesk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utensildesk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/utensildesk-com/vendors/utensildesk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utensildesk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utensildesk.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utensildesk.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://utensildesk.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://utensildesk.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://utensildesk.com/ios/getting-started
- group: auth
  href: https://artifacts.apis.io/utensildesk-com/security/utensildesk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utensildesk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utensildesk.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://utensildesk.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Utensil Desk provides investors with contextual stock research, linking SEC‑reported fundamentals, insider trades, ownership data, and company contracts to original filings. The platform offers a REST API and MCP server for developers and AI assistants, helping users understand business health, portfolio composition, and market volatility with structured data and transparent sourcing.
image: https://utensildesk.com/og-card.png
layout: provider
modified: '2026-11-27'
name: Utensil Desk
nav: Providers
network: true
overview: 'Utensil Desk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Research, SEC Filings, Insider Trading, Fund Activity, and Screeners.


  Utensil Desk''s developer surface includes pricing, documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: Utensil Desk Plans Pricing
  plan_count: 4
  slug: utensildesk-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 19.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Utensil Desk Domain Security
  slug: utensildesk-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: utensildesk-com
tags:
- Stock Research
- SEC Filings
- Insider Trading
- Fund Activity
- Screeners
website: https://utensildesk.com/
---
