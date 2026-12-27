---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server that gives Claude and coding agents a layernote project''s feedback: list and read comments with screenshots, view files and Figma frames with pins, add comments, r'
  name: layernote MCP Server
  slug: layernote-mcp-server
artifact_total: 8
asyncapis:
- description: ''
  name: Layernote Io Webhooks
  slug: layernote-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/layernote-io/plans/layernote-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layernote-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layernote-io/asyncapi/layernote-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/layernote-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/layernote-io/conventions/layernote-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/layernote-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/layernote-io/authentication/layernote-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layernote-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/layernote-io/scopes/layernote-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/layernote-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/layernote-io/llms/layernote-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layernote-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/layernote-io/mcp/layernote-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/layernote-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/layernote-io/well-known/layernote-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layernote-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/layernote-io/hosts/layernote-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/layernote-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/layernote-io/integrations/layernote-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/layernote-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/layernote-io/vendors/layernote-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/layernote-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/layernote-io/packages/layernote-io-packages.yml
  title: ''
  type: SDKs
  url: packages/layernote-io-packages.yml
- group: build
  href: https://artifacts.apis.io/layernote-io/packages/layernote-io-packages.yml
  title: ''
  type: Packages
  url: packages/layernote-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/layernote-io/security/layernote-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layernote-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layernote.io/
- group: docs
  title: ''
  type: Documentation
  url: https://layernote.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://layernote.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://layernote.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://layernote.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.layernote.io/register
- group: start
  title: ''
  type: Login
  url: https://app.layernote.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layernote.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layernote.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://layernote.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://layernote.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.layernote.io/mcp
  - status: 200
    url: https://layernote.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'layernote is an annotation tool for websites and design files, based in the Netherlands. Feedback is pinned to the element of a live page, a spot on an image, a PDF page, a moment in a video or a Figma frame, and clients review from a share link without an account. Teams hand that feedback to AI over the Model Context Protocol: Claude connects to a hosted MCP server by URL with OAuth, and coding agents such as Claude Code, Codex and Cursor run the @layernote/mcp package with a personal token to list, fix and resolve comments. Signed Standard Webhooks deliver every comment event to a customer URL.'
image: https://layernote.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.layernote.io requiring OAuth; 20 tools listed.
  name: layernote MCP Server
  slug: layernote
modified: '2026-12-25'
name: layernote
nav: Providers
network: true
overview: 'layernote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Annotation, Design Feedback, Website Feedback, and Collaboration.


  The layernote catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  layernote''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: layernote Plans Pricing
  plan_count: 3
  slug: layernote-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: layernote Rate Limits
  slug: layernote-io-rate-limits
scopes:
- name: layernote Scopes
  scope_count: 2
  slug: layernote-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 38.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.02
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
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: layernote Authentication
  slug: layernote-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: layernote Domain Security
  slug: layernote-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: layernote-io
tags:
- Company
- Annotation
- Design Feedback
- Website Feedback
- Collaboration
- MCP
- Webhook
- Agencies
website: https://layernote.io/
---
