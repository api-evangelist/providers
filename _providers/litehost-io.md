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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Litehost Agentic Access
  operation_count: 25
  slug: litehost-io-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants publish a page or file as a Litehost link, create an upload link, list and inspect projects, fetch QR codes and link open
  name: Litehost MCP Server
  slug: litehost-mcp-server
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: OTP-based sign-in flow for desktop apps and AI agents. No dashboard or browser required — request a code by email, verify it, and receive a short-lived API key.
  name: Litehost Authentication API
  slug: litehost-io-authentication-api
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: View custom domains and their associated projects
  name: Litehost Domains API
  slug: litehost-io-domains-api
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: Create, deploy, and manage projects
  name: Litehost Projects API
  slug: litehost-io-projects-api
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: Health and metadata endpoints
  name: Litehost System API
  slug: litehost-io-system-api
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: Authenticated user info, plan, and quota
  name: Litehost User API
  slug: litehost-io-user-api
- baseURL: https://connect.litehost.io
  baseurl_source: declared
  description: Create and manage workspaces to organise projects
  name: Litehost Workspaces API
  slug: litehost-io-workspaces-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/litehost-io/agentic-access/litehost-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litehost-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/litehost-io/rate-limits/litehost-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litehost-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litehost-io/plans/litehost-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litehost-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/rules/litehost-io-rules.yml
  title: ''
  type: Spectral
  url: rules/litehost-io-rules.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/json-ld/litehost-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/litehost-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/litehost-io/vocabulary/litehost-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/litehost-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/litehost-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/data-model/litehost-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/litehost-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/conventions/litehost-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/litehost-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/conventions/litehost-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/litehost-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/litehost-io/scopes/litehost-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/litehost-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/errors/litehost-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/litehost-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/errors/litehost-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/litehost-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/litehost-io/conformance/litehost-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/litehost-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/litehost-io/llms/litehost-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litehost-io-llms.txt
- group: build
  href: https://artifacts.apis.io/litehost-io/mcp/litehost-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/litehost-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/litehost-io/mcp/litehost-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/litehost-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/litehost-io/well-known/litehost-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/litehost-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/litehost-io/hosts/litehost-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/litehost-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/litehost-io/integrations/litehost-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/litehost-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/litehost-io/vendors/litehost-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/litehost-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/litehost-io/packages/litehost-io-packages.yml
  title: ''
  type: SDKs
  url: packages/litehost-io-packages.yml
- group: build
  href: https://artifacts.apis.io/litehost-io/packages/litehost-io-packages.yml
  title: ''
  type: Packages
  url: packages/litehost-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/litehost-io/authentication/litehost-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litehost-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/litehost-io/security/litehost-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litehost-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litehost.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://litehost.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.litehost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://litehost.io/guides
- group: company
  title: ''
  type: Blog
  url: https://litehost.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://litehost.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://litehost.io/signup
- group: start
  title: ''
  type: Login
  url: https://litehost.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://litehost.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://litehost.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Litehost-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://litehost.io/privacy
created: '2026-12-25'
description: Litehost turns a file, a page made with an AI assistant, or a whole static site into one shareable link (https://<slug>.litepage.site) that recipients open in a browser with no account, and lets the owner update the content later without changing the link or a printed QR code. Developers and AI agents build on it through the Litehost Connect REST API at connect.litehost.io, which publishes an OpenAPI 3.1 contract and an agent guide, and through a remote MCP server for Claude, ChatGPT, Cursor, Codex and Muse that uses OAuth 2.1 with PKCE and dynamic client registration.
image: https://litehost.io/og/home.png
json_schemas:
- name: Deployment
  property_count: 5
  slug: litehost-io-deployment
- name: DomainDetail
  property_count: 7
  slug: litehost-io-domain-detail
- name: Domain
  property_count: 6
  slug: litehost-io-domain
- name: ProjectOpensResponse
  property_count: 2
  slug: litehost-io-project-opens-response
- name: Project
  property_count: 18
  slug: litehost-io-project
- name: WorkspaceSummary
  property_count: 5
  slug: litehost-io-workspace-summary
jsonld:
- class_count: 8
  name: Litehost Io Context
  property_count: 31
  slug: litehost-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at connect.litehost.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Litehost MCP Server
  slug: io-github-litehost-io-litehost
modified: '2026-12-25'
name: Litehost
nav: Providers
network: true
overview: 'Litehost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Domains API, Projects API, and 4 more. Tagged areas include Company, Hosting, Static Sites, File Sharing, and Link Sharing.


  The Litehost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Litehost''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Litehost Plans Pricing
  plan_count: 4
  slug: litehost-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Litehost Rate Limits
  slug: litehost-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Litehost API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 7
  slug: litehost-io-rules
scopes:
- name: Litehost Scopes
  scope_count: 1
  slug: litehost-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Litehost Authentication
  slug: litehost-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Litehost Domain Security
  slug: litehost-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: archive-or-retire-a-project
  slug: litehost-io-archive-or-retire-a-project
  url: https://artifacts.apis.io/litehost-io/skills/litehost-io-archive-or-retire-a-project.md
- name: publish-a-temporary-link
  slug: litehost-io-publish-a-temporary-link
  url: https://artifacts.apis.io/litehost-io/skills/litehost-io-publish-a-temporary-link.md
- name: update-a-page-at-the-same-link
  slug: litehost-io-update-a-page-at-the-same-link
  url: https://artifacts.apis.io/litehost-io/skills/litehost-io-update-a-page-at-the-same-link.md
slug: litehost-io
tags:
- Company
- Hosting
- Static Sites
- File Sharing
- Link Sharing
- QR Codes
- MCP
- AI Agents
- Deployment
website: https://litehost.io/
---
