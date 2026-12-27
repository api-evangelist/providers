---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 8.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ncrypted Agentic Access
  operation_count: 6
  slug: ncrypted-ai-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- description: One-time, end-to-end encrypted secrets for AI agents. Creating a secret costs $0.005 USDC via x402 (eip155:8453). Everything else is free.
  name: ncrypted
  slug: ncrypted
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ncrypted-ai/agentic-access/ncrypted-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncrypted-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ncrypted-ai/rules/ncrypted-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ncrypted-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ncrypted-ai/errors/ncrypted-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncrypted-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncrypted-ai/conformance/ncrypted-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncrypted-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ncrypted-ai/llms/ncrypted-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ncrypted-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ncrypted-ai/mcp/ncrypted-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ncrypted-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/ncrypted-ai/hosts/ncrypted-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ncrypted-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ncrypted-ai/vendors/ncrypted-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ncrypted-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ncrypted-ai/packages/ncrypted-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ncrypted-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ncrypted-ai/packages/ncrypted-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ncrypted-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/ncrypted-ai/authentication/ncrypted-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ncrypted-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ncrypted-ai/security/ncrypted-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncrypted-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ncrypted.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ncrypted.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://ncrypted.ai/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ncrypted.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ncrypted.ai/terms
created: '2026-11-19'
description: ncrypted provides one‑time secrets for AI agents, enabling secure sharing of passwords, API keys, or notes. Users encrypt data locally with AES‑256‑GCM, receive a single‑use link, and pay a small fee per secret after three free daily uses. The service emphasizes zero‑knowledge handling, with the server only seeing ciphertext and links expiring after one read or after a configurable time.
layout: provider
mcp_servers:
- description: Remote MCP server at ncrypted.ai.
  name: ncrypted MCP Server
  slug: ncrypted-ai-mcp-yml
modified: '2026-11-19'
name: ncrypted
nav: Providers
network: true
overview: 'ncrypted is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Secrets, AI Agents, Zero Knowledge, and Pay-per-use.


  The ncrypted catalog on APIs.io includes 1 Spectral governance ruleset.


  ncrypted''s developer surface includes authentication, documentation, API reference, and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: ncrypted API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: ncrypted-ai-rules
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ncrypted Authentication
  slug: ncrypted-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ncrypted Domain Security
  slug: ncrypted-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ncrypted-ai
tags:
- Secrets
- AI Agents
- Zero Knowledge
- Pay-per-use
website: https://ncrypted.ai/
---
