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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: GTM Works Agentic Access
  operation_count: 9
  slug: gtmworks-ai-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Remote MCP server that runs the free, read-only GTM Works audit of an Apollo.io workspace from Claude or ChatGPT, together with the Apollo.io account dedupe scan. Tools list audits, start an audit, re
  name: Apollo.io Audit by GTM Works (MCP)
  slug: apollo-io-audit-mcp
- description: Remote MCP servers (connectors) for Claude, ChatGPT and Claude Code, all signed in with one GTM Works account over OAuth 2.1 - GTM Context, Replies for Reddit, Reconnect for LinkedIn, LinkedIn Outreac
  name: GTM Works MCP Servers
  slug: gtm-mcp-servers
- baseURL: https://app.gtmworks.ai/api/v1
  baseurl_source: declared
  description: The Change API from GTM Works, for change.
  name: GTM Works Change API
  slug: gtmworks-ai-change-api
- baseURL: https://app.gtmworks.ai/api/v1
  baseurl_source: declared
  description: Draws from the plan
  name: GTM Works Check API
  slug: gtmworks-ai-check-api
- baseURL: https://app.gtmworks.ai/api/v1
  baseurl_source: declared
  description: Never limited
  name: GTM Works Read API
  slug: gtmworks-ai-read-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/gtmworks-ai/agentic-access/gtmworks-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gtmworks-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gtmworks-ai/rate-limits/gtmworks-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gtmworks-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gtmworks-ai/plans/gtmworks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtmworks-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/rules/gtmworks-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gtmworks-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/json-ld/gtmworks-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gtmworks-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/vocabulary/gtmworks-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gtmworks-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gtmworks-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/data-model/gtmworks-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gtmworks-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/conventions/gtmworks-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gtmworks-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/errors/gtmworks-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gtmworks-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gtmworks-ai/conformance/gtmworks-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtmworks-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtmworks-ai/llms/gtmworks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtmworks-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/gtmworks-ai/mcp/gtmworks-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gtmworks-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gtmworks-ai/mcp/gtmworks-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gtmworks-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gtmworks-ai/well-known/gtmworks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtmworks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtmworks-ai/hosts/gtmworks-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gtmworks-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/gtmworks-ai/integrations/gtmworks-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gtmworks-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gtmworks-ai/vendors/gtmworks-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gtmworks-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gtmworks-ai/scopes/gtmworks-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gtmworks-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gtmworks-ai/authentication/gtmworks-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtmworks-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gtmworks-ai/security/gtmworks-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gtmworks-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gtmworks-ai/security/gtmworks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtmworks-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gtmworks.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.gtmworks.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://app.gtmworks.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://app.gtmworks.ai/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gtmworks.ai/gtm-context
- group: company
  title: ''
  type: Blog
  url: https://www.gtmworks.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gtmworks.ai/company/contact
- group: start
  title: ''
  type: Login
  url: https://app.gtmworks.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://app.gtmworks.ai/gtm-context/start
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gtmworks.ai/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.gtmworks.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.gtmworks.ai/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.gtmworks.ai/legal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.gtmworks.ai/legal
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.gtmworks.ai/security
created: '2026-12-24'
description: GTM Works is a go-to-market services and software company focused on Apollo.io, Claude and outbound sales. It publishes the GTM Context API, a REST API (with an OpenAPI 3.1 file) for reading a company's GTM context, checking whether a named company is a fit, checking outbound copy against writing rules and producing account scorecards, plus a family of remote MCP servers for Claude and ChatGPT, including the Apollo.io Audit by GTM Works connector listed in the official MCP Registry under the ai.gtmworks namespace.
image: https://www.gtmworks.ai/images/og-default.png
json_schemas:
- name: ChangeResult
  property_count: 5
  slug: gtmworks-ai-change-result
- name: Change
  property_count: 7
  slug: gtmworks-ai-change
- name: Context
  property_count: 10
  slug: gtmworks-ai-context
- name: CopyCheck
  property_count: 4
  slug: gtmworks-ai-copy-check
- name: FitCheck
  property_count: 6
  slug: gtmworks-ai-fit-check
- name: Scorecard
  property_count: 9
  slug: gtmworks-ai-scorecard
jsonld:
- class_count: 8
  name: Gtmworks Ai Context
  property_count: 36
  slug: gtmworks-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.gtmworks.ai over streamable HTTP requiring OAuth; 5 tools listed.
  name: Apollo.io Audit by GTM Works
  slug: apollo-io-audit-by-gtm-works
modified: '2026-12-24'
name: GTM Works
nav: Providers
network: true
overview: 'GTM Works publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Change API, Check API, Read API, and 2 more. Tagged areas include Company, Sales, Go-To-Market, Outbound, and Apollo.io.


  The GTM Works catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GTM Works'' developer surface includes authentication, documentation, API reference, pricing, engineering blog, getting-started guide, signup flow, and 30 more developer resources.'
plans:
- name: GTM Works Plans Pricing
  plan_count: 4
  slug: gtmworks-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: GTM Works Rate Limits
  slug: gtmworks-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: GTM Works API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: gtmworks-ai-rules
scopes:
- name: GTM Works Scopes
  scope_count: 5
  slug: gtmworks-ai-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.15
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 38.1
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
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GTM Works Authentication
  slug: gtmworks-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: GTM Works Domain Security
  slug: gtmworks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GTM Works Vulnerability Disclosure
  slug: gtmworks-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: GTM Works Trust Center
  slug: gtmworks-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: gtmworks-ai-check-outbound-copy
  slug: gtmworks-ai-check-outbound-copy
  url: https://artifacts.apis.io/gtmworks-ai/skills/gtmworks-ai-check-outbound-copy.md
- name: gtmworks-ai-qualify-an-account
  slug: gtmworks-ai-qualify-an-account
  url: https://artifacts.apis.io/gtmworks-ai/skills/gtmworks-ai-qualify-an-account.md
- name: gtmworks-ai-update-the-gtm-context
  slug: gtmworks-ai-update-the-gtm-context
  url: https://artifacts.apis.io/gtmworks-ai/skills/gtmworks-ai-update-the-gtm-context.md
slug: gtmworks-ai
tags:
- Company
- Sales
- Go-To-Market
- Outbound
- Apollo.io
- MCP
- Sales Intelligence
website: https://www.gtmworks.ai/
---
