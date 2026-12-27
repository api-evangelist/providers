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
api_count: 1
apis:
- description: Provides US options market data via REST and MCP interfaces, including quotes, trades, open interest, volume, IV and Greeks.
  name: OptionsData API
  slug: optionsdata-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/optionsdata-ai/well-known/optionsdata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optionsdata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/optionsdata-ai/hosts/optionsdata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optionsdata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/optionsdata-ai/vendors/optionsdata-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optionsdata-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optionsdata.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optionsdata.ai/privacy
- group: auth
  href: https://artifacts.apis.io/optionsdata-ai/security/optionsdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optionsdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optionsdata.ai
- group: docs
  title: ''
  type: Documentation
  url: https://optionsdata.ai/readme
- group: start
  title: ''
  type: SignUp
  url: https://account.optionsdata.ai/account/request-invite
coverage:
  checked: '2026-11-12'
  detail: The documentation page loads content via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://optionsdata.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: OptionsData.ai provides US options market data for assistants and software, offering real-time quotes, trades, open interest, volume, implied volatility and Greeks. The service delivers data via a REST API and an MCP JSON‑RPC interface. Access requires an invite and API key, and the platform does not execute trades or give investment advice. Documentation and onboarding are available through the readme page, while pricing details are not publicly listed.
layout: provider
modified: '2026-11-11'
name: OptionsData.ai
nav: Providers
network: true
overview: 'OptionsData.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Options, Artificial Intelligence, and Options Data.


  OptionsData.ai''s developer surface includes documentation, signup flow, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 20.6
      score: 7.5
      weight: 0.15
    base: 13.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OptionsData.ai Domain Security
  slug: optionsdata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optionsdata-ai
tags:
- Finance
- Market Data
- Options
- Artificial Intelligence
- Options Data
- WebSocket streaming
- US equity options
- Real-Time Market Data
website: https://optionsdata.ai
---
