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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/netmind/llms/netmind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netmind-llms.txt
- group: agent
  href: https://artifacts.apis.io/netmind/mcp/netmind-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netmind-mcp.yml
- group: other
  href: https://artifacts.apis.io/netmind/hosts/netmind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netmind-hosts.yml
- group: other
  href: https://artifacts.apis.io/netmind/vendors/netmind-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netmind-vendors.yml
- group: build
  href: https://artifacts.apis.io/netmind/packages/netmind-packages.yml
  title: ''
  type: SDKs
  url: packages/netmind-packages.yml
- group: build
  href: https://artifacts.apis.io/netmind/packages/netmind-packages.yml
  title: ''
  type: Packages
  url: packages/netmind-packages.yml
- group: auth
  href: https://artifacts.apis.io/netmind/security/netmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netmind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netmind.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.netmind.ai/mcp
  - status: 200
    url: https://netmind.ai/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: NetMind.AI offers a unified API that provides access to over 100 frontier AI models—including chat, vision, audio, and embeddings—from multiple providers through a single endpoint. It also supplies on‑demand and reserved GPU compute resources, dedicated endpoints, and custom GPU clusters for training and serving workloads. In addition, NetMind delivers AI agent platforms such as Arena42 and NarraNexus, as well as tailored enterprise solutions that integrate AI into business operations.
image: https://www.netmind.ai/thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at netmind.ai.
  name: NetMind.AI MCP Server
  slug: netmind-mcp-yml
modified: '2026-10-21'
name: NetMind.AI
nav: Providers
network: true
overview: NetMind.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Models, Unified API, GPU Compute, and AI Agents.
random_paper: 31
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 17.9
      score: 4.4
      weight: 0.15
    base: 6.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netmind/netmind-2026-11-03T140132.png
security:
- kind: domain-security
  name: NetMind.AI Domain Security
  slug: netmind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: netmind
tags:
- AI Models
- Unified API
- GPU Compute
- AI Agents
website: https://netmind.ai/
---
