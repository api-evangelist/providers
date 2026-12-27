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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST/MCP API for Brain On BNB AI providing various blockchain tools and data.
  name: Brain On BNB AI API
  slug: brain-on-bnb-ai-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/brainonbnb-com/llms/brainonbnb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainonbnb-com-llms.txt
- group: other
  href: https://artifacts.apis.io/brainonbnb-com/a2a/brainonbnb-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/brainonbnb-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/brainonbnb-com/mcp/brainonbnb-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brainonbnb-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/brainonbnb-com/hosts/brainonbnb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainonbnb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainonbnb-com/vendors/brainonbnb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainonbnb-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://brainonbnb.com/roadmap
- group: auth
  href: https://artifacts.apis.io/brainonbnb-com/security/brainonbnb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainonbnb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainonbnb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://brainonbnb.com/skill.md
- group: docs
  title: ''
  type: APIReference
  url: https://brainonbnb.com/api-registry.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://brainonbnb.com/registry
- group: start
  title: ''
  type: GettingStarted
  url: https://brainonbnb.com/skill.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mmxrealQQ
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brainonbnb.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brainonbnb.com/.well-known/skills/index.json
created: '2026-10-29'
description: Brain On BNB AI (BOBAI) is a meme‑coin project on the BNB Smart Chain that provides a suite of open‑source, on‑chain tools and agents. It offers a public REST/MCP API, a DeFi agent that manages a PancakeSwap V3 position, a token‑price dashboard, a pool scanner, an AI‑driven agent marketplace (Brain Plaza), NFT buy‑drop, and various utility services. All code is open‑source on GitHub, and the platform emphasizes transparency with verifiable on‑chain data, no private keys, and read‑only access. The project’s website, documentation, and API references are hosted at brainonbnb.com.
image: https://brainonbnb.com/logo-200x200.png
layout: provider
mcp_servers:
- description: Remote MCP server at brainonbnb.com.
  name: brainonbnb-com MCP Server
  slug: brainonbnb-com-mcp-yml
modified: '2026-10-29'
name: brainonbnb-com
nav: Providers
network: true
overview: 'brainonbnb-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, DeFi, Memecoin, and Open Source.


  brainonbnb-com''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
plans:
- name: brainonbnb-com Plans Pricing
  plan_count: 0
  slug: brainonbnb-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: brainonbnb-com Rate Limits
  slug: brainonbnb-com-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brainonbnb-com/brainonbnb-com-2026-11-03T122440.png
security:
- kind: authentication
  name: brainonbnb-com Authentication
  slug: brainonbnb-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: brainonbnb-com Domain Security
  slug: brainonbnb-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: brainonbnb-com
tags:
- Company
- Blockchain
- DeFi
- Memecoin
- Open Source
- BNB Chain
website: https://brainonbnb.com/
---
