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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Nitrozen Agentic Access
  operation_count: 16
  slug: nitrozen-io-agentic-access
  summary_line: 16 operations · 8 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote Model Context Protocol server (streamable HTTP) that lets AI assistants such as Claude, Cursor, Windsurf, VS Code and Zed list, create, update, publish and delete changelog projects and '
  name: Nitrozen MCP Server
  slug: nitrozen-mcp-server
- baseURL: https://nitrozen.io/api/v1
  baseurl_source: declared
  description: API token management
  name: Nitrozen Authentication API
  slug: nitrozen-io-authentication-api
- baseURL: https://nitrozen.io/api/v1
  baseurl_source: declared
  description: Changelog entry management
  name: Nitrozen Entries API
  slug: nitrozen-io-entries-api
- baseURL: https://nitrozen.io/api/v1
  baseurl_source: declared
  description: Changelog project management
  name: Nitrozen Projects API
  slug: nitrozen-io-projects-api
- baseURL: https://nitrozen.io/api/v1
  baseurl_source: declared
  description: Public endpoints (no authentication required)
  name: Nitrozen Public API
  slug: nitrozen-io-public-api
- baseURL: https://nitrozen.io/api/v1
  baseurl_source: declared
  description: User profile and usage
  name: Nitrozen Users API
  slug: nitrozen-io-users-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/nitrozen-io/agentic-access/nitrozen-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nitrozen-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nitrozen-io/rate-limits/nitrozen-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nitrozen-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nitrozen-io/plans/nitrozen-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nitrozen-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/rules/nitrozen-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nitrozen-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/json-ld/nitrozen-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nitrozen-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nitrozen-io/vocabulary/nitrozen-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nitrozen-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nitrozen-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/data-model/nitrozen-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nitrozen-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/components/nitrozen-io-components.yml
  title: ''
  type: Components
  url: components/nitrozen-io-components.yml
- group: operate
  href: https://artifacts.apis.io/nitrozen-io/changelog/nitrozen-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nitrozen-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/conventions/nitrozen-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nitrozen-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nitrozen-io/scopes/nitrozen-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nitrozen-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/lifecycle/nitrozen-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nitrozen-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/errors/nitrozen-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nitrozen-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nitrozen-io/conformance/nitrozen-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nitrozen-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nitrozen-io/llms/nitrozen-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nitrozen-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nitrozen-io/a2a/nitrozen-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nitrozen-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/nitrozen-io/mcp/nitrozen-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nitrozen-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nitrozen-io/mcp/nitrozen-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nitrozen-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nitrozen-io/well-known/nitrozen-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nitrozen-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nitrozen-io/hosts/nitrozen-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nitrozen-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nitrozen-io/integrations/nitrozen-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nitrozen-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nitrozen-io/vendors/nitrozen-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nitrozen-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nitrozen-io/packages/nitrozen-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nitrozen-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nitrozen-io/packages/nitrozen-io-packages.yml
  title: ''
  type: Packages
  url: packages/nitrozen-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nitrozen-io/authentication/nitrozen-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nitrozen-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nitrozen-io/security/nitrozen-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitrozen-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nitrozen.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nitrozen.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nitrozen.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nitrozen.io/docs
- group: start
  title: ''
  type: SignUp
  url: https://nitrozen.io/register
- group: start
  title: ''
  type: Login
  url: https://nitrozen.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://nitrozen.io/#pricing
- group: company
  title: ''
  type: Blog
  url: https://nitrozen.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.nitrozen.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nitrozenio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nitrozen.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nitrozen.io/privacy
- group: other
  title: ''
  type: APICatalog
  url: https://nitrozen.io/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nitrozen.io/privacy
created: '2026-12-25'
description: Nitrozen is a product changelog platform for SaaS and software teams, built by A2 Ventures in India. Teams publish product updates to hosted public changelog pages with custom domains and an embeddable what's-new widget, and automate entries through a REST API, official Node.js, Python and Go SDKs, a Terraform provider, a GitHub Action, and a hosted remote MCP server for AI assistants authenticated with OAuth 2.1 or API tokens.
image: https://nitrozen.io/images/og-nitrozen.png
json_schemas:
- name: EntryInput
  property_count: 5
  slug: nitrozen-io-entry-input
- name: Entry
  property_count: 8
  slug: nitrozen-io-entry
- name: NewToken
  property_count: 4
  slug: nitrozen-io-new-token
- name: Project
  property_count: 10
  slug: nitrozen-io-project
- name: Usage
  property_count: 4
  slug: nitrozen-io-usage
- name: User
  property_count: 5
  slug: nitrozen-io-user
jsonld:
- class_count: 11
  name: Nitrozen Io Context
  property_count: 29
  slug: nitrozen-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nitrozen.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: Nitrozen MCP Server
  slug: nitrozen
modified: '2026-12-25'
name: Nitrozen
nav: Providers
network: true
overview: 'Nitrozen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Entries API, Projects API, and 3 more. Tagged areas include Changelog, Release Notes, Product Updates, Developer Tools, and Software-as-a-Service.


  The Nitrozen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nitrozen''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 34 more developer resources.'
plans:
- name: Nitrozen Plans Pricing
  plan_count: 4
  slug: nitrozen-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Nitrozen Rate Limits
  slug: nitrozen-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Nitrozen API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: nitrozen-io-rules
scopes:
- name: Nitrozen Scopes
  scope_count: 3
  slug: nitrozen-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.19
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
    contract_quality: 34.6
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nitrozen Authentication
  slug: nitrozen-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Nitrozen Domain Security
  slug: nitrozen-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 4
skills:
- name: check-plan-usage
  slug: nitrozen-io-check-plan-usage
  url: https://artifacts.apis.io/nitrozen-io/skills/nitrozen-io-check-plan-usage.md
- name: manage-projects
  slug: nitrozen-io-manage-projects
  url: https://artifacts.apis.io/nitrozen-io/skills/nitrozen-io-manage-projects.md
- name: publish-changelog-entry
  slug: nitrozen-io-publish-changelog-entry
  url: https://artifacts.apis.io/nitrozen-io/skills/nitrozen-io-publish-changelog-entry.md
- name: read-public-changelog
  slug: nitrozen-io-read-public-changelog
  url: https://artifacts.apis.io/nitrozen-io/skills/nitrozen-io-read-public-changelog.md
slug: nitrozen-io
tags:
- Changelog
- Release Notes
- Product Updates
- Developer Tools
- Software-as-a-Service
- MCP
- Widgets
website: https://nitrozen.io/
---
