---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AiAkiv's Model Context Protocol (MCP) JSON-RPC API for memory storage and retrieval.
  name: AiAkiv Memory API
  slug: aiakiv-memory-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/aiakiv-com/authentication/aiakiv-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiakiv-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiakiv-com/scopes/aiakiv-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiakiv-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/aiakiv-com/llms/aiakiv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiakiv-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiakiv-com/mcp/aiakiv-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiakiv-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiakiv-com/well-known/aiakiv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiakiv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiakiv-com/hosts/aiakiv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiakiv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiakiv-com/vendors/aiakiv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiakiv-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aiakiv.com/use-cases/developers
- group: auth
  href: https://artifacts.apis.io/aiakiv-com/security/aiakiv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiakiv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiakiv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aiakiv.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.aiakiv.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aiakiv.com/#start
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aiakiv.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiakiv.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiakiv.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/DpnC7ZEs4W
- group: commercial
  href: https://artifacts.apis.io/aiakiv-com/terms/aiakiv-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiakiv-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiakiv-com/privacy/aiakiv-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiakiv-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiakiv-com/eligibility/aiakiv-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiakiv-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiakiv-com/ai-preferences/aiakiv-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiakiv-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Developer documentation is public markdown but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec.
  evidence:
  - status: 200
    url: https://www.aiakiv.com/docs/en/auth.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AiAkiv is a Korean-language platform that captures the context of AI-assisted work, turning AI-generated memories into searchable, shareable records for teams. It offers features like RAG, memory organization, project management, and integrations with popular models such as ChatGPT, Claude, and Gemini, helping users retain and reuse AI insights across projects.
image: https://www.aiakiv.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at aiakiv.com.
  name: AiAkiv MCP Server
  slug: aiakiv-com-mcp-yml
modified: '2026-11-01'
name: AiAkiv
nav: Providers
network: true
overview: 'AiAkiv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Management, Team Collaboration, Memory, and RAG.


  AiAkiv''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: AiAkiv Plans Pricing
  plan_count: 0
  slug: aiakiv-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: AiAkiv Rate Limits
  slug: aiakiv-com-rate-limits
scopes:
- name: AiAkiv Scopes
  scope_count: 3
  slug: aiakiv-com-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 24.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 47.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiakiv-com/aiakiv-com-2026-12-08T092037.png
security:
- kind: authentication
  name: AiAkiv Authentication
  slug: aiakiv-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AiAkiv Domain Security
  slug: aiakiv-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiakiv-com
tags:
- Artificial Intelligence
- Knowledge Management
- Team Collaboration
- Memory
- RAG
website: https://www.aiakiv.com/
---
