---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: other
  href: https://artifacts.apis.io/event-horizon-labs/hosts/event-horizon-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/event-horizon-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/event-horizon-labs/vendors/event-horizon-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/event-horizon-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/event-horizon-labs/security/event-horizon-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/event-horizon-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ehl.markets/
created: '2026-12-15'
description: Event Horizon Labs (EHL) describes itself as an AI research lab for the science of markets, working to automate research itself as applied to markets, which it calls the hardest test there is for AGI. The small team of quantitative and AI researchers, drawn from Citadel, Jump Trading, Stanford, Caltech and Berkeley, builds agent-driven infrastructure to form hypotheses, run experiments and develop algorithmic trading strategies. Backed by Y Combinator. The company publishes no public API, developer documentation or machine-readable contracts on its site.
image: https://ehl.markets/og-image.png
layout: provider
modified: '2026-12-16'
name: Event Horizon Labs
nav: Providers
network: true
overview: Event Horizon Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Research, Algorithmic Trading, and Quantitative Finance.
plans:
- name: Event Horizon Labs Plans Pricing
  plan_count: 0
  slug: event-horizon-labs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Event Horizon Labs Rate Limits
  slug: event-horizon-labs-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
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
  previous_composite: 2.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Event Horizon Labs Domain Security
  slug: event-horizon-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: event-horizon-labs
tags:
- Company
- Artificial Intelligence
- AI Research
- Algorithmic Trading
- Quantitative Finance
- AI Agents
- Financial Markets
website: https://www.ehl.markets/
---
