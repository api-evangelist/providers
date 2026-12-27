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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP, server name drawdy) that lets an AI app list, read and draw on the signed-in user''s Drawdy cloud boards: boards, folders, elements, comments tagg'
  name: Drawdy MCP Server
  slug: drawdy-mcp-server
- baseURL: https://api.drawdy.io
  baseurl_source: declared
  description: Token-authenticated HTTP API documented in the Drawdy Driver Protocol quickstart for submitting a public Drawdy extension from a GitHub repository for build and review, and for following its submissio
  name: Drawdy Extensions Submission API
  slug: drawdy-extensions-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/drawdy-io/rate-limits/drawdy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drawdy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drawdy-io/plans/drawdy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drawdy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/rules/drawdy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/drawdy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/json-ld/drawdy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drawdy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/drawdy-io/vocabulary/drawdy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drawdy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/drawdy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/data-model/drawdy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drawdy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/conventions/drawdy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drawdy-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/drawdy-io/sandbox/drawdy-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/drawdy-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/drawdy-io/authentication/drawdy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drawdy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drawdy-io/scopes/drawdy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drawdy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/lifecycle/drawdy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drawdy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/errors/drawdy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/drawdy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/drawdy-io/conformance/drawdy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drawdy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/drawdy-io/overlays/drawdy-io-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drawdy-io-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drawdy-io/llms/drawdy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drawdy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/drawdy-io/llms/drawdy-io-dvm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drawdy-io-dvm-llms.txt
- group: agent
  href: https://artifacts.apis.io/drawdy-io/llms/drawdy-io-ddp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drawdy-io-ddp-llms.txt
- group: other
  href: https://artifacts.apis.io/drawdy-io/a2a/drawdy-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/drawdy-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/drawdy-io/mcp/drawdy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/drawdy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/drawdy-io/mcp/drawdy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drawdy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/drawdy-io/well-known/drawdy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drawdy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/drawdy-io/hosts/drawdy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/drawdy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/drawdy-io/integrations/drawdy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/drawdy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/drawdy-io/vendors/drawdy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/drawdy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/drawdy-io/packages/drawdy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/drawdy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/drawdy-io/packages/drawdy-io-packages.yml
  title: ''
  type: Packages
  url: packages/drawdy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/drawdy-io/security/drawdy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drawdy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drawdy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ddp.drawdy.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ddp.drawdy.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://ddp.drawdy.io/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://drawdy.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://drawdy.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drawdy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drawdy.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://drawdy.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://drawdy.io/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drawdyio
- group: operate
  title: ''
  type: FAQ
  url: https://drawdy.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://drawdy.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://ddp.drawdy.io/mcp
  - status: null
    url: https://dvm.drawdy.io/mcp
  - status: 401
    url: https://mcp.drawdy.io/mcp
  - status: 200
    url: https://drawdy.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Drawdy is a free, hand-drawn infinite-canvas whiteboard where people and AI draw together, with real-time collaboration, local-first storage and end-to-end encrypted snapshot links. It has no built-in AI: instead it runs a remote MCP server at mcp.drawdy.io that lets Claude, ChatGPT, Codex, VS Code or any MCP client list, read and draw on a user''s cloud boards after an OAuth sign-in. Developers extend the canvas through the Drawdy Driver Protocol (DDP), an open JavaScript extension API published as the @drawdy/driver-protocol types package, and submit extensions to the Drawdy marketplace from a public GitHub repository through the account page or a documented token-authenticated submissions API.'
image: https://drawdy.io/favicon.ico
json_schemas:
- name: GetApiExtensionsSubmissionsExtensionsYouMyExtensionResponse
  property_count: 1
  slug: drawdy-io-get-api-extensions-submissions-extensions-you-my-extension-response
- name: PostApiAuthDeviceCodeResponse
  property_count: 3
  slug: drawdy-io-post-api-auth-device-code-response
- name: PostApiAuthDeviceTokenRequest
  property_count: 3
  slug: drawdy-io-post-api-auth-device-token-request
- name: PostApiAuthDeviceTokenResponse
  property_count: 3
  slug: drawdy-io-post-api-auth-device-token-response
- name: PostApiExtensionsSubmissionsRequest
  property_count: 3
  slug: drawdy-io-post-api-extensions-submissions-request
- name: PostApiExtensionsSubmissionsResponse
  property_count: 8
  slug: drawdy-io-post-api-extensions-submissions-response
jsonld:
- class_count: 8
  name: Drawdy Io Context
  property_count: 17
  slug: drawdy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.drawdy.io over streamable HTTP requiring OAuth; 25 tools listed.
  name: Drawdy MCP Server
  slug: drawdy
modified: '2026-12-25'
name: Drawdy
nav: Providers
network: true
overview: 'Drawdy is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Extensions Submission API, and 1 more. Tagged areas include Company, Whiteboard, Collaboration, Diagramming, and MCP.


  The Drawdy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Drawdy''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, engineering blog, and 34 more developer resources.'
plans:
- name: Drawdy Plans Pricing
  plan_count: 2
  slug: drawdy-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Drawdy Rate Limits
  slug: drawdy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Drawdy API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: drawdy-io-rules
scopes:
- name: Drawdy Scopes
  scope_count: 4
  slug: drawdy-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 44.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Drawdy Authentication
  slug: drawdy-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Drawdy Domain Security
  slug: drawdy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: submit-drawdy-extension
  slug: drawdy-io-submit-extension
  url: https://artifacts.apis.io/drawdy-io/skills/drawdy-io-submit-extension.md
slug: drawdy-io
tags:
- Company
- Whiteboard
- Collaboration
- Diagramming
- MCP
- Extensions
- Developer Tools
- Visual Collaboration
website: https://drawdy.io/
---
