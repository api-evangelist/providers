---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only crypto backtesting data API
  name: Noon Barbari API
  slug: noon-barbari-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/noonbarbari-xyz/plans/noonbarbari-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noonbarbari-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noonbarbari-xyz/conformance/noonbarbari-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noonbarbari-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noonbarbari-xyz/llms/noonbarbari-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noonbarbari-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/noonbarbari-xyz/mcp/noonbarbari-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noonbarbari-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/noonbarbari-xyz/hosts/noonbarbari-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noonbarbari-xyz-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://noonbarbari.xyz/en/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noonbarbari.xyz/en/terms
- group: operate
  title: ''
  type: Support
  url: https://noonbarbari.xyz/en/glossary/support
- group: operate
  title: ''
  type: Roadmap
  url: https://noonbarbari.xyz/en/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noonbarbari.xyz/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://noonbarbari.xyz/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://noonbarbari.xyz/en/news
- group: start
  title: ''
  type: Login
  url: https://noonbarbari.xyz/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://noonbarbari.xyz/en/docs
- group: company
  title: ''
  type: Blog
  url: https://noonbarbari.xyz/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://noonbarbari.xyz/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://noonbarbari.xyz/en/developers
- group: auth
  href: https://artifacts.apis.io/noonbarbari-xyz/authentication/noonbarbari-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noonbarbari-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noonbarbari-xyz/security/noonbarbari-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noonbarbari-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noonbarbari.xyz/
created: '2026-11-19'
description: Noon Barbari provides a crypto strategy workbench that lets users backtest, walk‑forward optimise, and paper‑trade trading strategies. It offers a free tier with one strategy and a Pro plan starting at 68 USDT per month. The platform supports multiple crypto assets, integrates with popular exchanges, and emphasizes security by never handling users’ private keys.
image: https://noonbarbari.xyz/og?title=Noon+Barbari&subtitle=Know+your+edge+before+you+risk+a+dollar.+We+never+touch+your+money.
layout: provider
mcp_servers:
- description: Remote MCP server at noonbarbari.xyz.
  name: Noon Barbari MCP Server
  slug: noonbarbari-xyz-mcp-yml
modified: '2026-11-19'
name: Noon Barbari
nav: Providers
network: true
overview: 'Noon Barbari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Backtesting, Trading, and Software-as-a-Service.


  Noon Barbari''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 13 more developer resources.'
plans:
- name: Noon Barbari Plans Pricing
  plan_count: 4
  slug: noonbarbari-xyz-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 76.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Noon Barbari Authentication
  slug: noonbarbari-xyz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Noon Barbari Domain Security
  slug: noonbarbari-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noonbarbari-xyz
tags:
- Finance
- Cryptocurrency
- Backtesting
- Trading
- Software-as-a-Service
website: https://noonbarbari.xyz/
---
