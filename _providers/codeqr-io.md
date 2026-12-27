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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 60.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: CodeQR Agentic Access
  operation_count: 34
  slug: codeqr-io-agentic-access
  summary_line: 34 operations · 21 acting
api_count: 1
apis:
- description: Remote MCP server documented at docs.codeqr.io/mcp, exposing fourteen tools for short links, QR codes and analytics to MCP clients (Claude, Cursor, Gemini Enterprise) with OAuth 2.0 authorization.
  name: CodeQR MCP Server
  slug: codeqr-io-mcp-server
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Analytics API from CodeQR — 1 operation(s) for analytics.
  name: CodeQR Analytics API
  slug: codeqr-io-analytics-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Domains API from CodeQR — 2 operation(s) for domains.
  name: CodeQR Domains API
  slug: codeqr-io-domains-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Events API from CodeQR — 1 operation(s) for events.
  name: CodeQR Events API
  slug: codeqr-io-events-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Folders API from CodeQR — 2 operation(s) for folders.
  name: CodeQR Folders API
  slug: codeqr-io-folders-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Links API from CodeQR — 5 operation(s) for links.
  name: CodeQR Links API
  slug: codeqr-io-links-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Projects API from CodeQR — 2 operation(s) for projects.
  name: CodeQR Projects API
  slug: codeqr-io-projects-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The QR Codes API from CodeQR — 5 operation(s) for qr codes.
  name: CodeQR QR Codes API
  slug: codeqr-io-qr-codes-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Tags API from CodeQR — 2 operation(s) for tags.
  name: CodeQR Tags API
  slug: codeqr-io-tags-api
- baseURL: https://api.codeqr.io
  baseurl_source: declared
  description: The Track API from CodeQR — 2 operation(s) for track.
  name: CodeQR Track API
  slug: codeqr-io-track-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/codeqr-io/capabilities/codeqr-io-capability-edges.yml
  title: CodeQR Business Capability Map
  type: CapabilityMap
  url: capabilities/codeqr-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codeqr-io/agentic-access/codeqr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeqr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codeqr-io/rate-limits/codeqr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeqr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codeqr-io/plans/codeqr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeqr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/rules/codeqr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/codeqr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/json-ld/codeqr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codeqr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/codeqr-io/vocabulary/codeqr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeqr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codeqr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/data-model/codeqr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codeqr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/components/codeqr-io-components.yml
  title: ''
  type: Components
  url: components/codeqr-io-components.yml
- group: operate
  href: https://artifacts.apis.io/codeqr-io/changelog/codeqr-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeqr-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/conventions/codeqr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codeqr-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://codeqr.io/en/security
- group: auth
  href: https://artifacts.apis.io/codeqr-io/authentication/codeqr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeqr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codeqr-io/scopes/codeqr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codeqr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/lifecycle/codeqr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codeqr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/errors/codeqr-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeqr-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/errors/codeqr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeqr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codeqr-io/conformance/codeqr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeqr-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/codeqr-io/overlays/codeqr-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codeqr-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codeqr-io/llms/codeqr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeqr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/codeqr-io/a2a/codeqr-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codeqr-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/codeqr-io/mcp/codeqr-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codeqr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeqr-io/mcp/codeqr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codeqr-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-security.txt
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-app-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-app-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-api-security.txt
- group: auth
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-api-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeqr-io-api-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/codeqr-io/well-known/codeqr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeqr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeqr-io/hosts/codeqr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeqr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/codeqr-io/integrations/codeqr-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codeqr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codeqr-io/vendors/codeqr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeqr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/codeqr-io/packages/codeqr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/codeqr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/codeqr-io/packages/codeqr-io-packages.yml
  title: ''
  type: Packages
  url: packages/codeqr-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://codeqr.io/en/solutions/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.codeqr.io
- group: auth
  href: https://artifacts.apis.io/codeqr-io/security/codeqr-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/codeqr-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/codeqr-io/security/codeqr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeqr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeqr-io/security/codeqr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeqr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codeqr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codeqr.io/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codeqr.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codeqr.io/integrations/quickstart
- group: operate
  title: ''
  type: Support
  url: https://codeqr.io/en/help
- group: company
  title: ''
  type: Blog
  url: https://codeqr.io/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://codeqr.io/en/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://codeqr.io/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codeqr.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codeqr-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codeqr.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codeqr.io/en/privacy
- group: commercial
  href: https://artifacts.apis.io/codeqr-io/terms/codeqr-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codeqr-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codeqr-io/privacy/codeqr-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codeqr-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codeqr-io/eligibility/codeqr-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codeqr-io-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codeqr-io/codeqr-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codeqr-io/codeqr-mcp-remote
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://codeqr.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.codeqr.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.codeqr.io/.well-known/skills/index.json
created: '2026-11-04'
description: CodeQR (CodeQR.io, operated by CodeQR Inova Simples per its GitHub organization) is a SaaS platform for managed dynamic QR codes, trackable short links and interactive pages. Workflows create the codes, users change where they point after printing, and every scan is tracked with analytics. QR codes and short links can be managed through a REST API and SDKs, Make (Integromat) automations, or an MCP server for AI agents.
image: https://res.cloudinary.com/dhnaggn4g/image/upload/v1700072748/static/codeqr-thumbnail_w0oamm.png
json_schemas:
- name: AnalyticsCities
  property_count: 6
  slug: codeqr-io-analytics-cities
- name: AnalyticsContinents
  property_count: 5
  slug: codeqr-io-analytics-continents
- name: AnalyticsCountries
  property_count: 6
  slug: codeqr-io-analytics-countries
- name: AnalyticsRegions
  property_count: 7
  slug: codeqr-io-analytics-regions
- name: AnalyticsTimeseries
  property_count: 7
  slug: codeqr-io-analytics-timeseries
- name: AnalyticsTopLinks
  property_count: 9
  slug: codeqr-io-analytics-top-links
- name: ClickEvent
  property_count: 17
  slug: codeqr-io-click-event
- name: DomainSchema
  property_count: 11
  slug: codeqr-io-domain-schema
- name: FolderSchema
  property_count: 6
  slug: codeqr-io-folder-schema
- name: LeadEvent
  property_count: 20
  slug: codeqr-io-lead-event
- name: Link
  property_count: 50
  slug: codeqr-io-link-schema
- name: Project
  property_count: 19
  slug: codeqr-io-project-schema
- name: QRCode
  property_count: 71
  slug: codeqr-io-qr-code-schema
- name: SaleEvent
  property_count: 25
  slug: codeqr-io-sale-event
- name: Tag
  property_count: 3
  slug: codeqr-io-tag-schema
jsonld:
- class_count: 27
  name: Codeqr Io Context
  property_count: 127
  slug: codeqr-io-context
layout: provider
mcp_servers:
- description: Official hosted CodeQR MCP server (Streamable HTTP; SSE not offered). OAuth 2.0 with Dynamic Client Registration and PKCE S256; the user picks which CodeQR project to grant. Tool names below are as PU
  name: CodeQR MCP server
  slug: codeqr-mcp-server
modified: '2026-11-04'
name: CodeQR
nav: Providers
network: true
overview: 'CodeQR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics API, Domains API, Events API, and 7 more. Tagged areas include Company, QR Codes, Short Links, URL Shorteners, and Link Management.


  The CodeQR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CodeQR''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 54 more developer resources.'
plans:
- name: CodeQR Plans Pricing
  plan_count: 5
  slug: codeqr-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 7
  name: CodeQR Rate Limits
  slug: codeqr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: CodeQR API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 6
  slug: codeqr-io-rules
scopes:
- name: CodeQR Scopes
  scope_count: 17
  slug: codeqr-io-scopes
  summary_line: 17 scopes
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.92
  coverage:
    artifact_dirs: 37
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CodeQR Authentication
  slug: codeqr-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CodeQR Domain Security
  slug: codeqr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CodeQR Vulnerability Disclosure
  slug: codeqr-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CodeQR Trust Center
  slug: codeqr-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: create-dynamic-qr-code
  slug: codeqr-io-create-dynamic-qr-code
  url: https://artifacts.apis.io/codeqr-io/skills/codeqr-io-create-dynamic-qr-code.md
- name: manage-short-links
  slug: codeqr-io-manage-short-links
  url: https://artifacts.apis.io/codeqr-io/skills/codeqr-io-manage-short-links.md
- name: report-scan-analytics
  slug: codeqr-io-report-scan-analytics
  url: https://artifacts.apis.io/codeqr-io/skills/codeqr-io-report-scan-analytics.md
slug: codeqr-io
tags:
- Company
- QR Codes
- Short Links
- URL Shorteners
- Link Management
- Analytics
- Marketing
- MCP
website: https://codeqr.io/
---
