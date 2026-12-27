---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 15.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Filtrix publishes a hosted MCP server (https://mcp.filtrix.ai/mcp) that exposes its image- and video-generation tools to MCP-compatible clients (OpenClaw, Claude Code/Desktop, Codex, Cursor). The prov
  name: Filtrix MCP
  slug: filtrix-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/filtrix-ai/plans/filtrix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filtrix-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filtrix-ai/conventions/filtrix-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/filtrix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/filtrix-ai/conventions/filtrix-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filtrix-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filtrix-ai/authentication/filtrix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filtrix-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/filtrix-ai/errors/filtrix-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filtrix-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/filtrix-ai/llms/filtrix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filtrix-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/filtrix-ai/hosts/filtrix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filtrix-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/filtrix-ai/vendors/filtrix-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filtrix-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/filtrix-ai/packages/filtrix-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/filtrix-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/filtrix-ai/packages/filtrix-ai-packages.yml
  title: ''
  type: Packages
  url: packages/filtrix-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/filtrix-ai/security/filtrix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filtrix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.filtrix.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.filtrix.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.filtrix.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.filtrix.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.filtrix.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.filtrix.ai/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/filtrix-ai/filtrix-skills
coverage:
  checked: '2026-11-07'
  detail: Filtrix ships only an MCP server at https://mcp.filtrix.ai/mcp; tools/list and initialize both return 401 Missing Authorization Bearer token, and the docs require a paid MCP key from app.filtrix.ai/mcp-keys before tools can be listed. No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published on any discovered host, and the GitHub org (Filtrix-AI/filtrix-skills) ships agent skill definitions only, no machine-readable API contract.
  evidence:
  - status: 401
    url: https://mcp.filtrix.ai/mcp
  - status: 404
    url: https://agent.filtrix.ai/openapi.json
  - status: 404
    url: https://agent.filtrix.ai/.well-known/mcp.json
  - status: 404
    url: https://mcp.filtrix.ai/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Filtrix AI is a web studio for creating and editing AI-generated images and short-form videos from a single workflow. The product covers product shots, branded visuals, ad creatives, motion content, interior and exterior room redesigns, video effects, face swap, image-to-video and script-to-video, and bundles a prompt library, style packs and a set of free AI tools. Filtrix also publishes an MCP integration (Filtrix MCP) so its generation tools can be used from MCP-compatible clients.
image: https://image.filtrix.ai/filtrix-og.png
layout: provider
mcp_servers:
- description: ''
  name: Filtrix AI MCP Server
  slug: mcp
modified: '2026-11-07'
name: Filtrix AI
nav: Providers
network: true
overview: 'Filtrix AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Creative Tools, and Marketing.


  Filtrix AI''s developer surface includes authentication, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Filtrix AI Plans Pricing
  plan_count: 4
  slug: filtrix-ai-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 27.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 27.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Filtrix AI Authentication
  slug: filtrix-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Filtrix AI Domain Security
  slug: filtrix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: filtrix-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Creative Tools
- Marketing
- Advertising
- Image Editing
- MCP
- Generative AI
website: https://www.filtrix.ai/
---
