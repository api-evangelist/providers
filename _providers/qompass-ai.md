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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open-source Rust MCP servers published under the ai.qompass namespace of the official MCP Registry, including Bloch (fleet memory, trackers, idea register, lessons and roadmaps), Lumen (cross-media co
  name: Qompass AI MCP Servers
  slug: qompass-ai-mcp-servers
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/qompass-ai/llms/qompass-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qompass-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/qompass-ai/mcp/qompass-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qompass-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/qompass-ai/hosts/qompass-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qompass-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/qompass-ai/packages/qompass-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/qompass-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/qompass-ai/packages/qompass-ai-packages.yml
  title: ''
  type: Packages
  url: packages/qompass-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/qompass-ai/security/qompass-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qompass-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qompass.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://qompass.ai/solutions/mcp-servers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qompassai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qompass.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qompass.ai/legal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://qompass.ai/legal
- group: operate
  title: ''
  type: IncidentNotification
  url: https://qompass.ai/legal
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@QompassAI
created: '2026-12-24'
description: Qompass AI is a one-person research and engineering practice based in Spokane, Washington, building open-source (Apache-2.0) post-quantum security, local-first AI tooling and agent infrastructure. It publishes a fleet of Rust Model Context Protocol servers under the ai.qompass namespace of the official MCP Registry (Bloch, the fleet memory and lessons server, among them), a provider-hosted MCP registry index, a skills registry, and LuaRocks and crates.io packages. Its MCP servers run locally over stdio; it operates no hosted web API.
layout: provider
mcp_servers:
- description: 'Qompass AI publishes a fleet of open-source (Apache-2.0) Rust MCP servers under the ai.qompass namespace of the official MCP Registry. Every listing ships as a local stdio package (crates.io crate or '
  name: Qompass AI MCP servers
  slug: qompass-ai-mcp-servers
modified: '2026-12-24'
name: Qompass AI
nav: Providers
network: true
overview: 'Qompass AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Open Source, Post-Quantum Cryptography, and Developer Tools.


  Qompass AI''s developer surface includes documentation, YouTube channel, and 12 more developer resources.'
plans:
- name: Qompass AI Plans Pricing
  plan_count: 0
  slug: qompass-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Qompass AI Rate Limits
  slug: qompass-ai-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qompass AI Domain Security
  slug: qompass-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qompass-ai
tags:
- Company
- MCP
- Open Source
- Post-Quantum Cryptography
- Developer Tools
- Rust
- AI Agents
- Security
website: https://qompass.ai/
---
