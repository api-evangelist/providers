---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Right Money Agentic Access
  operation_count: 17
  slug: rightmoney-com-agentic-access
  summary_line: 17 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.rightmoney.com
  baseurl_source: declared
  description: The Business API from Right Money — 6 operation(s) for business.
  name: Right Money Business API
  slug: rightmoney-com-business-api
- baseURL: https://app.rightmoney.com
  baseurl_source: declared
  description: The Onboarding API from Right Money — 6 operation(s) for onboarding.
  name: Right Money Onboarding API
  slug: rightmoney-com-onboarding-api
- baseURL: https://app.rightmoney.com
  baseurl_source: declared
  description: The User API from Right Money — 5 operation(s) for user.
  name: Right Money User API
  slug: rightmoney-com-user-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/rightmoney-com/capabilities/rightmoney-com-capability-edges.yml
  title: Right Money Business Capability Map
  type: CapabilityMap
  url: capabilities/rightmoney-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rightmoney-com/agentic-access/rightmoney-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rightmoney-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rightmoney-com/rules/rightmoney-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rightmoney-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rightmoney-com/json-ld/rightmoney-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rightmoney-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rightmoney-com/vocabulary/rightmoney-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rightmoney-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rightmoney-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rightmoney-com/data-model/rightmoney-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rightmoney-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rightmoney-com/errors/rightmoney-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rightmoney-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rightmoney-com/conformance/rightmoney-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rightmoney-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rightmoney-com/llms/rightmoney-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightmoney-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rightmoney-com/mcp/rightmoney-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rightmoney-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rightmoney-com/well-known/rightmoney-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rightmoney-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rightmoney-com/hosts/rightmoney-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rightmoney-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rightmoney-com/vendors/rightmoney-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rightmoney-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.rightmoney.com/business/signup
- group: auth
  href: https://artifacts.apis.io/rightmoney-com/authentication/rightmoney-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rightmoney-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rightmoney-com/security/rightmoney-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightmoney-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rightmoney.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rightmoney.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.rightmoney.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rightmoney.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rightmoney.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rightmoney.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightmoney.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightmoney.com/terms
created: '2026-11-23'
description: Right Money provides an AI‑driven financial wellness platform that lets users organize their money into three buckets – Bills, Lifestyle, and Freedom. Through a simple API, developers can integrate bank connections, transaction classification, and budgeting insights into AI agents or apps, enabling automated budgeting, alerts, and personalized financial advice.
json_schemas:
- name: ConfirmBody
  property_count: 4
  slug: rightmoney-com-confirm-body
- name: ConfirmResponse
  property_count: 6
  slug: rightmoney-com-confirm-response
- name: ReviewResponse
  property_count: 5
  slug: rightmoney-com-review-response
- name: StatusResponse
  property_count: 4
  slug: rightmoney-com-status-response
- name: TransactionsResponse
  property_count: 8
  slug: rightmoney-com-transactions-response
- name: UserStateResponse
  property_count: 8
  slug: rightmoney-com-user-state-response
jsonld:
- class_count: 11
  name: Rightmoney Com Context
  property_count: 49
  slug: rightmoney-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.rightmoney.com.
  name: Right Money MCP Server
  slug: rightmoney-com-mcp-yml
modified: '2026-11-23'
name: Right Money
nav: Providers
network: true
overview: 'Right Money publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Business API, Onboarding API, and User API. Tagged areas include Finance, Artificial Intelligence, Budgeting, Banking, and Personal Finance.


  The Right Money catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Right Money''s developer surface includes signup flow, authentication, documentation, API reference, pricing, engineering blog, support, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Right Money API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: rightmoney-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 41.2
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Right Money Authentication
  slug: rightmoney-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Right Money Domain Security
  slug: rightmoney-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rightmoney-com
tags:
- Finance
- Artificial Intelligence
- Budgeting
- Banking
- Personal Finance
website: https://rightmoney.com/
---
