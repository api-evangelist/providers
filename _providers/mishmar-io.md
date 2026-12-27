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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mishmar-io/hosts/mishmar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mishmar-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mishmar-io/security/mishmar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mishmar-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mishmar-io
coverage:
  checked: '2026-12-25'
  detail: Mishmar's own archived GitHub repo says the service ended on 8 December 2026, and mishmar.io and docs.mishmar.io (CNAME mishmar-docs.web.app) now return a Firebase Hosting 'Site Not Found' 404; the published spec names only a localhost self-hosted engine.
  evidence:
  - status: 404
    url: https://mishmar.io/
  - status: 404
    url: https://docs.mishmar.io/
  - status: 200
    url: https://api.github.com/repos/mishmar-io/mishmar
  - status: 200
    url: https://github.com/mishmar-io
  reason: defunct
  state: none
created: '2026-12-25'
description: 'Mishmar (mishmar.io) was a risk management layer for trading bots and AI agents: a person connected an exchange account (Hyperliquid, Binance USD-M futures) and decided which agent could read it or trade on it and within what limits, with every order proposed, approved or held and recorded. It shipped an open-source client (agent signer, CLI, local stdio MCP server, Python and TypeScript SDKs) at github.com/mishmar-io/mishmar. Defunct: the company''s own GitHub repository states the service closed on 8 December 2026, the repository is archived, and mishmar.io now serves a Firebase ''Site Not Found'' 404.'
layout: provider
modified: '2026-12-25'
name: Mishmar
nav: Providers
network: true
overview: Mishmar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Trading, AI Agents, and Risk Management.
random_paper: 14
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mishmar Domain Security
  slug: mishmar-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mishmar-io
tags:
- Company
- Defunct
- Trading
- AI Agents
- Risk Management
- MCP
---
