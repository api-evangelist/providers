---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tu Repo Agentic Access
  operation_count: 4
  slug: turepo-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://turepo.com
  baseurl_source: declared
  description: The Alertas Sub API from Tu Repo, for alertas sub.
  name: Tu Repo Alertas Sub API
  slug: turepo-com-alertas-sub-api
- baseURL: https://turepo.com
  baseurl_source: declared
  description: The Perfil API from Tu Repo, for perfil.
  name: Tu Repo Perfil API
  slug: turepo-com-perfil-api
- baseURL: https://turepo.com
  baseurl_source: declared
  description: The Tasas API from Tu Repo, for tasas.
  name: Tu Repo Tasas API
  slug: turepo-com-tasas-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/turepo-com/agentic-access/turepo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turepo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/turepo-com/rules/turepo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/turepo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/turepo-com/json-ld/turepo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turepo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/turepo-com/vocabulary/turepo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turepo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turepo-com/data-model/turepo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turepo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/turepo-com/errors/turepo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turepo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turepo-com/conformance/turepo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turepo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turepo-com/llms/turepo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turepo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/turepo-com/mcp/turepo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/turepo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/turepo-com/well-known/turepo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turepo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/turepo-com/hosts/turepo-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turepo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/turepo-com/vendors/turepo-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/turepo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turepo.com/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turepo.com/privacidad/
- group: auth
  href: https://artifacts.apis.io/turepo-com/scopes/turepo-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/turepo-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/turepo-com/authentication/turepo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turepo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/turepo-com/security/turepo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turepo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turepo.com
- group: docs
  title: ''
  type: Documentation
  url: https://turepo.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://turepo.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://turepo.com/openapi.json
created: '2026-12-21'
description: Tu Repo provides a Venezuelan exchange-rate API aggregating data from BCV, Binance P2P, and TRM, offering real-time rates for the Venezuelan bolívar, US dollar, Euro, and Colombian peso, with historical data and payment profile insights, all free of ads and without registration requirements.
image: https://turepo.com/og.jpg?v=5
json_schemas:
- name: AlertSubscriptionRequest
  property_count: 3
  slug: turepo-com-alert-subscription-request
- name: PaymentProfile
  property_count: 4
  slug: turepo-com-payment-profile
- name: RatesResponse
  property_count: 12
  slug: turepo-com-rates-response
jsonld:
- class_count: 6
  name: Turepo Com Context
  property_count: 26
  slug: turepo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at turepo.com.
  name: Tu Repo MCP Server
  slug: turepo-com-mcp-yml
modified: '2026-12-21'
name: Tu Repo
nav: Providers
network: true
overview: 'Tu Repo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Alertas Sub API, Perfil API, and Tasas API. Tagged areas include Company, Exchange Rate, Venezuela, and Finance.


  The Tu Repo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tu Repo''s developer surface includes authentication, documentation, API reference, and 18 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Tu Repo API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: turepo-com-rules
scopes:
- name: Tu Repo Scopes
  scope_count: 4
  slug: turepo-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tu Repo Authentication
  slug: turepo-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tu Repo Domain Security
  slug: turepo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: turepo-com
tags:
- Company
- Exchange Rate
- Venezuela
- Finance
website: https://turepo.com
---
