---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server ("Connector address" on the product page) that lets Claude, Codex and other remote-MCP clients work in a HighLevel (GoHighLevel) CRM location (leads and contacts, '
  name: MakeBox for GoHighLevel MCP Server
  slug: gohighlevel-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/makebox-ai/integrations/makebox-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makebox-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/makebox-ai/vendors/makebox-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makebox-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/makebox-ai/plans/makebox-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makebox-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makebox-ai/conventions/makebox-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makebox-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makebox-ai/authentication/makebox-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makebox-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makebox-ai/scopes/makebox-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makebox-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/makebox-ai/llms/makebox-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makebox-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/makebox-ai/well-known/makebox-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makebox-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/makebox-ai/hosts/makebox-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makebox-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/makebox-ai/packages/makebox-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/makebox-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/makebox-ai/packages/makebox-ai-packages.yml
  title: ''
  type: Packages
  url: packages/makebox-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.makebox.ai/
- group: auth
  href: https://artifacts.apis.io/makebox-ai/security/makebox-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makebox-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makebox.ai/gohighlevel-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://makebox.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://makebox.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://makebox.ai/news
- group: operate
  title: ''
  type: Support
  url: https://makebox.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.makebox.ai/login?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makebox.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makebox.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/makebox-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MakeBoxAI
- group: other
  title: ''
  type: X
  url: https://x.com/MakeBoxAI
coverage:
  checked: '2026-12-24'
  detail: MakeBox publishes only a product page and llms.txt naming the remote MCP connector https://mcp.makebox.ai/ghl/mcp, with no OpenAPI, AsyncAPI, GraphQL or documented tool table, and the server answers anonymous initialize and tools/list with 401 (OAuth bearer, scopes mcp:read/mcp:write), so its tool schemas cannot be read without a subscriber account.
  evidence:
  - status: 200
    url: https://makebox.ai/gohighlevel-mcp
  - status: 200
    url: https://makebox.ai/llms.txt
  - status: 401
    url: https://mcp.makebox.ai/ghl/mcp
  - status: 200
    url: https://mcp.makebox.ai/.well-known/oauth-protected-resource
  - status: 404
    url: https://mcp.makebox.ai/openapi.json
  - status: 404
    url: https://makebox.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'MakeBox for GoHighLevel is a hosted Model Context Protocol (MCP) connector from MakeBox AI (operated by CYFRA LLC, Jacksonville, Florida) that lets Claude, Codex and other assistants that accept a remote MCP server work inside a HighLevel (GoHighLevel) CRM location: finding leads and contacts, reading and replying to conversations, checking calendars and booking appointments, moving pipeline opportunities, listing workflows and drafting social and marketing work. It connects with a HighLevel Location ID and Private Integration token, every write action waits for user approval, and it is sold as Location and Agency subscription plans. MakeBox AI also builds AI tools for Etsy, eBay, Poshmark, Pinterest and social media sellers.'
image: https://makebox.ai/og/apps/gohighlevel-mcp.png
layout: provider
mcp_servers:
- description: Hosted remote MCP connector from MakeBox AI for working in a HighLevel (GoHighLevel) CRM location from Claude, Codex or any assistant that accepts a remote MCP server. The product page publishes the "
  name: MakeBox for GoHighLevel MCP Server
  slug: makebox-gohighlevel
modified: '2026-12-24'
name: MakeBox for GoHighLevel
nav: Providers
network: true
overview: 'MakeBox for GoHighLevel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Go High Level, CRM, and AI Agents.


  MakeBox for GoHighLevel''s developer surface includes authentication, pricing, engineering blog, support, signup flow, YouTube channel, and 18 more developer resources.'
plans:
- name: MakeBox for GoHighLevel Plans Pricing
  plan_count: 2
  slug: makebox-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: MakeBox for GoHighLevel Rate Limits
  slug: makebox-ai-rate-limits
scopes:
- name: MakeBox for GoHighLevel Scopes
  scope_count: 2
  slug: makebox-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 27.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 0.0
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
  name: MakeBox for GoHighLevel Authentication
  slug: makebox-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MakeBox for GoHighLevel Domain Security
  slug: makebox-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: makebox-ai
tags:
- Company
- MCP
- Go High Level
- CRM
- AI Agents
- Marketing Automation
- Appointments
website: https://makebox.ai/gohighlevel-mcp
---
