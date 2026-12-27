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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol server that lets assistants such as Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf turn a topic, pasted notes or a public web page into an editable slide deck in the user'
  name: SlideGeneratorAI.com MCP
  slug: slidegeneratoraicom-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/slidegeneratorai-com/plans/slidegeneratorai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slidegeneratorai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slidegeneratorai-com/conventions/slidegeneratorai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slidegeneratorai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/slidegeneratorai-com/authentication/slidegeneratorai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slidegeneratorai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slidegeneratorai-com/scopes/slidegeneratorai-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/slidegeneratorai-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/slidegeneratorai-com/lifecycle/slidegeneratorai-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/slidegeneratorai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slidegeneratorai-com/lifecycle/slidegeneratorai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slidegeneratorai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slidegeneratorai-com/errors/slidegeneratorai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slidegeneratorai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slidegeneratorai-com/conformance/slidegeneratorai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slidegeneratorai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slidegeneratorai-com/llms/slidegeneratorai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidegeneratorai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/slidegeneratorai-com/mcp/slidegeneratorai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slidegeneratorai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slidegeneratorai-com/well-known/slidegeneratorai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slidegeneratorai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slidegeneratorai-com/hosts/slidegeneratorai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slidegeneratorai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/slidegeneratorai-com/integrations/slidegeneratorai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slidegeneratorai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slidegeneratorai-com/vendors/slidegeneratorai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slidegeneratorai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slidegeneratorai-com/security/slidegeneratorai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidegeneratorai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidegeneratorai.com
- group: docs
  title: ''
  type: Documentation
  url: https://slidegeneratorai.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://slidegeneratorai.com/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://slidegeneratorai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://slidegeneratorai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://slidegeneratorai.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slidegeneratorai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidegeneratorai.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: SlideGeneratorAI.com publishes no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract; the only machine surface is the MCP server at /mcp, which answers 401 with Bearer WWW-Authenticate (pointing at /.well-known/oauth-protected-resource) to an anonymous initialize or tools/list. The docs state API keys are not offered and every client authorises through OAuth with PKCE.
  evidence:
  - status: 401
    url: https://slidegeneratorai.com/mcp
  - status: 404
    url: https://slidegeneratorai.com/openapi.json
  - status: 404
    url: https://slidegeneratorai.com/swagger.json
  - status: 404
    url: https://slidegeneratorai.com/graphql
  - status: 200
    url: https://slidegeneratorai.com/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-12-24'
description: SlideGeneratorAI.com is an AI slide generator that turns a topic, pasted notes, a PDF, DOCX or TXT file, or a public web page into an editable PowerPoint (.pptx) deck with speaker notes. Decks are written as native PowerPoint objects — text boxes, tables and editable charts — across a library of themes and measured layouts, with free exports to .pptx, PDF, PNG and a Markdown outline. An MCP server at /mcp lets assistants such as Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf create decks, check their progress and read them from chat.
image: https://slidegeneratorai.com/og.jpg
layout: provider
mcp_servers:
- description: Model Context Protocol server that lets assistants turn a topic, pasted notes or a public web page into an editable PowerPoint deck in the user's SlideGeneratorAI.com account, check a build that is st
  name: SlideGeneratorAI.com MCP Server
  slug: slidegeneratorai-com
modified: '2026-12-24'
name: SlideGeneratorAI.com
nav: Providers
network: true
overview: 'SlideGeneratorAI.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentations, PowerPoint, Slides, and PPTX.


  SlideGeneratorAI.com''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: SlideGeneratorAI.com Plans Pricing
  plan_count: 9
  slug: slidegeneratorai-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: SlideGeneratorAI.com Rate Limits
  slug: slidegeneratorai-com-rate-limits
scopes:
- name: SlideGeneratorAI.com Scopes
  scope_count: 4
  slug: slidegeneratorai-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SlideGeneratorAI.com Authentication
  slug: slidegeneratorai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SlideGeneratorAI.com Domain Security
  slug: slidegeneratorai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slidegeneratorai-com
tags:
- Artificial Intelligence
- Presentations
- PowerPoint
- Slides
- PPTX
- Document Generation
- MCP
website: https://slidegeneratorai.com
---
