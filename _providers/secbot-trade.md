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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SecBot provides a market intelligence API documented at the SecBot docs site.
  name: SecBot API
  slug: secbot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/secbot-trade/plans/secbot-trade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secbot-trade-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/secbot-trade/llms/secbot-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secbot-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/secbot-trade/well-known/secbot-trade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secbot-trade-well-known.yml
- group: other
  href: https://artifacts.apis.io/secbot-trade/hosts/secbot-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secbot-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/secbot-trade/vendors/secbot-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secbot-trade-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.secbot.trade/getting-started/what-is-secbot
- group: auth
  href: https://artifacts.apis.io/secbot-trade/security/secbot-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secbot-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secbot.trade
- group: docs
  title: ''
  type: Documentation
  url: https://docs.secbot.trade
- group: company
  title: ''
  type: Blog
  url: https://blog.secbot.trade
coverage:
  checked: '2026-12-02'
  detail: Docs site uses VitePress and serves content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.secbot.trade
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: SecBot provides real‑time market intelligence for traders, aggregating SEC filings, insider trades, congressional disclosures, FDA decisions, analyst calls and macro events. The platform scores and pushes data instantly, offering dashboards, alerts, and customizable feeds to help users act on material information as it moves.
image: https://secbot.trade/og-share.png
layout: provider
modified: '2026-12-02'
name: SecBot
nav: Providers
network: true
overview: 'SecBot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Intelligence, SEC Filings, Insider Trading, and Financial Data.


  SecBot''s developer surface includes getting-started guide, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: SecBot Plans Pricing
  plan_count: 4
  slug: secbot-trade-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 20.6
      score: 11.6
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SecBot Domain Security
  slug: secbot-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: secbot-trade
tags:
- Company
- Market Intelligence
- SEC Filings
- Insider Trading
- Financial Data
website: https://secbot.trade
---
