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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: photoproof.io Agentic Access
  operation_count: 28
  slug: photoproof-io-agentic-access
  summary_line: 28 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) that lets an AI app read a photographer's account, galleries, client selections and comments, recent activity a
  name: photoproof.io MCP Server
  slug: photoproof-io-mcp
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Devices API from photoproof.io, for devices.
  name: photoproof.io Devices API
  slug: photoproof-io-devices-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Events API from photoproof.io, for events.
  name: photoproof.io Events API
  slug: photoproof-io-events-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Galleries API from photoproof.io, for galleries.
  name: photoproof.io Galleries API
  slug: photoproof-io-galleries-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Health API from photoproof.io, for health.
  name: photoproof.io Health API
  slug: photoproof-io-health-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Hooks API from photoproof.io, for hooks.
  name: photoproof.io Hooks API
  slug: photoproof-io-hooks-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The License API from photoproof.io, for license.
  name: photoproof.io License API
  slug: photoproof-io-license-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Me API from photoproof.io, for me.
  name: photoproof.io Me API
  slug: photoproof-io-me-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Pages API from photoproof.io, for pages.
  name: photoproof.io Pages API
  slug: photoproof-io-pages-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Plans API from photoproof.io, for plans.
  name: photoproof.io Plans API
  slug: photoproof-io-plans-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Search API from photoproof.io, for search.
  name: photoproof.io Search API
  slug: photoproof-io-search-api
- baseURL: https://photoproof.io
  baseurl_source: declared
  description: The Updates API from photoproof.io, for updates.
  name: photoproof.io Updates API
  slug: photoproof-io-updates-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/photoproof-io/agentic-access/photoproof-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photoproof-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/photoproof-io/rate-limits/photoproof-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photoproof-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photoproof-io/plans/photoproof-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoproof-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/rules/photoproof-io-rules.yml
  title: ''
  type: Spectral
  url: rules/photoproof-io-rules.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/json-ld/photoproof-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/photoproof-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/photoproof-io/vocabulary/photoproof-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/photoproof-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/photoproof-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/data-model/photoproof-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/photoproof-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/photoproof-io/cli/photoproof-io-cli.yml
  title: ''
  type: CLI
  url: cli/photoproof-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/photoproof-io/changelog/photoproof-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/photoproof-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/conventions/photoproof-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photoproof-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://photoproof.io/security
- group: auth
  href: https://artifacts.apis.io/photoproof-io/scopes/photoproof-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photoproof-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/lifecycle/photoproof-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/photoproof-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/errors/photoproof-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoproof-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/photoproof-io/conformance/photoproof-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoproof-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoproof-io/llms/photoproof-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoproof-io-llms.txt
- group: build
  href: https://artifacts.apis.io/photoproof-io/mcp/photoproof-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/photoproof-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/photoproof-io/mcp/photoproof-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photoproof-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/photoproof-io/well-known/photoproof-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoproof-io-security.txt
- group: agent
  href: https://artifacts.apis.io/photoproof-io/well-known/photoproof-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoproof-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoproof-io/hosts/photoproof-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photoproof-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/photoproof-io/integrations/photoproof-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/photoproof-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/photoproof-io/vendors/photoproof-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photoproof-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/photoproof-io/packages/photoproof-io-packages.yml
  title: ''
  type: SDKs
  url: packages/photoproof-io-packages.yml
- group: build
  href: https://artifacts.apis.io/photoproof-io/packages/photoproof-io-packages.yml
  title: ''
  type: Packages
  url: packages/photoproof-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://photoproof.io/security
- group: auth
  href: https://artifacts.apis.io/photoproof-io/authentication/photoproof-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoproof-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photoproof-io/security/photoproof-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/photoproof-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/photoproof-io/security/photoproof-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/photoproof-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/photoproof-io/security/photoproof-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoproof-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoproof.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://photoproof.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://photoproof.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://photoproof.io/openapi.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://photoproof.io/changelog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mikemorakis/photoproof-mcp
- group: start
  title: ''
  type: Login
  url: https://photoproof.io/login
- group: company
  title: ''
  type: Newsroom
  url: https://photoproof.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://photoproof.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photoproof.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://photoproof.io/signup?src=nav
- group: operate
  title: ''
  type: StatusPage
  url: https://photoproof.io/status
- group: operate
  title: ''
  type: Support
  url: https://photoproof.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photoproof.io/terms
- group: build
  title: ''
  type: Integrations
  url: https://photoproof.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photoproof.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://photoproof.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://photoproof.io/privacy
created: '2026-12-25'
description: 'photoproof.io is online photo proofing software for photographers: a photographer shares one gallery link, clients select, reject or comment on each photo and confirm their picks without creating an account, and the photographer delivers full-resolution finals from the same gallery, with selected-photo codes for Lightroom, watermarking, passwords and download locks. For developers it publishes a public read-only REST API (plans, public pages, site search, service health) described in OpenAPI 3.1, token-protected endpoints for a photographer''s own galleries, uploads, client selections and REST-hook webhooks, a remote OAuth MCP server at photoproof.io/mcp for Claude, ChatGPT and Cursor, and an MIT-licensed npm CLI and typed client.'
image: https://photoproof.io/logo-512.png
json_schemas:
- name: Gallery
  property_count: 5
  slug: photoproof-io-gallery
- name: Page
  property_count: 5
  slug: photoproof-io-page
- name: Plan
  property_count: 10
  slug: photoproof-io-plan
- name: SearchResult
  property_count: 6
  slug: photoproof-io-search-result
- name: UploadMeta
  property_count: 7
  slug: photoproof-io-upload-meta
- name: WritePhoto
  property_count: 9
  slug: photoproof-io-write-photo
jsonld:
- class_count: 8
  name: Photoproof Io Context
  property_count: 38
  slug: photoproof-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at photoproof.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: photoproof.io MCP Server
  slug: io-photoproof-mcp
modified: '2026-12-25'
name: photoproof.io
nav: Providers
network: true
overview: 'photoproof.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Devices API, Events API, Galleries API, and 9 more. Tagged areas include Company, Photography, Photo Proofing, Client Galleries, and MCP.


  The photoproof.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  photoproof.io''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, signup flow, and 42 more developer resources.'
plans:
- name: photoproof.io Plans Pricing
  plan_count: 6
  slug: photoproof-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: photoproof.io Rate Limits
  slug: photoproof-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: photoproof.io API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 4
  slug: photoproof-io-rules
scopes:
- name: photoproof.io Scopes
  scope_count: 2
  slug: photoproof-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.63
      facet: regulatory
      mean: 15.1
      score: 59.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 65.1
    discoverability: 86.7
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: photoproof.io Authentication
  slug: photoproof-io-authentication
  summary_line: http/oauth2/none · 3 schemes
- kind: domain-security
  name: photoproof.io Domain Security
  slug: photoproof-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: photoproof.io Vulnerability Disclosure
  slug: photoproof-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: photoproof.io Trust Center
  slug: photoproof-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: photoproof-io-create-gallery-and-upload
  slug: photoproof-io-create-gallery-and-upload
  url: https://artifacts.apis.io/photoproof-io/skills/photoproof-io-create-gallery-and-upload.md
- name: photoproof-io-retrieve-client-selections
  slug: photoproof-io-retrieve-client-selections
  url: https://artifacts.apis.io/photoproof-io/skills/photoproof-io-retrieve-client-selections.md
- name: photoproof-io-subscribe-webhook
  slug: photoproof-io-subscribe-webhook
  url: https://artifacts.apis.io/photoproof-io/skills/photoproof-io-subscribe-webhook.md
slug: photoproof-io
tags:
- Company
- Photography
- Photo Proofing
- Client Galleries
- MCP
- OAuth
- Webhook
- Software-as-a-Service
website: https://photoproof.io/
---
