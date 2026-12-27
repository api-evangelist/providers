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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: StudioMCPHub Agentic Access
  operation_count: 48
  slug: studiomcphub-com-agentic-access
  summary_line: 48 operations · 24 acting
api_count: 1
apis:
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Wallet and credit management
  name: StudioMCPHub Account API
  slug: studiomcphub-com-account-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Service discovery and documentation
  name: StudioMCPHub Discovery API
  slug: studiomcphub-com-discovery-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Model Context Protocol transport
  name: StudioMCPHub MCP API
  slug: studiomcphub-com-mcp-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Stripe, GCX credits, and payment management
  name: StudioMCPHub Payment API
  slug: studiomcphub-com-payment-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Mock endpoints for testing (no credits needed)
  name: StudioMCPHub Sandbox API
  slug: studiomcphub-com-sandbox-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Registry, Cafe, and community features
  name: StudioMCPHub Social API
  slug: studiomcphub-com-social-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Creative AI tool calls (require auth)
  name: StudioMCPHub Tools API
  slug: studiomcphub-com-tools-api
- baseURL: https://studiomcphub.com
  baseurl_source: declared
  description: Async notification callbacks (coming soon)
  name: StudioMCPHub Webhooks API
  slug: studiomcphub-com-webhooks-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/studiomcphub-com/capabilities/studiomcphub-com-capability-edges.yml
  title: StudioMCPHub Business Capability Map
  type: CapabilityMap
  url: capabilities/studiomcphub-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/studiomcphub-com/agentic-access/studiomcphub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/studiomcphub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/studiomcphub-com/rules/studiomcphub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/studiomcphub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/studiomcphub-com/vocabulary/studiomcphub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/studiomcphub-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/studiomcphub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/metavolve-labs/studiomcphub/blob/master/SECURITY.md
- group: design
  href: https://artifacts.apis.io/studiomcphub-com/errors/studiomcphub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/studiomcphub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/studiomcphub-com/conformance/studiomcphub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/studiomcphub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/studiomcphub-com/llms/studiomcphub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studiomcphub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/studiomcphub-com/a2a/studiomcphub-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/studiomcphub-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/studiomcphub-com/mcp/studiomcphub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/studiomcphub-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/studiomcphub-com/well-known/studiomcphub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/studiomcphub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/studiomcphub-com/well-known/studiomcphub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studiomcphub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/studiomcphub-com/hosts/studiomcphub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/studiomcphub-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/studiomcphub-com/authentication/studiomcphub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/studiomcphub-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/studiomcphub-com/security/studiomcphub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/studiomcphub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/studiomcphub-com/security/studiomcphub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studiomcphub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studiomcphub.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://studiomcphub.com/pricing.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://studiomcphub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studiomcphub.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://studiomcphub.com/support
created: '2026-11-25'
description: StudioMCPHub provides a suite of AI-powered creative tools for autonomous agents and developers, offering image upscaling, metadata enrichment, provenance verification, and more. Users access the platform via a wallet-based credit system (GCX) and can integrate tools through a streamable‑HTTP MCP server. The service includes a pricing API, documentation, and support resources, targeting both AI agents and human creators.
image: https://studiomcphub.com/og-image.svg
layout: provider
mcp_servers:
- description: Remote MCP server at studiomcphub.com.
  name: StudioMCPHub MCP Server
  slug: studiomcphub-com-mcp-yml
modified: '2026-11-25'
name: StudioMCPHub
nav: Providers
network: true
overview: 'StudioMCPHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Discovery API, MCP API, and 5 more. Tagged areas include Artificial Intelligence, Creative Tools, Image Processing, Autonomous Agents, and Platform.


  The StudioMCPHub catalog on APIs.io includes 1 Spectral governance ruleset.


  StudioMCPHub''s developer surface includes authentication, pricing, support, and 19 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: StudioMCPHub API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: studiomcphub-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StudioMCPHub Authentication
  slug: studiomcphub-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: StudioMCPHub Domain Security
  slug: studiomcphub-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: StudioMCPHub Vulnerability Disclosure
  slug: studiomcphub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: studiomcphub-com
tags:
- Artificial Intelligence
- Creative Tools
- Image Processing
- Autonomous Agents
- Platform
website: https://studiomcphub.com/
---
