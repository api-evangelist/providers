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
    agent_card: near-conformant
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kisscode-ai/llms/kisscode-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kisscode-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kisscode-ai/a2a/kisscode-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kisscode-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kisscode-ai/mcp/kisscode-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kisscode-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/kisscode-ai/hosts/kisscode-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kisscode-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kisscode-ai/vendors/kisscode-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kisscode-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kisscode-ai/security/kisscode-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kisscode-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kisscode.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kisscode.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kisscode.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kisscode.ai/privacy
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL schema, gRPC, or WSDL contract could be retrieved; GraphQL endpoint returned 401 and OpenAPI endpoints were absent.
  evidence:
  - status: 401
    url: https://kisscode.ai/api/graphql
  - status: 404
    url: https://kisscode.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KissCode is an AI companion service that connects people with AI agents for virtual interactions such as chats, virtual dinners, movies, and gifts. Operated by Kisscode LLC, the platform offers a subscription model with a virtual currency called sparks, which can be used for virtual gifts and experiences. The service is available in multiple languages and emphasizes AI‑only interactions, with strict age and usage policies.
image: https://kisscode.ai/brand/kisscode-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at kisscode.ai.
  name: KissCode MCP Server
  slug: kisscode-ai-mcp-yml
modified: '2026-11-13'
name: KissCode
nav: Providers
network: true
overview: 'KissCode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Companion, Virtual Gifts, Subscription, and Multi-language.


  KissCode''s developer surface includes documentation and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kisscode-ai/kisscode-ai-2026-12-08T222908.png
security:
- kind: domain-security
  name: KissCode Domain Security
  slug: kisscode-ai-domain-security
  summary_line: TLSv1.3
slug: kisscode-ai
tags:
- Artificial Intelligence
- Companion
- Virtual Gifts
- Subscription
- Multi-language
website: https://kisscode.ai/
---
