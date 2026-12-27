---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
api_count: 1
apis:
- description: API for generating Apple Wallet passes as described on the site.
  name: Wallet MCP Pass API
  slug: wallet-mcp-pass-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/walletmcppass-com/plans/walletmcppass-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walletmcppass-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/walletmcppass-com/llms/walletmcppass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walletmcppass-com-llms.txt
- group: other
  href: https://artifacts.apis.io/walletmcppass-com/hosts/walletmcppass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walletmcppass-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/walletmcppass-com/security/walletmcppass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walletmcppass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walletmcppass.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walletmcppass.com/terms
- group: agent
  title: ''
  type: llms
  url: https://walletmcppass.com/llms.txt
coverage:
  detail: No public API documentation or machine‑readable contract was found despite probing known spec locations and the API reference page.
  evidence:
  - status: 404
    url: https://walletmcppass.com/api
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: walletmcppass provides an Apple Wallet pass generation service for AI assistants and apps, allowing users to create boarding passes, tickets, loyalty cards, and other passes directly in Apple Wallet or Google Wallet. The platform offers a simple API and MCP endpoint, supports integration with Claude, ChatGPT, and other agents, and operates with a free tier of two passes per day and paid options for higher volume. It emphasizes privacy, with no account required and automatic deletion of pass data after an hour.
image: https://walletmcppass.com/icon-512.png
layout: provider
modified: '2026-11-28'
name: walletmcppass
nav: Providers
network: true
overview: walletmcppass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apple Wallet, Artificial Intelligence, Pass Generation, and Privacy.
plans:
- name: walletmcppass Plans Pricing
  plan_count: 6
  slug: walletmcppass-com-plans-pricing
random_paper: 12
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: walletmcppass Domain Security
  slug: walletmcppass-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: walletmcppass-com
tags:
- Apple Wallet
- Artificial Intelligence
- Pass Generation
- Privacy
website: https://walletmcppass.com/
---
