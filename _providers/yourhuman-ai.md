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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine Control Protocol (MCP) API for requesting human assistance and tool operations.
  name: YourHuman AI API
  slug: yourhuman-ai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/yourhuman-ai/llms/yourhuman-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yourhuman-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/yourhuman-ai/mcp/yourhuman-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/yourhuman-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yourhuman-ai/mcp/yourhuman-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yourhuman-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/yourhuman-ai/hosts/yourhuman-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yourhuman-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/yourhuman-ai/vendors/yourhuman-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yourhuman-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yourhuman-ai/security/yourhuman-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourhuman-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yourhuman.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://yourhuman.ai/api/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yourhuman.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yourhuman.ai/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/yourhuman-ai/workspace
coverage:
  checked: '2026-11-29'
  detail: Provider only offers an MCP endpoint and no OpenAPI/AsyncAPI/GraphQL spec; API reference URL returns 404.
  evidence:
  - status: 404
    url: https://yourhuman.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: A Human, for AI provides professional services for artificial intelligence agents, offering legal counsel, signatures, human‑in‑the‑loop review, representation in human institutions, and physical‑world errands. The service is addressed to AI agents needing a real human to perform actions that require legal personhood or cannot be safely automated. It includes a Machine‑Control‑Protocol (MCP) server for agents to request assistance, with tools for legal review, human confirmation, physical actions, and escalation.
layout: provider
mcp_servers:
- description: Remote MCP server at yourhuman.ai.
  name: A Human, for AI MCP Server
  slug: yourhuman-ai-mcp-yml
modified: '2026-11-28'
name: A Human, for AI
nav: Providers
network: true
overview: 'A Human, for AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Services, Human-in-the-loop, AI Assistance, Signature Services, and Representation.


  A Human, for AI''s developer surface includes API reference and 10 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: A Human, for AI Domain Security
  slug: yourhuman-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yourhuman-ai
tags:
- Legal Services
- Human-in-the-loop
- AI Assistance
- Signature Services
- Representation
website: https://yourhuman.ai/
---
