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
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Class Action Hero Agentic Access
  operation_count: 43
  slug: classactionhero-app-agentic-access
  summary_line: 43 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.classactionhero.app
  baseurl_source: declared
  description: Open U.S. class action settlements plus the closed archive, Canadian settlements, court filings, derived analysis layers, CSV cuts and money-owed indexes, with keyed /v1 endpoints for settlement searc
  name: Class Action Hero Settlements API
  slug: settlements-api
- description: Remote Model Context Protocol server (Streamable HTTP) exposing settlement search, deadlines, payout status, breach checks, settlement-site verification and eligibility checks.
  name: Class Action Hero MCP Server
  slug: mcp-server
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/classactionhero-app/agentic-access/classactionhero-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/classactionhero-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/classactionhero-app/rate-limits/classactionhero-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classactionhero-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classactionhero-app/plans/classactionhero-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classactionhero-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/classactionhero-app/rules/classactionhero-app-rules.yml
  title: ''
  type: Spectral
  url: rules/classactionhero-app-rules.yml
- group: design
  href: https://artifacts.apis.io/classactionhero-app/json-ld/classactionhero-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/classactionhero-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/classactionhero-app/vocabulary/classactionhero-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/classactionhero-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/classactionhero-app/data-model/classactionhero-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/classactionhero-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/classactionhero-app/changelog/classactionhero-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/classactionhero-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/classactionhero-app/security/classactionhero-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/classactionhero-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/classactionhero-app/errors/classactionhero-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/classactionhero-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/classactionhero-app/conformance/classactionhero-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/classactionhero-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/classactionhero-app/llms/classactionhero-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/classactionhero-app-llms.txt
- group: other
  href: https://artifacts.apis.io/classactionhero-app/a2a/classactionhero-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/classactionhero-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/classactionhero-app/mcp/classactionhero-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/classactionhero-app-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/classactionhero-app/well-known/classactionhero-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/classactionhero-app-security.txt
- group: agent
  href: https://artifacts.apis.io/classactionhero-app/well-known/classactionhero-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/classactionhero-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/classactionhero-app/hosts/classactionhero-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/classactionhero-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/classactionhero-app/vendors/classactionhero-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/classactionhero-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://classactionhero.app/status/
- group: company
  title: ''
  type: Newsroom
  url: https://classactionhero.app/news/
- group: auth
  href: https://artifacts.apis.io/classactionhero-app/authentication/classactionhero-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/classactionhero-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/classactionhero-app/security/classactionhero-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/classactionhero-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/classactionhero-app/security/classactionhero-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classactionhero-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://classactionhero.app
- group: docs
  title: ''
  type: Documentation
  url: https://classactionhero.app/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://classactionhero.app/api/
- group: operate
  title: ''
  type: ChangeLog
  url: https://classactionhero.app/api/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/classactionhero
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://classactionhero.app/privacy/
- group: operate
  title: ''
  type: Support
  url: https://classactionhero.app/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://classactionhero.app/v1/tos
- group: commercial
  title: ''
  type: Pricing
  url: https://classactionhero.app/api/pro/
- group: other
  title: ''
  type: APIsJSON
  url: https://classactionhero.app/apis.json
created: '2026-12-16'
description: 'Class Action Hero is an independent public-interest tracker of open U.S. class action settlements: who qualifies, how much, deadlines, proof requirements, and whether closed settlements have paid. It publishes its settlement dataset as an open CC BY 4.0 JSON/CSV API with a free key tier and a paid Pro tier, an OpenAPI contract, an llms.txt, and a remote MCP server for agents.'
image: https://classactionhero.app/assets/keyart-fallback.jpg
json_schemas:
- name: SettlementEnvelope
  property_count: 9
  slug: classactionhero-app-settlement-envelope
- name: Settlement
  property_count: 32
  slug: classactionhero-app-settlement
jsonld:
- class_count: 3
  name: Classactionhero App Context
  property_count: 46
  slug: classactionhero-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.classactionhero.app; 8 tools listed.
  name: Class Action Hero MCP Server
  slug: class-action-hero-mcp-server
modified: '2026-12-16'
name: Class Action Hero
nav: Providers
network: true
overview: 'Class Action Hero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Settlements API, and 1 more. Tagged areas include Class Actions, Legal, Settlement, Consumer Protection, and Open Data.


  The Class Action Hero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Class Action Hero''s developer surface includes changelog, authentication, documentation, API reference, support, pricing, and 27 more developer resources.'
plans:
- name: Class Action Hero Plans Pricing
  plan_count: 1
  slug: classactionhero-app-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Class Action Hero Rate Limits
  slug: classactionhero-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Class Action Hero API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 5
  slug: classactionhero-app-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 13.3
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 32.6
    discoverability: 86.7
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Class Action Hero Authentication
  slug: classactionhero-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Class Action Hero Domain Security
  slug: classactionhero-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Class Action Hero Vulnerability Disclosure
  slug: classactionhero-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: classactionhero-app
tags:
- Class Actions
- Legal
- Settlement
- Consumer Protection
- Open Data
- MCP
website: https://classactionhero.app
---
