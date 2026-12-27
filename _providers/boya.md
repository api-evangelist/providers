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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing expenses, teams, statements, and employees.
  name: Boya API
  slug: boya-api-2
- baseURL: https://api.boyahq.com/v2
  baseurl_source: declared
  description: Boya API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Boya API
  slug: boya-api
artifact_total: 10
asyncapis:
- description: ''
  name: Boya Webhooks
  slug: boya-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/boya/rate-limits/boya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boya/plans/boya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boya-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boya/rules/boya-rules.yml
  title: ''
  type: Spectral
  url: rules/boya-rules.yml
- group: design
  href: https://artifacts.apis.io/boya/vocabulary/boya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boya-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/boya/asyncapi/boya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boya-webhooks.yml
- group: design
  href: https://artifacts.apis.io/boya/conventions/boya-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boya-conventions.yml
- group: design
  href: https://artifacts.apis.io/boya/conventions/boya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boya-conventions.yml
- group: auth
  href: https://artifacts.apis.io/boya/authentication/boya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boya-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.boyahq.com/v2/versioning.md
- group: design
  href: https://artifacts.apis.io/boya/lifecycle/boya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boya/conformance/boya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boya-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boya/llms/boya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boya-llms.txt
- group: other
  href: https://artifacts.apis.io/boya/a2a/boya-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boya-a2a.yml
- group: agent
  href: https://artifacts.apis.io/boya/mcp/boya-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boya-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boya/well-known/boya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boya-well-known.yml
- group: other
  href: https://artifacts.apis.io/boya/hosts/boya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boya-hosts.yml
- group: other
  href: https://artifacts.apis.io/boya/vendors/boya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boya-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boyahq.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.boyahq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boyahq.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.boyahq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.boyahq.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.boyahq.com/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://developer.boyahq.com/
- group: auth
  href: https://artifacts.apis.io/boya/scopes/boya-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boya-scopes.yml
- group: auth
  href: https://artifacts.apis.io/boya/security/boya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boyahq.com/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI or other machine-readable contract found despite API reference listing endpoints.
  evidence:
  - status: 200
    url: https://developer.boyahq.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: Boya is a technology company focused on innovative solutions. We have the courage to challenge the status quo, a bias for action, curiosity and passion. Our customers love what we do and advocate on our behalf, driving limitless potential. We inspire each other with a thirst for excellence, integrity, humility, and continuous learning.
layout: provider
mcp_servers:
- description: Remote MCP server at developer.boyahq.com.
  name: Boya MCP Server
  slug: boya-mcp-yml
modified: '2026-12-11'
name: Boya
nav: Providers
network: true
overview: 'Boya is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking, Payments, Payroll, and Expense Management.


  The Boya catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Boya''s developer surface includes authentication, support, pricing, engineering blog, API reference, documentation, and 21 more developer resources.'
plans:
- name: Boya Plans Pricing
  plan_count: 3
  slug: boya-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Boya Rate Limits
  slug: boya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Boya API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: boya-rules
scopes:
- name: Boya Scopes
  scope_count: 19
  slug: boya-scopes
  summary_line: 19 scopes · clientCredentials
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 20.4
      score: 23.6
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.99
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 34.9
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Boya Authentication
  slug: boya-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Boya Domain Security
  slug: boya-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boya
tags:
- Fintech
- Banking
- Payments
- Payroll
- Expense Management
- Working Capital
website: https://boyahq.com/
---
