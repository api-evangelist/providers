---
access_model:
  confidence: high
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
  - scopes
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf and other MCP clients list models and uploads, run photo edits (remove background, re
  name: ImageSuite MCP Server
  slug: imagesuite-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/imagesuite-ai/plans/imagesuite-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagesuite-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imagesuite-ai/conventions/imagesuite-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imagesuite-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/imagesuite-ai/authentication/imagesuite-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imagesuite-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/imagesuite-ai/scopes/imagesuite-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/imagesuite-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/imagesuite-ai/lifecycle/imagesuite-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/imagesuite-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagesuite-ai/lifecycle/imagesuite-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imagesuite-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagesuite-ai/conformance/imagesuite-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagesuite-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imagesuite-ai/llms/imagesuite-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagesuite-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagesuite-ai/mcp/imagesuite-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imagesuite-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imagesuite-ai/well-known/imagesuite-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagesuite-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagesuite-ai/hosts/imagesuite-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imagesuite-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/imagesuite-ai/integrations/imagesuite-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/imagesuite-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/imagesuite-ai/vendors/imagesuite-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imagesuite-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imagesuite-ai/security/imagesuite-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagesuite-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagesuite.ai
- group: docs
  title: ''
  type: Documentation
  url: https://imagesuite.ai/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://imagesuite.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://imagesuite.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagesuite.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagesuite.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imagesuite.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://imagesuite.ai/sign-up?callbackUrl=%2F%23editor
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://imagesuite.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://imagesuite.ai/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://imagesuite.ai/mcp
  - status: 200
    url: https://imagesuite.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ImageSuite (imagesuite.ai) is a browser-based AI photo editor that bundles background removal, object removal and replacement, image extending, relighting and restyling on one canvas, running jobs on Recraft Remove Background, Nano Banana and GPT Image 2 models with credit-based pricing. It exposes the same photo tools to AI assistants through a remote Streamable HTTP MCP server at https://imagesuite.ai/mcp, secured with OAuth 2.1 (PKCE) or Atelier-plan API keys, and publishes llms.txt, Markdown twins of every page, an MCP server card and an AI catalog.
image: https://imagesuite.ai/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at imagesuite.ai over streamable HTTP requiring OAuth; 6 tools listed.
  name: ImageSuite MCP server
  slug: ai-imagesuite-mcp
modified: '2026-12-24'
name: ImageSuite
nav: Providers
network: true
overview: 'ImageSuite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Editing, Photo Editing, and Background Removal.


  ImageSuite''s developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, and 18 more developer resources.'
plans:
- name: ImageSuite Plans Pricing
  plan_count: 6
  slug: imagesuite-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: ImageSuite Rate Limits
  slug: imagesuite-ai-rate-limits
scopes:
- name: ImageSuite Scopes
  scope_count: 4
  slug: imagesuite-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 17.9
      score: 35.0
      weight: 0.15
    base: 28.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ImageSuite Authentication
  slug: imagesuite-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ImageSuite Domain Security
  slug: imagesuite-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imagesuite-ai
tags:
- Company
- Artificial Intelligence
- Image Editing
- Photo Editing
- Background Removal
- MCP
- Generative AI
website: https://imagesuite.ai
---
