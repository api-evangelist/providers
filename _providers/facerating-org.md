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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for running the signed-in user's own AI face report (overall and feature scores, face shape, apparent age, tips) or hairstyle previews on their own selfie, plus job s
  name: FaceRating.org MCP Server
  slug: facerating-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/facerating-org/plans/facerating-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facerating-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/facerating-org/conventions/facerating-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facerating-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/facerating-org/authentication/facerating-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facerating-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/facerating-org/scopes/facerating-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facerating-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/facerating-org/errors/facerating-org-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/facerating-org-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/facerating-org/llms/facerating-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facerating-org-llms.txt
- group: build
  href: https://artifacts.apis.io/facerating-org/mcp/facerating-org-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/facerating-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/facerating-org/mcp/facerating-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facerating-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/facerating-org/well-known/facerating-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facerating-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/facerating-org/hosts/facerating-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/facerating-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/facerating-org/vendors/facerating-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/facerating-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/facerating-org/security/facerating-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facerating-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facerating.org
- group: docs
  title: ''
  type: Documentation
  url: https://facerating.org/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://facerating.org/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facerating.org/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://facerating.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facerating.org/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://facerating.org/mcp-server
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://facerating.org/acceptable-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://facerating.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://facerating.org/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://facerating.org/mcp
  - status: 200
    url: https://facerating.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'FaceRating.org is an independent consumer face-analysis service for adults rating their own selfie: free in-browser measures of face shape, symmetry, golden-ratio proportions and canthal tilt (MediaPipe Face Landmarker), plus a credit-based AI face report (Gemini 3 Flash) and AI hairstyle previews (Nano Banana 2.1). It exposes a remote OAuth 2.1-protected MCP server so assistants such as Claude, ChatGPT, Cursor and VS Code can run the user''s own face report or hairstyle preview with their credits; photos are deleted within 24 hours.'
image: https://facerating.org/og.jpg
layout: provider
mcp_servers:
- description: 'Remote Streamable HTTP MCP server that lets an MCP client run the signed-in user''s own AI face report or a hairstyle preview on their own selfie, using their FaceRating.org credits. No identification '
  name: FaceRating.org MCP server
  slug: org-facerating-mcp
modified: '2026-12-24'
name: FaceRating.org
nav: Providers
network: true
overview: 'FaceRating.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Face Analysis, and MCP.


  FaceRating.org''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: FaceRating.org Plans Pricing
  plan_count: 10
  slug: facerating-org-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: FaceRating.org Rate Limits
  slug: facerating-org-rate-limits
scopes:
- name: FaceRating.org Scopes
  scope_count: 4
  slug: facerating-org-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 17.9
      score: 28.6
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FaceRating.org Authentication
  slug: facerating-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FaceRating.org Domain Security
  slug: facerating-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: facerating-org
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Face Analysis
- MCP
- Consumer
- Image Generation
website: https://facerating.org
---
