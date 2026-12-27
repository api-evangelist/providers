---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: Pagetool Agentic Access
  operation_count: 82
  slug: pagetool-io-agentic-access
  summary_line: 82 operations · 37 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP, stateless) exposing the Pagetool Agent API as tools so AI assistants such as Claude can build, edit, theme, version and publish websites and search and regis
  name: Pagetool MCP Server
  slug: pagetool-mcp-server
- baseURL: https://pagetool.io
  baseurl_source: declared
  description: The account API from Pagetool, for account.
  name: Pagetool Account API
  slug: pagetool-io-account-api
- baseURL: https://pagetool.io
  baseurl_source: declared
  description: The build API from Pagetool, for build.
  name: Pagetool Build API
  slug: pagetool-io-build-api
- baseURL: https://pagetool.io
  baseurl_source: declared
  description: The payment API from Pagetool, for payment.
  name: Pagetool Payment API
  slug: pagetool-io-payment-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/pagetool-io/agentic-access/pagetool-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagetool-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pagetool-io/rate-limits/pagetool-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagetool-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pagetool-io/plans/pagetool-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagetool-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/rules/pagetool-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pagetool-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/json-ld/pagetool-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagetool-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagetool-io/vocabulary/pagetool-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagetool-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagetool-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/data-model/pagetool-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagetool-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/conventions/pagetool-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagetool-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pagetool-io/scopes/pagetool-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pagetool-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/lifecycle/pagetool-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pagetool-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/errors/pagetool-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagetool-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagetool-io/conformance/pagetool-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagetool-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagetool-io/llms/pagetool-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagetool-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pagetool-io/mcp/pagetool-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pagetool-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pagetool-io/mcp/pagetool-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagetool-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pagetool-io/well-known/pagetool-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagetool-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagetool-io/hosts/pagetool-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pagetool-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pagetool-io/integrations/pagetool-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pagetool-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pagetool-io/authentication/pagetool-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagetool-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pagetool.io/
- group: auth
  href: https://artifacts.apis.io/pagetool-io/security/pagetool-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagetool-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pagetool.io/docs/AGENT_API.md
- group: commercial
  title: ''
  type: Pricing
  url: https://pagetool.io/pricing
- group: start
  title: ''
  type: Login
  url: https://pagetool.io/login?from=home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagetool.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagetool.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://pagetool.io/claude
- group: company
  title: ''
  type: About
  url: https://pagetool.io/about-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pagetool.io/privacy
created: '2026-12-25'
description: 'Pagetool (PageTool.io) is an AI-powered website builder and host, operated as an independent sole proprietorship in Ohio, United States. Sites can be built with a visual editor, from templates, by importing HTML, or through AI agents: Pagetool runs a hosted remote MCP server and the public REST Agent API it wraps, letting agents create free anonymous draft sites from a brief or HTML, edit sections and pages, theme, version and restore, manage forms and stats, search and register domains, and publish to a custom domain, with OAuth 2.1 (PKCE, dynamic client registration) for account-bound operations.'
image: https://pagetool.io/pagetool-share-1200x630.png
jsonld:
- class_count: 1
  name: Pagetool Io Context
  property_count: 5
  slug: pagetool-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pagetool.io over streamable HTTP requiring OAuth; 44 tools listed.
  name: Pagetool MCP Server
  slug: pagetool-agent-platform
modified: '2026-12-25'
name: Pagetool
nav: Providers
network: true
overview: 'Pagetool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Build API, Payment API, and 1 more. Tagged areas include Company, Website Builder, Web Hosting, Artificial Intelligence, and MCP.


  The Pagetool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pagetool''s developer surface includes authentication, documentation, pricing, getting-started guide, and 26 more developer resources.'
plans:
- name: Pagetool Plans Pricing
  plan_count: 4
  slug: pagetool-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 8
  name: Pagetool Rate Limits
  slug: pagetool-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Pagetool API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: pagetool-io-rules
scopes:
- name: Pagetool Scopes
  scope_count: 2
  slug: pagetool-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pagetool Authentication
  slug: pagetool-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Pagetool Domain Security
  slug: pagetool-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: build-draft-site
  slug: pagetool-io-build-draft-site
  url: https://artifacts.apis.io/pagetool-io/skills/pagetool-io-build-draft-site.md
- name: manage-site-forms-and-stats
  slug: pagetool-io-manage-site-forms-and-stats
  url: https://artifacts.apis.io/pagetool-io/skills/pagetool-io-manage-site-forms-and-stats.md
- name: register-domain-and-publish
  slug: pagetool-io-register-domain-and-publish
  url: https://artifacts.apis.io/pagetool-io/skills/pagetool-io-register-domain-and-publish.md
slug: pagetool-io
tags:
- Company
- Website Builder
- Web Hosting
- Artificial Intelligence
- MCP
- Domains
- No-Code
- Agents
website: https://pagetool.io/
---
