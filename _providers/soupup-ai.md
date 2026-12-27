---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Zero-auth JSON endpoints listed under "Machine-Readable Endpoints (Zero Auth)" in the greenscreen.soupup.ai llms.txt - a REST search over the 1191 chroma-key green screen MP4 clips (/api/search?q=&lim
  name: soupup.ai Green Screen REST API
  slug: greenscreen-rest-api
- description: Zero-auth remote MCP server (Streamable HTTP, JSON-RPC 2.0 over POST) at https://greenscreen.soupup.ai/mcp, advertised in the llms.txt and /.well-known/mcp.json, documenting four tools - list_greenscr
  name: soupup.ai Green Screen MCP Server
  slug: greenscreen-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/soupup-ai/plans/soupup-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soupup-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soupup-ai/conventions/soupup-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soupup-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soupup-ai/authentication/soupup-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soupup-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/soupup-ai/lifecycle/soupup-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soupup-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soupup-ai/conformance/soupup-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soupup-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soupup-ai/llms/soupup-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soupup-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/soupup-ai/a2a/soupup-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/soupup-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/soupup-ai/mcp/soupup-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soupup-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soupup-ai/well-known/soupup-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soupup-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/soupup-ai/hosts/soupup-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soupup-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/soupup-ai/integrations/soupup-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/soupup-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/soupup-ai/vendors/soupup-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soupup-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soupup-ai/security/soupup-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soupup-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenscreen.soupup.ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://greenscreen.soupup.ai/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://greenscreen.soupup.ai/sitemap.xml
- group: start
  title: ''
  type: Login
  url: https://studio.soupup.ai/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.soupup.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://soupup.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soupup.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soupup.ai/privacy
created: '2026-12-24'
description: soupup.ai Green Screen (greenscreen.soupup.ai) is a free, zero-auth, ad-free public library of chroma-key green screen MP4 clips (global and Indian meme templates, VFX overlays, subscribe and social CTAs, gaming and anime), from SoupUp, an India-based commercial AI video studio. Every clip carries an auto-detected chroma-key hex color plus ready-to-run FFmpeg chromakey and Remotion snippets. For AI video agents it publishes a zero-auth remote MCP server (Streamable HTTP) at greenscreen.soupup.ai/mcp, an A2A agent card, a REST search API, a full catalog JSON manifest and an llms.txt index.
image: https://greenscreen.soupup.ai/brand/og-soupup-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at greenscreen.soupup.ai; 4 tools listed.
  name: soupup.ai Green Screen MCP Server
  slug: soupup-ai-green-screen-mcp-server
modified: '2026-12-24'
name: soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP
nav: Providers
network: true
overview: 'soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Green Screen, Chroma Key, Video Editing, and VFX.


  soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP''s developer surface includes authentication and 20 more developer resources.'
plans:
- name: soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP Plans Pricing
  plan_count: 1
  slug: soupup-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP Rate Limits
  slug: soupup-ai-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 24.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP Authentication
  slug: soupup-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: soupup.ai Green Screen Memes, VFX Overlays & Chroma-Key MCP Domain Security
  slug: soupup-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soupup-ai
tags:
- Company
- Green Screen
- Chroma Key
- Video Editing
- VFX
- Memes
- MCP
- AI Agents
- Media Assets
website: https://greenscreen.soupup.ai/
---
