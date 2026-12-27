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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Truedge provides a free, plain‑English crypto scam checking service via its API.
  name: Truedge API
  slug: truedge-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/truedge-xyz/llms/truedge-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truedge-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/truedge-xyz/mcp/truedge-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truedge-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/truedge-xyz/hosts/truedge-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truedge-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/truedge-xyz/vendors/truedge-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truedge-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truedge.xyz/terms
- group: auth
  href: https://artifacts.apis.io/truedge-xyz/security/truedge-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truedge-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truedge.xyz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truedge.xyz/privacy
coverage:
  checked: '2026-11-27'
  detail: Provider documentation at https://truedge.xyz/ contains no machine‑readable API spec.
  evidence:
  - status: 404
    url: https://truedge.xyz/openapi.json
  - status: 404
    url: https://truedge.xyz/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Truedge provides a free, plain‑English crypto scam checking service. Users can verify coins, wallet addresses, and website links for warning signs, read easy‑to‑understand warnings, and get guidance on what to do if they have been scammed. The platform offers tools for risk‑watch, scam databases, and AI‑assisted explanations without requiring sign‑up or offering financial advice.
image: https://truedge.xyz/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at truedge.xyz.
  name: Truedge MCP Server
  slug: truedge-xyz-mcp-yml
modified: '2026-11-27'
name: Truedge
nav: Providers
network: true
overview: Truedge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Scam Detection, Artificial Intelligence, and Education.
random_paper: 0
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truedge Domain Security
  slug: truedge-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: truedge-xyz
tags:
- Cryptocurrency
- Scam Detection
- Artificial Intelligence
- Education
website: https://truedge.xyz/
---
