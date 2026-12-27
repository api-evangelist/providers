---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server (signed-in, OAuth sign-in via the client) that lets ChatGPT, Claude Code, Cursor and other MCP clients outline, script, cast, storyboard, estimate and film vertical short-drama serie
  name: MakeDrama Drama MCP Server
  slug: drama-mcp
- description: No-sign-in remote MCP server with free tools (genre and format guide, series outline skeleton, filming credit estimate, and a start link); anonymous tools/list on 2026-12-24 returned genre_and_format_
  name: MakeDrama Open MCP Server
  slug: open-mcp
- description: Claude custom-connector MCP server that plans series (outline, scripts, cast, storyboard) but never renders or spends credits; requires MakeDrama sign-in (anonymous tools/list returned 401 unauthorize
  name: MakeDrama Claude Planning Connector
  slug: claude-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/makedrama-ai/plans/makedrama-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makedrama-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makedrama-ai/conventions/makedrama-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makedrama-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makedrama-ai/security/makedrama-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/makedrama-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makedrama-ai/authentication/makedrama-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makedrama-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/makedrama-ai/llms/makedrama-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makedrama-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/makedrama-ai/mcp/makedrama-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makedrama-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/makedrama-ai/well-known/makedrama-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/makedrama-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/makedrama-ai/well-known/makedrama-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makedrama-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/makedrama-ai/hosts/makedrama-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makedrama-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/makedrama-ai/integrations/makedrama-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makedrama-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/makedrama-ai/vendors/makedrama-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makedrama-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/makedrama-ai/security/makedrama-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makedrama-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makedrama-ai/security/makedrama-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makedrama-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makedrama.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://makedrama.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://makedrama.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://makedrama.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://makedrama.ai/sign-in?ref=nav
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makedrama.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makedrama.ai/privacy
created: '2026-12-24'
description: 'MakeDrama (makedrama.ai) is an AI service that turns a single one-line idea into a vertical short-drama series: it writes the episodes and scripts, lets users pick consistent faces for their lead cast, generates storyboard stills, and films vertical episode clips on request with the price shown before anything renders. Scripts are free, filming is billed in credits on Pro, Plus and Studio plans, and the company describes itself as an official BytePlus / ByteDance partner. It also exposes a Drama MCP server so Claude, ChatGPT, Cursor and other MCP clients can outline, cast, estimate and film series.'
image: https://makedrama.ai/og/home
layout: provider
mcp_servers:
- description: Remote MCP server at makedrama.ai requiring OAuth; 21 tools listed.
  name: MakeDrama MCP Servers
  slug: makedrama-mcp-servers
modified: '2026-12-24'
name: MakeDrama
nav: Providers
network: true
overview: 'MakeDrama is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, Short Drama, and Storytelling.


  MakeDrama''s developer surface includes authentication, documentation, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: MakeDrama Plans Pricing
  plan_count: 6
  slug: makedrama-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: MakeDrama Rate Limits
  slug: makedrama-ai-rate-limits
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 17.9
      score: 24.5
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 90.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MakeDrama Authentication
  slug: makedrama-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MakeDrama Domain Security
  slug: makedrama-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MakeDrama Vulnerability Disclosure
  slug: makedrama-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: makedrama-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Short Drama
- Storytelling
- MCP
- Generative Media
website: https://makedrama.ai/
---
