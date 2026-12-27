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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://databison.io/api/v1
  baseurl_source: declared
  description: REST API for searching people and companies by title, seniority, department, industry, size, revenue and location, looking up one person's email and phone from a LinkedIn URL or name and company, runn
  name: Data Bison API
  slug: data-bison-api
- description: Remote MCP server (streamable HTTP) at https://databison.io/mcp, listed in the official MCP Registry as io.databison/data-bison. MCP clients connect with OAuth sign-in (dynamic client registration, PK
  name: Data Bison MCP Server
  slug: data-bison-mcp-server
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/databison-io/rate-limits/databison-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/databison-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/databison-io/plans/databison-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databison-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/databison-io/rules/databison-io-rules.yml
  title: ''
  type: Spectral
  url: rules/databison-io-rules.yml
- group: design
  href: https://artifacts.apis.io/databison-io/json-ld/databison-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/databison-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/databison-io/vocabulary/databison-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databison-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/databison-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/databison-io/data-model/databison-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databison-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/databison-io/conventions/databison-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/databison-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/databison-io/security/databison-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/databison-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databison-io/authentication/databison-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databison-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/databison-io/scopes/databison-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/databison-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/databison-io/errors/databison-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databison-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/databison-io/conformance/databison-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databison-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/databison-io/llms/databison-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databison-io-llms.txt
- group: build
  href: https://artifacts.apis.io/databison-io/mcp/databison-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/databison-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/databison-io/mcp/databison-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/databison-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/databison-io/well-known/databison-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databison-io-security.txt
- group: agent
  href: https://artifacts.apis.io/databison-io/well-known/databison-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databison-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/databison-io/hosts/databison-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/databison-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/databison-io/integrations/databison-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/databison-io-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://databison.io/email-lists/media
- group: auth
  href: https://artifacts.apis.io/databison-io/security/databison-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/databison-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databison-io/security/databison-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databison-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://databison.io/
- group: docs
  title: ''
  type: Documentation
  url: https://databison.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://databison.io/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://databison.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://databison.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://databison.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://databison.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://databison.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://databison.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://databison.io/contact
- group: build
  title: ''
  type: Integrations
  url: https://databison.io/integrations
- group: company
  title: ''
  type: About
  url: https://databison.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://databison.io/remove
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://databison.io/mcp
  - status: 200
    url: https://databison.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Data Bison is a B2B contact database selling verified work emails and mobile numbers for business contacts and firmographic data on companies, on flat monthly plans. Every plan, including Free, includes a REST API at https://databison.io/api/v1 (bearer API key; people and company search, single-person email and phone lookup, credit-metered CSV exports, account credits) and a remote MCP server at https://databison.io/mcp with OAuth sign-in for Claude, ChatGPT, Cursor, Grok, Claude Code and Gemini CLI. Data Bison is run by Lead Bison LLC, a Wyoming company.
image: https://databison.io/icon-192.png
json_schemas:
- name: GetAccountResponse
  property_count: 5
  slug: databison-io-get-account-response
- name: GetExportsIdResponse
  property_count: 6
  slug: databison-io-get-exports-id-response
- name: GetPeopleLookupResponse
  property_count: 5
  slug: databison-io-get-people-lookup-response
- name: PostCompaniesSearchRequest
  property_count: 4
  slug: databison-io-post-companies-search-request
- name: PostExportsRequest
  property_count: 5
  slug: databison-io-post-exports-request
- name: PostPeopleSearchRequest
  property_count: 6
  slug: databison-io-post-people-search-request
jsonld:
- class_count: 10
  name: Databison Io Context
  property_count: 18
  slug: databison-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at databison.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Data Bison MCP Server
  slug: io-databison-data-bison
modified: '2026-12-24'
name: Data Bison
nav: Providers
network: true
overview: 'Data Bison is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Data, Contact Data, Lead Generation, Sales Intelligence, and Email Finder.


  The Data Bison catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Data Bison''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: Data Bison Plans Pricing
  plan_count: 5
  slug: databison-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 8
  name: Data Bison Rate Limits
  slug: databison-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Data Bison API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: databison-io-rules
scopes:
- name: Data Bison Scopes
  scope_count: 1
  slug: databison-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.82
      facet: regulatory
      mean: 15.1
      score: 47.2
      weight: 0.15
    base: 42.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.5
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
    contract_quality: 28.9
    developer_ergonomics: 34.3
    discoverability: 86.7
    operational_transparency: 38.1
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
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Data Bison Authentication
  slug: databison-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Data Bison Domain Security
  slug: databison-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Data Bison Vulnerability Disclosure
  slug: databison-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: find-and-export-contacts
  slug: databison-io-find-and-export-contacts
  url: https://artifacts.apis.io/databison-io/skills/databison-io-find-and-export-contacts.md
- name: look-up-a-person
  slug: databison-io-look-up-a-person
  url: https://artifacts.apis.io/databison-io/skills/databison-io-look-up-a-person.md
slug: databison-io
tags:
- B2B Data
- Contact Data
- Lead Generation
- Sales Intelligence
- Email Finder
- MCP
- Company
website: https://databison.io/
---
