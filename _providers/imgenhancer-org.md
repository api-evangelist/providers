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
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant quote job prices, list the user's studio uploads, run enhance and upscale jobs, poll job status and check the credit ba
  name: ImgEnhancer.org MCP Server
  slug: imgenhancer-org-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/imgenhancer-org/plans/imgenhancer-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgenhancer-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imgenhancer-org/conventions/imgenhancer-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imgenhancer-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/imgenhancer-org/authentication/imgenhancer-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgenhancer-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/imgenhancer-org/scopes/imgenhancer-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/imgenhancer-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/imgenhancer-org/lifecycle/imgenhancer-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imgenhancer-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imgenhancer-org/conformance/imgenhancer-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgenhancer-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imgenhancer-org/llms/imgenhancer-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgenhancer-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgenhancer-org/mcp/imgenhancer-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imgenhancer-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imgenhancer-org/well-known/imgenhancer-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgenhancer-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgenhancer-org/hosts/imgenhancer-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imgenhancer-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/imgenhancer-org/integrations/imgenhancer-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/imgenhancer-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/imgenhancer-org/vendors/imgenhancer-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imgenhancer-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imgenhancer-org/security/imgenhancer-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgenhancer-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgenhancer.org
- group: docs
  title: ''
  type: Documentation
  url: https://imgenhancer.org/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://imgenhancer.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://imgenhancer.org/blog
- group: operate
  title: ''
  type: Support
  url: https://imgenhancer.org/support
- group: start
  title: ''
  type: SignUp
  url: https://imgenhancer.org/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgenhancer.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgenhancer.org/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://imgenhancer.org/mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://imgenhancer.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://imgenhancer.org/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://imgenhancer.org/mcp
  - status: 200
    url: https://imgenhancer.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ImgEnhancer.org is a browser-based AI image enhancer that upscales photos 2x or 4x, unblurs soft shots and cleans noise and compression artifacts, at Standard quality or Pro quality (Topaz Image Upscale, with optional face restore). Jobs are paid in credits from monthly/yearly plans, team plans or one-time packs, with the price shown before each job. It runs a remote MCP server (Streamable HTTP, OAuth 2.1) so AI assistants can quote, enhance and upscale a signed-in user's uploaded photos.
image: https://imgenhancer.org/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at imgenhancer.org over streamable HTTP requiring OAuth; 7 tools listed.
  name: ImgEnhancer.org MCP Server
  slug: org-imgenhancer-mcp
modified: '2026-12-24'
name: ImgEnhancer.org
nav: Providers
network: true
overview: 'ImgEnhancer.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Enhancement, Image Upscaling, Artificial Intelligence, and Photo Restoration.


  ImgEnhancer.org''s developer surface includes authentication, documentation, pricing, engineering blog, support, signup flow, and 18 more developer resources.'
plans:
- name: ImgEnhancer.org Plans Pricing
  plan_count: 11
  slug: imgenhancer-org-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: ImgEnhancer.org Rate Limits
  slug: imgenhancer-org-rate-limits
scopes:
- name: ImgEnhancer.org Scopes
  scope_count: 4
  slug: imgenhancer-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.59
  coverage:
    artifact_dirs: 16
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
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ImgEnhancer.org Authentication
  slug: imgenhancer-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ImgEnhancer.org Domain Security
  slug: imgenhancer-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgenhancer-org
tags:
- Company
- Image Enhancement
- Image Upscaling
- Artificial Intelligence
- Photo Restoration
- MCP
- Image
website: https://imgenhancer.org
---
