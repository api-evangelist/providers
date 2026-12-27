---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: RateAPI Agentic Access
  operation_count: 65
  slug: rateapi-dev-agentic-access
  summary_line: 65 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Operator-only routes. Not available to standard API keys.
  name: RateAPI Admin API
  slug: rateapi-dev-admin-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Issuing, inspecting, and revoking API keys, and reading quota usage.
  name: RateAPI API Key Management API
  slug: rateapi-dev-api-key-management-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: 'Aggregates over the served rate book: benchmarks, coverage, league tables, history, and rate-movement analytics.'
  name: RateAPI Data & Analytics API
  slug: rateapi-dev-data-analytics-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Standing monitors that re-run a decision on a schedule and deliver a signed webhook when their conditions are met.
  name: RateAPI Decision Monitors API
  slug: rateapi-dev-decision-monitors-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: 'Service description surfaces: the docs homepage, this OpenAPI spec, the capability catalog, and protected-resource metadata.'
  name: RateAPI Metadata API
  slug: rateapi-dev-metadata-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Monitor simulation and delivery inspection.
  name: RateAPI Monitors API
  slug: rateapi-dev-monitors-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: 'The decision endpoints. Start here: post a borrower context and get product-matched, ranked recommendations back.'
  name: RateAPI Primary - Decisions API
  slug: rateapi-dev-primary-decisions-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Published rate rows, including the keyless sample endpoint for verifying the response shape before you authenticate.
  name: RateAPI Rates API
  slug: rateapi-dev-rates-api
- baseURL: https://api.rateapi.dev
  baseurl_source: declared
  description: Institution reference data — credit unions, branches, membership eligibility, and NCUA quarterly facts.
  name: RateAPI Reference Data API
  slug: rateapi-dev-reference-data-api
artifact_total: 26
asyncapis:
- description: ''
  name: Rateapi Dev Webhooks
  slug: rateapi-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rateapi-dev/capabilities/rateapi-dev-capability-edges.yml
  title: RateAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/rateapi-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rateapi-dev/agentic-access/rateapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rateapi-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rateapi-dev/plans/rateapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rateapi-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/rules/rateapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rateapi-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/json-ld/rateapi-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rateapi-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/rateapi-dev/vocabulary/rateapi-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rateapi-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rateapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/asyncapi/rateapi-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rateapi-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/data-model/rateapi-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rateapi-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/rateapi-dev/cli/rateapi-dev-cli.yml
  title: ''
  type: CLI
  url: cli/rateapi-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/conventions/rateapi-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rateapi-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/conventions/rateapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rateapi-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rateapi-dev/authentication/rateapi-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rateapi-dev-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://rateapi.dev/deprecation-policy
- group: design
  href: https://artifacts.apis.io/rateapi-dev/lifecycle/rateapi-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rateapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/errors/rateapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rateapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rateapi-dev/conformance/rateapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rateapi-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rateapi-dev/llms/rateapi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rateapi-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/rateapi-dev/a2a/rateapi-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rateapi-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rateapi-dev/mcp/rateapi-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rateapi-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rateapi-dev/well-known/rateapi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rateapi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rateapi-dev/hosts/rateapi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rateapi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rateapi-dev/vendors/rateapi-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rateapi-dev-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://api.rateapi.dev/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://rateapi.dev/credit-unions/tennessee/trust
- group: auth
  title: ''
  type: Security
  url: https://rateapi.dev/credit-unions/michigan/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rate-api
- group: start
  title: ''
  type: GettingStarted
  url: https://rateapi.dev/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.rateapi.dev\
- group: docs
  title: ''
  type: APIReference
  url: https://rateapi.dev/api/reference
- group: auth
  href: https://artifacts.apis.io/rateapi-dev/security/rateapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rateapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rateapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://rateapi.dev/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://rateapi.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rateapi.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rateapi.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://rateapi.dev/contact
created: '2026-11-22'
description: RateAPI provides evidence‑backed credit‑union lending and deposit rate data for developers and AI agents. It aggregates daily‑verified mortgage, auto, HELOC, personal, student, equipment loan rates, as well as savings, CD, money‑market and IRA rates from over 3,700 US credit unions, exposing source URLs, snippets and observation timestamps via REST and MCP interfaces.
image: https://rateapi.dev/social-card.png
json_schemas:
- name: AccessCatalogResponse
  property_count: 7
  slug: rateapi-dev-access-catalog-response
- name: CreditUnionEligibilityRecord
  property_count: 27
  slug: rateapi-dev-credit-union-eligibility-record
- name: EligibilityCheckVerdict
  property_count: 16
  slug: rateapi-dev-eligibility-check-verdict
- name: PersonEligibilityMatch
  property_count: 14
  slug: rateapi-dev-person-eligibility-match
- name: ProtectedResourceMetadata
  property_count: 7
  slug: rateapi-dev-protected-resource-metadata
- name: ReachableOffersResponse
  property_count: 13
  slug: rateapi-dev-reachable-offers-response
jsonld:
- class_count: 94
  name: Rateapi Dev Context
  property_count: 402
  slug: rateapi-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rateapi.dev requiring OAuth.
  name: RateAPI MCP Server
  slug: rateapi-dev-mcp-yml
modified: '2026-11-22'
name: RateAPI
nav: Providers
network: true
overview: 'RateAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin API, API Key Management API, Data & Analytics API, and 6 more. Tagged areas include Lending, Deposits, Credit Union, and Rate Data.


  The RateAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RateAPI''s developer surface includes CLI, authentication, getting-started guide, API reference, documentation, pricing, support, and 30 more developer resources.'
plans:
- name: RateAPI Plans Pricing
  plan_count: 2
  slug: rateapi-dev-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: RateAPI API Rules
  rule_count: 77
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 16
  slug: rateapi-dev-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 20.4
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 59.9
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RateAPI Authentication
  slug: rateapi-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RateAPI Domain Security
  slug: rateapi-dev-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: rateapi-dev-api-key-management
  slug: rateapi-dev-api-key-management
  url: https://artifacts.apis.io/rateapi-dev/skills/rateapi-dev-api-key-management.md
- name: rateapi-dev-decision-monitor-simulation
  slug: rateapi-dev-decision-monitor-simulation
  url: https://artifacts.apis.io/rateapi-dev/skills/rateapi-dev-decision-monitor-simulation.md
- name: rateapi-dev-find-eligible-credit-unions
  slug: rateapi-dev-find-eligible-credit-unions
  url: https://artifacts.apis.io/rateapi-dev/skills/rateapi-dev-find-eligible-credit-unions.md
slug: rateapi-dev
tags:
- Lending
- Deposits
- Credit Union
- Rate Data
website: https://rateapi.dev/
---
