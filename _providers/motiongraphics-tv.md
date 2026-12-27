---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
- description: 'Remote Streamable HTTP MCP server that lets an AI assistant write a motion graphic from a one-sentence brief, make AI footage clips from a prompt or image, check job status, list history and read the '
  name: MotionGraphics.tv MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/motiongraphics-tv/rate-limits/motiongraphics-tv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motiongraphics-tv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motiongraphics-tv/plans/motiongraphics-tv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motiongraphics-tv-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/motiongraphics-tv/conventions/motiongraphics-tv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/motiongraphics-tv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/motiongraphics-tv/authentication/motiongraphics-tv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motiongraphics-tv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/motiongraphics-tv/scopes/motiongraphics-tv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/motiongraphics-tv-scopes.yml
- group: design
  href: https://artifacts.apis.io/motiongraphics-tv/conformance/motiongraphics-tv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motiongraphics-tv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/motiongraphics-tv/llms/motiongraphics-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motiongraphics-tv-llms.txt
- group: build
  href: https://artifacts.apis.io/motiongraphics-tv/mcp/motiongraphics-tv-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/motiongraphics-tv-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/motiongraphics-tv/well-known/motiongraphics-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motiongraphics-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/motiongraphics-tv/hosts/motiongraphics-tv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/motiongraphics-tv-hosts.yml
- group: build
  href: https://artifacts.apis.io/motiongraphics-tv/integrations/motiongraphics-tv-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/motiongraphics-tv-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/motiongraphics-tv/vendors/motiongraphics-tv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/motiongraphics-tv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/motiongraphics-tv/security/motiongraphics-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motiongraphics-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motiongraphics.tv
- group: docs
  title: ''
  type: Documentation
  url: https://motiongraphics.tv/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://motiongraphics.tv/pricing
- group: company
  title: ''
  type: Blog
  url: https://motiongraphics.tv/blog
- group: operate
  title: ''
  type: Support
  url: https://motiongraphics.tv/support
- group: operate
  title: ''
  type: FAQ
  url: https://motiongraphics.tv/faq
- group: start
  title: ''
  type: SignUp
  url: https://motiongraphics.tv/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motiongraphics.tv/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motiongraphics.tv/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://motiongraphics.tv/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://motiongraphics.tv/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://motiongraphics.tv/mcp
  - status: 200
    url: https://motiongraphics.tv
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'MotionGraphics.tv is a browser-based motion graphics AI tool: a user writes one sentence and an AI model (Google Gemini 3 Flash) writes an editable motion spec for an animated title, lower third, logo sting, countdown or end card, which the site''s own player draws and exports to MP4 or WebM in the browser. It also makes short AI footage clips with Seedance 2.0 Mini and Veo 3.1 Lite. Its programmatic surface is a remote MCP server at https://motiongraphics.tv/mcp, secured with OAuth 2.1 and PKCE, that lets Claude, ChatGPT, Cursor, VS Code, Codex and Windsurf make motion graphics and footage with the account''s credits; there are no API keys or REST API.'
image: https://motiongraphics.tv/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at motiongraphics.tv over streamable HTTP requiring OAuth; 6 tools listed.
  name: MotionGraphics.tv MCP Server
  slug: tv-motiongraphics-mcp
modified: '2026-12-24'
name: MotionGraphics.tv
nav: Providers
network: true
overview: 'MotionGraphics.tv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Motion Graphics, Video, Generative AI, and MCP.


  MotionGraphics.tv''s developer surface includes authentication, documentation, pricing, engineering blog, support, FAQ, signup flow, and 17 more developer resources.'
plans:
- name: MotionGraphics.tv Plans Pricing
  plan_count: 10
  slug: motiongraphics-tv-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: MotionGraphics.tv Rate Limits
  slug: motiongraphics-tv-rate-limits
scopes:
- name: MotionGraphics.tv Scopes
  scope_count: 4
  slug: motiongraphics-tv-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 17.9
      score: 35.0
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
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
  name: MotionGraphics.tv Authentication
  slug: motiongraphics-tv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MotionGraphics.tv Domain Security
  slug: motiongraphics-tv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motiongraphics-tv
tags:
- Company
- Motion Graphics
- Video
- Generative AI
- MCP
- Animation
- Video Editing
website: https://motiongraphics.tv
---
