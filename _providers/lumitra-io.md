---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    idempotency: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.lumitra.io
  baseurl_source: declared
  description: 'Read-only public query API over Lumitra''s stored restaurant corpus. GET /v1/public/intelligence/schema returns the self-describing query contract (grains, selectable fields, operators, limits, keyset '
  name: Lumitra Public Intelligence API
  slug: public-intelligence-api
- description: Hosted remote MCP server (streamable HTTP) that lets ChatGPT, Claude and compatible agents find restaurant groups, compare locations, menus and hiring activity, and track saved searches. Requires a Lu
  name: Lumitra Restaurant Intelligence MCP Server
  slug: mcp
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/lumitra-io/integrations/lumitra-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lumitra-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lumitra-io/vendors/lumitra-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lumitra-io-vendors.yml
- group: operate
  href: https://artifacts.apis.io/lumitra-io/rate-limits/lumitra-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumitra-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumitra-io/plans/lumitra-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumitra-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/rules/lumitra-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lumitra-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/json-ld/lumitra-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumitra-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumitra-io/vocabulary/lumitra-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumitra-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumitra-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/data-model/lumitra-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumitra-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lumitra-io/changelog/lumitra-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lumitra-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/conventions/lumitra-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumitra-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://lumitra.io/security
- group: auth
  href: https://artifacts.apis.io/lumitra-io/authentication/lumitra-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumitra-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumitra-io/scopes/lumitra-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lumitra-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/lifecycle/lumitra-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lumitra-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/errors/lumitra-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumitra-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumitra-io/conformance/lumitra-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumitra-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumitra-io/llms/lumitra-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumitra-io-llms.txt
- group: build
  href: https://artifacts.apis.io/lumitra-io/mcp/lumitra-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lumitra-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lumitra-io/mcp/lumitra-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumitra-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lumitra-io/well-known/lumitra-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumitra-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumitra-io/hosts/lumitra-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lumitra-io-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://lumitra.io/security
- group: auth
  href: https://artifacts.apis.io/lumitra-io/security/lumitra-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lumitra-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lumitra-io/security/lumitra-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumitra-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumitra.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lumitra.io/restaurant-b2b/research/restaurant-data-api
- group: start
  title: ''
  type: GettingStarted
  url: https://lumitra.io/restaurant-intelligence/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://lumitra.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://lumitra.io/about-lumitra/whats-new
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumitra.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumitra.io/terms
- group: operate
  title: ''
  type: Support
  url: https://lumitra.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://lumitra.io/signup
- group: build
  title: ''
  type: Integrations
  url: https://lumitra.io/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lumitra
- group: company
  title: ''
  type: Careers
  url: https://lumitra.io/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lumitra.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://lumitra.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.lumitra.io/mcp
  - status: 200
    url: https://lumitra.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Lumitra (Lumitra Inc., lumitra.io) is an AI sales platform for companies selling to restaurants, combining Company Intelligence, Visitor Intelligence and GTM Agents. Its restaurant database of U.S. restaurant companies, locations, menus, offers, people, jobs and listings is exposed to AI assistants through the hosted Lumitra Restaurant Intelligence MCP server (OAuth, listed in the official MCP registry) and to developers through a read-only public intelligence query API at api.lumitra.io that publishes its own machine-readable query schema.
image: https://lumitra.io/icon.png
jsonld:
- class_count: 2
  name: Lumitra Io Context
  property_count: 14
  slug: lumitra-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lumitra.io over streamable HTTP requiring OAuth; 3 tools listed.
  name: Lumitra Restaurant Intelligence MCP
  slug: io-github-lumitra-io-lumitra
modified: '2026-12-25'
name: Lumitra
nav: Providers
network: true
overview: 'Lumitra is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public Intelligence API, and 1 more. Tagged areas include Company, Restaurant, Sales Intelligence, B2B Data, and MCP.


  The Lumitra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumitra''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, signup flow, and 32 more developer resources.'
plans:
- name: Lumitra Plans Pricing
  plan_count: 3
  slug: lumitra-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 7
  name: Lumitra Rate Limits
  slug: lumitra-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Lumitra API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: lumitra-io-rules
scopes:
- name: Lumitra Scopes
  scope_count: 4
  slug: lumitra-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    base: 47.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 24.8
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    conformance: first-party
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
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lumitra Authentication
  slug: lumitra-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lumitra Domain Security
  slug: lumitra-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Lumitra Trust Center
  slug: lumitra-io-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: query-restaurant-intelligence
  slug: lumitra-io-query-restaurant-intelligence
  url: https://artifacts.apis.io/lumitra-io/skills/lumitra-io-query-restaurant-intelligence.md
slug: lumitra-io
tags:
- Company
- Restaurant
- Sales Intelligence
- B2B Data
- MCP
- Artificial Intelligence
- CRM
- Data
website: https://lumitra.io/
---
