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
  href: https://artifacts.apis.io/owlx-app/plans/owlx-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owlx-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/owlx-app/well-known/owlx-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owlx-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/owlx-app/hosts/owlx-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/owlx-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/owlx-app/vendors/owlx-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/owlx-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/owlx-app/security/owlx-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owlx-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://owlx.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://owlx.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://owlx.app/docs
- group: operate
  title: ''
  type: Support
  url: https://owlx.app/contact
coverage:
  checked: '2026-11-20'
  detail: Documentation page exists but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://owlx.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OwlX provides an AI‑powered trading assistant that monitors market signals, blocks undesirable trades, and maintains a ledger of activity. Users receive trade tickets via Telegram and must manually confirm execution, ensuring disciplined, prediction‑free trading. The service emphasizes risk management, automated signal monitoring, and transparent record‑keeping for individual traders.
image: https://owlx.app/assets/owlx-512.png?v=20260909
layout: provider
modified: '2026-11-20'
name: OwlX
nav: Providers
network: true
overview: 'OwlX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Artificial Intelligence, Automation, Finance, and Agents.


  OwlX''s developer surface includes pricing, documentation, support, and 6 more developer resources.'
plans:
- name: OwlX Plans Pricing
  plan_count: 2
  slug: owlx-app-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OwlX Domain Security
  slug: owlx-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: owlx-app
tags:
- Trading
- Artificial Intelligence
- Automation
- Finance
- Agents
website: https://owlx.app/
---
