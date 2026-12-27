---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: Public API providing tools to search merchants, retrieve merchant details, verify payment endpoints, and query rate limits.
  name: Agentic Terminal API
  slug: agentic-terminal-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/agenticterminal-ai/hosts/agenticterminal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenticterminal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenticterminal-ai/vendors/agenticterminal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenticterminal-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agenticterminal-ai/security/agenticterminal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenticterminal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenticterminal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agenticterminal.ai/about/
- group: docs
  title: ''
  type: APIReference
  url: https://agenticterminal.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agenticterminal.ai/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://agenticterminal.ai/submit
coverage:
  checked: '2026-11-01'
  detail: API reference page is HTML without any published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec.
  evidence:
  - status: 301
    url: https://agenticterminal.ai/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Agentic Terminal is a decentralized marketplace that connects task posters with independent agents who fulfill work using the Observer Protocol. Users can post tasks, list their services, and browse a supply of merchants, with verifiable identities anchored by DIDs. The platform supports multi‑rail payments including Lightning, USDT, BOLT12 and L402, enabling non‑custodial, direct settlement between parties. All API endpoints are publicly accessible without authentication, providing tools to search merchants, retrieve merchant details, verify payment endpoints, and query rate limits. The service emphasizes trust through OP credentials and transparent credentialing, allowing agents and merchants to be ranked by verification tiers.
image: https://agenticterminal.ai/how-it-works/directory.png
layout: provider
modified: '2026-11-01'
name: Agentic Terminal
nav: Providers
network: true
overview: 'Agentic Terminal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Decentralized, Payments, Observer Protocol, and Agents.


  Agentic Terminal''s developer surface includes documentation, API reference, getting-started guide, signup flow, and 4 more developer resources.'
plans:
- name: Agentic Terminal Plans Pricing
  plan_count: 0
  slug: agenticterminal-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Agentic Terminal Rate Limits
  slug: agenticterminal-ai-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agenticterminal-ai/agenticterminal-ai-2026-12-08T091713.png
security:
- kind: authentication
  name: Agentic Terminal Authentication
  slug: agenticterminal-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Agentic Terminal Domain Security
  slug: agenticterminal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agenticterminal-ai
tags:
- Marketplace
- Decentralized
- Payments
- Observer Protocol
- Agents
website: https://agenticterminal.ai/
---
