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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 43.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.inten2.io/api/v1
  baseurl_source: declared
  description: The REST API the Inten2 web app is built on. Under /api/v1/workspaces/{workspaceID}/ it lists connected social accounts and proxies, starts browser tasks (runs) with a plain-language instruction, stre
  name: Inten2 REST API
  slug: inten2-rest-api
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets Claude and other OAuth-capable MCP clients work an Inten2 workspace: accounts, proxies and browser tasks, lead lists and enrichment, le'
  name: Inten2 MCP Server
  slug: inten2-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/inten2-io/rate-limits/inten2-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inten2-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inten2-io/plans/inten2-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inten2-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/rules/inten2-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inten2-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/json-ld/inten2-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inten2-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inten2-io/vocabulary/inten2-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inten2-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inten2-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/data-model/inten2-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inten2-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/inten2-io/changelog/inten2-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inten2-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/conventions/inten2-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inten2-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/conventions/inten2-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inten2-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/authentication/inten2-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inten2-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/scopes/inten2-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inten2-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/lifecycle/inten2-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inten2-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/errors/inten2-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/inten2-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/inten2-io/conformance/inten2-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inten2-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inten2-io/llms/inten2-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inten2-io-llms.txt
- group: build
  href: https://artifacts.apis.io/inten2-io/mcp/inten2-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/inten2-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/well-known/inten2-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inten2-io-security.txt
- group: agent
  href: https://artifacts.apis.io/inten2-io/well-known/inten2-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inten2-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inten2-io/hosts/inten2-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inten2-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inten2-io/vendors/inten2-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inten2-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/security/inten2-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inten2-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/security/inten2-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inten2-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inten2-io/security/inten2-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inten2-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inten2.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inten2.io/api/
- group: docs
  title: ''
  type: Documentation
  url: https://inten2.io/knowledgebase/
- group: docs
  title: ''
  type: APIReference
  url: https://inten2.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://inten2.io/knowledgebase/mcp/
- group: operate
  title: ''
  type: Support
  url: https://inten2.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://inten2.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.inten2.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.inten2.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inten2.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inten2.io/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://inten2.io/changelog/
- group: auth
  title: ''
  type: Security
  url: https://inten2.io/security/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://inten2.io/llms.txt
- group: company
  title: ''
  type: About
  url: https://inten2.io/about/
- group: operate
  title: ''
  type: Contact
  url: https://inten2.io/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inten2.io/gdpr/
- group: other
  title: ''
  type: DataResidency
  url: https://inten2.io/security/
- group: other
  title: ''
  type: ExitAssistance
  url: https://inten2.io/terms/
created: '2026-12-25'
description: 'Inten2 is a B2B prospecting and social outreach platform: teams describe an ideal customer profile, build and enrich lead lists with work emails and phone numbers, catch buying signals, run AI workers and flows, and reach out from their own LinkedIn, X, Instagram, Threads and Reddit accounts through browser tasks. Developers reach the same workspace through a REST API at api.inten2.io/api/v1 with OAuth-issued bearer tokens, a remote MCP server for AI assistants at mcp.inten2.io/mcp, and HMAC-signed form webhooks that drop website form submissions into lead lists.'
image: https://inten2.io/images/social-en.png
json_schemas:
- name: PostApiV1WorkspacesWorkspaceidRunsRequest
  property_count: 3
  slug: inten2-io-post-api-v1-workspaces-workspaceid-runs-request
- name: PostApiV1WorkspacesWorkspaceidRunsResponse
  property_count: 8
  slug: inten2-io-post-api-v1-workspaces-workspaceid-runs-response
jsonld:
- class_count: 4
  name: Inten2 Io Context
  property_count: 9
  slug: inten2-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.inten2.io requiring OAuth; 49 tools listed.
  name: Inten2 MCP Server
  slug: inten2-mcp-server
modified: '2026-12-25'
name: Inten2
nav: Providers
network: true
overview: 'Inten2 is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Lead Generation, Sales Prospecting, Outreach, and LinkedIn.


  The Inten2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inten2''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 36 more developer resources.'
plans:
- name: Inten2 Plans Pricing
  plan_count: 2
  slug: inten2-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Inten2 Rate Limits
  slug: inten2-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Inten2 API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: inten2-io-rules
scopes:
- name: Inten2 Scopes
  scope_count: 1
  slug: inten2-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    base: 45.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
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
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Inten2 Authentication
  slug: inten2-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Inten2 Domain Security
  slug: inten2-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inten2 Vulnerability Disclosure
  slug: inten2-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Inten2 Trust Center
  slug: inten2-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: start-browser-task
  slug: inten2-io-start-browser-task
  url: https://artifacts.apis.io/inten2-io/skills/inten2-io-start-browser-task.md
slug: inten2-io
tags:
- Company
- Lead Generation
- Sales Prospecting
- Outreach
- LinkedIn
- MCP
- AI Agents
- B2B
website: https://inten2.io/
---
