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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bolthub-ai/hosts/bolthub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bolthub-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/bolthub-ai/packages/bolthub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/bolthub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/bolthub-ai/packages/bolthub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/bolthub-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/bolthub-ai/security/bolthub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolthub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bolthub.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signaltech-org
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/signaltech-org/bolthub-sdk
coverage:
  checked: '2026-12-24'
  detail: bolthub's own archived bolthub-sdk README states bolthub.ai shut down on 18 December 2026, every @bolthub/* npm package is marked deprecated, and bolthub.ai, www, docs and api hosts no longer resolve in DNS.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/signaltech-org/bolthub-sdk/HEAD/README.md
  - status: 200
    url: https://registry.npmjs.org/@bolthub/mcp
  - status: 000 (no DNS A/AAAA record)
    url: https://bolthub.ai/
  - status: 000 (no DNS A/AAAA record)
    url: https://docs.bolthub.ai/
  reason: defunct
  state: none
created: '2026-12-24'
description: 'bolthub was a payment layer for agent-to-tool commerce: it let developers charge AI agents per call for their MCP tools and HTTP APIs, settling straight to the seller''s Lightning wallet over L402, alongside a hosted API marketplace, gateway and dashboard. It published open-source SDKs (npm @bolthub/*, PyPI bolthub), MCP servers and a CLI. The service shut down on 18 December 2026 and every package is deprecated; the SDK repository is archived.'
layout: provider
modified: '2026-12-24'
name: bolthub
nav: Providers
network: true
overview: bolthub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Payments, Lightning Network, and L402.
random_paper: 39
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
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
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: bolthub Domain Security
  slug: bolthub-ai-domain-security
  summary_line: DMARC
slug: bolthub-ai
tags:
- Company
- Defunct
- Payments
- Lightning Network
- L402
- MCP
- AI Agents
- Marketplace
website: https://bolthub.ai/
---
