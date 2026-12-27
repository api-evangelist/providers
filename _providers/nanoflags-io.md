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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 2
  name: NanoFlags Agentic Access
  operation_count: 55
  slug: nanoflags-io-agentic-access
  summary_line: 55 operations · 23 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'The edge serves published, signed flag configuration to SDKs (bundle, manifest, WebSocket live updates, server-sent events, telemetry events, test sessions) and offers the CI and admin endpoints used '
  name: NanoFlags Edge HTTP API
  slug: edge-http-api
- description: Hosted MCP server (Streamable HTTP with OAuth) and local npx package that let AI agents list environments and flags, explain and create flags, edit drafts, open change requests and check their status.
  name: NanoFlags MCP Server
  slug: mcp-server
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Who did what, when; includes every API token use.
  name: NanoFlags Audit log API
  slug: nanoflags-io-audit-log-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Reviewed changes and independent approvals.
  name: NanoFlags Changes API
  slug: nanoflags-io-changes-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Environments and their publishing policy.
  name: NanoFlags Environments API
  slug: nanoflags-io-environments-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: A flag's draft configuration per environment.
  name: NanoFlags Flag configurations API
  slug: nanoflags-io-flag-configurations-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Flag definitions (shared by every environment of a project).
  name: NanoFlags Flags API
  slug: nanoflags-io-flags-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Importing flags from flagd, the NanoFlags import format or other tools' exports into drafts (scope flags:write).
  name: NanoFlags Imports API
  slug: nanoflags-io-imports-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Slack destinations for release notifications (scope integrations:write).
  name: NanoFlags Integrations API
  slug: nanoflags-io-integrations-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: 'Emergency stop: serve a flag''s off value now without review, then restore it through a reviewed change (scope flags:kill).'
  name: NanoFlags Kill switch API
  slug: nanoflags-io-kill-switch-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Organization members and their effective access per project and environment (scope members:read).
  name: NanoFlags Members API
  slug: nanoflags-io-members-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: This API description.
  name: NanoFlags Meta API
  slug: nanoflags-io-meta-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Projects of the token's organization.
  name: NanoFlags Projects API
  slug: nanoflags-io-projects-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Publishing an environment's draft as a new revision.
  name: NanoFlags Publishing API
  slug: nanoflags-io-publishing-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Immutable published revisions, diffs and restore-to-draft.
  name: NanoFlags Revisions API
  slug: nanoflags-io-revisions-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Saved scenarios and their run results.
  name: NanoFlags Scenarios API
  slug: nanoflags-io-scenarios-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Publishing a pinned draft at a future time, under the same rules as publishing now (Team plan and above).
  name: NanoFlags Scheduled publishing API
  slug: nanoflags-io-scheduled-publishing-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Key metadata, never key material.
  name: NanoFlags SDK keys API
  slug: nanoflags-io-sdk-keys-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Reusable audiences, part of every environment's draft.
  name: NanoFlags Segments API
  slug: nanoflags-io-segments-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: The token making the request.
  name: NanoFlags Token API
  slug: nanoflags-io-token-api
- baseURL: https://edge.nanoflags.io/api/v1
  baseurl_source: declared
  description: Sampled evaluation usage per flag and project (scope insights:read).
  name: NanoFlags Usage insights API
  slug: nanoflags-io-usage-insights-api
artifact_total: 41
asyncapis:
- description: ''
  name: Nanoflags Io Webhooks
  slug: nanoflags-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nanoflags-io/agentic-access/nanoflags-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nanoflags-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nanoflags-io/rate-limits/nanoflags-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nanoflags-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nanoflags-io/plans/nanoflags-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nanoflags-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/rules/nanoflags-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nanoflags-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/json-ld/nanoflags-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nanoflags-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nanoflags-io/vocabulary/nanoflags-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanoflags-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nanoflags-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/asyncapi/nanoflags-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nanoflags-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/data-model/nanoflags-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nanoflags-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/nanoflags-io/cli/nanoflags-io-cli.yml
  title: ''
  type: CLI
  url: cli/nanoflags-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nanoflags-io/changelog/nanoflags-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nanoflags-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/conventions/nanoflags-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nanoflags-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/conventions/nanoflags-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nanoflags-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/scopes/nanoflags-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nanoflags-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/lifecycle/nanoflags-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nanoflags-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/errors/nanoflags-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nanoflags-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/errors/nanoflags-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nanoflags-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nanoflags-io/conformance/nanoflags-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanoflags-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanoflags-io/llms/nanoflags-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanoflags-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nanoflags-io/mcp/nanoflags-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nanoflags-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nanoflags-io/mcp/nanoflags-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nanoflags-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/well-known/nanoflags-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nanoflags-io-security.txt
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/well-known/nanoflags-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nanoflags-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nanoflags-io/well-known/nanoflags-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nanoflags-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nanoflags-io/hosts/nanoflags-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nanoflags-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nanoflags-io/integrations/nanoflags-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nanoflags-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nanoflags-io/vendors/nanoflags-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nanoflags-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nanoflags-io/packages/nanoflags-io-packages.yml
  title: ''
  type: Packages
  url: packages/nanoflags-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/authentication/nanoflags-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nanoflags-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nanoflags.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nanoflags.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nanoflags.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nanoflags.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://nanoflags.io/docs
- group: company
  title: ''
  type: Blog
  url: https://nanoflags.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://nanoflags.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://nanoflags.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nanoflags.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://nanoflags.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanoflags.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanoflags.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://nanoflags.io/contact
- group: company
  title: ''
  type: About
  url: https://nanoflags.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/motazalmaroai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/motazalmaroai/nanoflags-sdk
- group: operate
  title: ''
  type: StatusPage
  url: https://nanoflags.io/status
- group: auth
  title: ''
  type: Security
  url: https://nanoflags.io/security
- group: build
  title: ''
  type: SDKs
  url: https://nanoflags.io/developers
- group: build
  title: ''
  type: CLI
  url: https://nanoflags.io/docs/cli
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nanoflags.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/security/nanoflags-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nanoflags-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nanoflags-io/security/nanoflags-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanoflags-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nanoflags.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://nanoflags.io/legal/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://nanoflags.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://nanoflags.io/changelog
created: '2026-12-25'
description: NanoFlags is a hosted feature-flag service from Intinovate. SDKs evaluate flags locally in the application, changes are tested with saved scenario checks, approved by someone other than their author, and published as Ed25519-signed revisions that the SDKs verify. It offers a REST Management API, an edge HTTP API for SDKs, CI and admin tooling, webhooks, native SDKs across server, web and mobile languages, OpenFeature providers, a CLI, and a hosted MCP server that lets AI coding agents read flags, edit drafts and open change requests but never publish.
image: https://nanoflags.io/brand/covers/home-en.png
json_schemas:
- name: FlagInsights
  property_count: 16
  slug: nanoflags-io-flag-insights
- name: ImportRequest
  property_count: 10
  slug: nanoflags-io-import-request
- name: ImportResult
  property_count: 13
  slug: nanoflags-io-import-result
- name: ProjectInsights
  property_count: 13
  slug: nanoflags-io-project-insights
- name: Schedule
  property_count: 21
  slug: nanoflags-io-schedule
- name: SlackDestination
  property_count: 22
  slug: nanoflags-io-slack-destination
jsonld:
- class_count: 65
  name: Nanoflags Io Context
  property_count: 204
  slug: nanoflags-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nanoflags.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: NanoFlags MCP server
  slug: nanoflags-mcp-server
modified: '2026-12-25'
name: NanoFlags
nav: Providers
network: true
overview: 'NanoFlags publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Audit log API, Changes API, Environments API, and 18 more. Tagged areas include Company, Feature Flags, Release Management, Developer Tools, and OpenFeature.


  The NanoFlags catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NanoFlags'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 49 more developer resources.'
plans:
- name: NanoFlags Plans Pricing
  plan_count: 5
  slug: nanoflags-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: NanoFlags Rate Limits
  slug: nanoflags-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: NanoFlags API Rules
  rule_count: 75
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 10
  slug: nanoflags-io-rules
scopes:
- name: NanoFlags Scopes
  scope_count: 15
  slug: nanoflags-io-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.8
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.6
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NanoFlags Authentication
  slug: nanoflags-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: NanoFlags Domain Security
  slug: nanoflags-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NanoFlags Vulnerability Disclosure
  slug: nanoflags-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: nanoflags-propose-flag-change
  slug: nanoflags-io-propose-flag-change
  url: https://artifacts.apis.io/nanoflags-io/skills/nanoflags-io-propose-flag-change.md
- name: nanoflags-publish-approved-change
  slug: nanoflags-io-publish-approved-change
  url: https://artifacts.apis.io/nanoflags-io/skills/nanoflags-io-publish-approved-change.md
- name: nanoflags-roll-back-flag
  slug: nanoflags-io-roll-back-flag
  url: https://artifacts.apis.io/nanoflags-io/skills/nanoflags-io-roll-back-flag.md
slug: nanoflags-io
tags:
- Company
- Feature Flags
- Release Management
- Developer Tools
- OpenFeature
- MCP
- Approvals
- Configuration
website: https://nanoflags.io/
---
