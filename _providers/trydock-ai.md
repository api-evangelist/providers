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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 2
  name: Dock Agentic Access
  operation_count: 89
  slug: trydock-ai-agentic-access
  summary_line: 89 operations · 60 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server that lets any MCP client work in Dock workspaces: rows, docs, HTML, files, comments, webhooks, billing, browser sessions, messaging and help articles. OAuth 2.1 wi'
  name: Dock MCP Server
  slug: dock-mcp-server
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Auth API from Dock, for auth.
  name: Dock Auth API
  slug: trydock-ai-auth-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Billing API from Dock, for billing.
  name: Dock Billing API
  slug: trydock-ai-billing-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Columns API from Dock, for columns.
  name: Dock Columns API
  slug: trydock-ai-columns-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Comments API from Dock, for comments.
  name: Dock Comments API
  slug: trydock-ai-comments-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Doc body API from Dock, for doc body.
  name: Dock Doc body API
  slug: trydock-ai-doc-body-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Events API from Dock, for events.
  name: Dock Events API
  slug: trydock-ai-events-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Files API from Dock, for files.
  name: Dock Files API
  slug: trydock-ai-files-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The HTML body API from Dock, for html body.
  name: Dock HTML body API
  slug: trydock-ai-html-body-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Keys API from Dock, for keys.
  name: Dock Keys API
  slug: trydock-ai-keys-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Members API from Dock, for members.
  name: Dock Members API
  slug: trydock-ai-members-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Referrals API from Dock, for referrals.
  name: Dock Referrals API
  slug: trydock-ai-referrals-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Rows API from Dock, for rows.
  name: Dock Rows API
  slug: trydock-ai-rows-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Sheets formulas API from Dock, for sheets formulas.
  name: Dock Sheets formulas API
  slug: trydock-ai-sheets-formulas-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Support API from Dock, for support.
  name: Dock Support API
  slug: trydock-ai-support-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Surfaces API from Dock, for surfaces.
  name: Dock Surfaces API
  slug: trydock-ai-surfaces-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Webhooks API from Dock, for webhooks.
  name: Dock Webhooks API
  slug: trydock-ai-webhooks-api
- baseURL: https://trydock.ai
  baseurl_source: declared
  description: The Workspaces API from Dock, for workspaces.
  name: Dock Workspaces API
  slug: trydock-ai-workspaces-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/trydock-ai/agentic-access/trydock-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trydock-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trydock-ai/rate-limits/trydock-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trydock-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trydock-ai/plans/trydock-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trydock-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/rules/trydock-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trydock-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/json-ld/trydock-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trydock-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trydock-ai/vocabulary/trydock-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trydock-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/data-model/trydock-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trydock-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/trydock-ai/cli/trydock-ai-cli.yml
  title: ''
  type: CLI
  url: cli/trydock-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/trydock-ai/changelog/trydock-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trydock-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/conventions/trydock-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trydock-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trydock.ai/security
- group: auth
  href: https://artifacts.apis.io/trydock-ai/authentication/trydock-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trydock-ai-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trydock.ai/
- group: design
  href: https://artifacts.apis.io/trydock-ai/lifecycle/trydock-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trydock-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/errors/trydock-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trydock-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trydock-ai/conformance/trydock-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trydock-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trydock-ai/llms/trydock-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trydock-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/trydock-ai/mcp/trydock-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trydock-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/trydock-ai/well-known/trydock-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trydock-ai-status-security.txt
- group: auth
  href: https://artifacts.apis.io/trydock-ai/well-known/trydock-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trydock-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/trydock-ai/well-known/trydock-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trydock-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trydock-ai/hosts/trydock-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trydock-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/trydock-ai/integrations/trydock-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trydock-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trydock-ai/vendors/trydock-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trydock-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/trydock-ai/packages/trydock-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/trydock-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/trydock-ai/packages/trydock-ai-packages.yml
  title: ''
  type: Packages
  url: packages/trydock-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://trydock.ai/help/webhooks
- group: auth
  title: ''
  type: Security
  url: https://trydock.ai/security
- group: docs
  title: ''
  type: APIReference
  url: https://trydock.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/trydock-ai/security/trydock-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trydock-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trydock-ai/security/trydock-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trydock-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trydock-ai/security/trydock-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trydock-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trydock.ai
- group: docs
  title: ''
  type: Documentation
  url: https://trydock.ai/help
- group: operate
  title: ''
  type: Support
  url: https://trydock.ai/help
- group: company
  title: ''
  type: Blog
  url: https://trydock.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://trydock.ai/blog/feed.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://trydock.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/try-dock-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://trydock.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://trydock.ai/signup
- group: start
  title: ''
  type: Login
  url: https://trydock.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trydock.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trydock.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trydock.ai/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://trydock.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trydock.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trydock.ai/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://trydock.ai/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://trydock.ai/privacy
created: '2026-12-24'
description: Dock (trydock.ai), operated by Vector Apps, Inc. and backed by Y Combinator (S26), gives businesses a team of AI business agents that work alongside people in shared cloud workspaces of tables, docs, HTML pages, files and video. Developers and agents reach the same workspaces through a Bearer-authenticated REST API described in OpenAPI 3.1, a hosted MCP server with OAuth 2.1 and dynamic client registration, a local stdio MCP bridge, the dock CLI, Server-Sent Events and HMAC-signed org webhooks.
image: https://trydock.ai/opengraph-image-pwu6ef?24574980cb1fe1b8
json_schemas:
- name: Workspace
  property_count: 12
  slug: trydock-ai-workspace
jsonld:
- class_count: 7
  name: Trydock Ai Context
  property_count: 43
  slug: trydock-ai-context
layout: provider
mcp_servers:
- description: 'Dock hosts a remote MCP server for its shared human/agent workspaces (workspaces, rows, docs, HTML surfaces, files, comments, webhooks, billing, browser sessions, help articles) and publishes a local '
  name: Dock MCP server
  slug: dock-mcp-server
modified: '2026-12-24'
name: Dock
nav: Providers
network: true
overview: 'Dock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Auth API, Billing API, Columns API, and 15 more. Tagged areas include Company, AI Agents, Business Agents, Workspace, and Collaboration.


  The Dock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dock''s developer surface includes CLI, changelog, authentication, API reference, documentation, support, engineering blog, and 43 more developer resources.'
plans:
- name: Dock Plans Pricing
  plan_count: 4
  slug: trydock-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Dock Rate Limits
  slug: trydock-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Dock API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 8
  slug: trydock-ai-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.74
      facet: regulatory
      mean: 15.1
      score: 60.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.78
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dock Authentication
  slug: trydock-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dock Domain Security
  slug: trydock-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dock Vulnerability Disclosure
  slug: trydock-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dock Trust Center
  slug: trydock-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: trydock-ai
tags:
- Company
- AI Agents
- Business Agents
- Workspace
- Collaboration
- MCP
- Productivity
website: https://trydock.ai
---
