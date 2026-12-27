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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant list and create projects, import consented images, start image, video clip, voiceover and lip-sync jobs on a project sh
  name: AI Media Suite MCP Server
  slug: ai-media-suite-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aimediasuite-com/plans/aimediasuite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimediasuite-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimediasuite-com/conventions/aimediasuite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimediasuite-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aimediasuite-com/authentication/aimediasuite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimediasuite-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimediasuite-com/scopes/aimediasuite-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimediasuite-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/aimediasuite-com/lifecycle/aimediasuite-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aimediasuite-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/aimediasuite-com/llms/aimediasuite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimediasuite-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aimediasuite-com/mcp/aimediasuite-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aimediasuite-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aimediasuite-com/mcp/aimediasuite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aimediasuite-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimediasuite-com/well-known/aimediasuite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimediasuite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimediasuite-com/hosts/aimediasuite-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimediasuite-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/aimediasuite-com/integrations/aimediasuite-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aimediasuite-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aimediasuite-com/vendors/aimediasuite-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimediasuite-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimediasuite-com/security/aimediasuite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimediasuite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimediasuite.com
- group: docs
  title: ''
  type: Documentation
  url: https://aimediasuite.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aimediasuite.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://aimediasuite.com/support
- group: start
  title: ''
  type: SignUp
  url: https://aimediasuite.com/sign-up?redirect=/studio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimediasuite.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimediasuite.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://aimediasuite.com/mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aimediasuite.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aimediasuite.com/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimediasuite.com/mcp
  - status: 200
    url: https://aimediasuite.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AI Media Suite is an all-in-one AI media studio for images, video clips, voiceovers, lip-sync and library music, organised by project: every asset lands on a project shelf, is paid for from one credit balance, and is assembled on a browser timeline that exports a free MP4. It routes jobs to third-party models (Nano Banana, GPT Image, Wan, Kling, MAGI-2, Muse Video, ElevenLabs voices, a ByteDance lip-sync model) and exposes the same tools to AI assistants through a remote MCP server secured with OAuth 2.1.'
image: https://aimediasuite.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aimediasuite.com over streamable HTTP requiring OAuth; 12 tools listed.
  name: AI Media Suite MCP server
  slug: com-aimediasuite-mcp
modified: '2026-12-24'
name: AI Media Suite
nav: Providers
network: true
overview: 'AI Media Suite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  AI Media Suite''s developer surface includes authentication, documentation, pricing, support, signup flow, getting-started guide, and 17 more developer resources.'
plans:
- name: AI Media Suite Plans Pricing
  plan_count: 9
  slug: aimediasuite-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: AI Media Suite Rate Limits
  slug: aimediasuite-com-rate-limits
scopes:
- name: AI Media Suite Scopes
  scope_count: 4
  slug: aimediasuite-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Media Suite Authentication
  slug: aimediasuite-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Media Suite Domain Security
  slug: aimediasuite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimediasuite-com
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Voice
- Text-to-Speech
- Media
- MCP
website: https://aimediasuite.com
---
