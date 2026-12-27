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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Foresee Insurance Services, LLC Agentic Access
  operation_count: 5
  slug: go-foresee-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://mcp.go-foresee.com
  baseurl_source: declared
  description: Confirm on the carrier's own site (live_carrier_quotes, agents host)
  name: Foresee Insurance Services, LLC Confirm API
  slug: go-foresee-com-confirm-api
- baseURL: https://mcp.go-foresee.com
  baseurl_source: declared
  description: Instant estimates (quote_insurance)
  name: Foresee Insurance Services, LLC Estimate API
  slug: go-foresee-com-estimate-api
- baseURL: https://mcp.go-foresee.com
  baseurl_source: declared
  description: Model Context Protocol transport
  name: Foresee Insurance Services, LLC MCP API
  slug: go-foresee-com-mcp-api
- baseURL: https://mcp.go-foresee.com
  baseurl_source: declared
  description: Liveness and status
  name: Foresee Insurance Services, LLC Ops API
  slug: go-foresee-com-ops-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/go-foresee-com/capabilities/go-foresee-com-capability-edges.yml
  title: Foresee Insurance Services, LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/go-foresee-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/go-foresee-com/agentic-access/go-foresee-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/go-foresee-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/go-foresee-com/rules/go-foresee-com-rules.yml
  title: ''
  type: Spectral
  url: rules/go-foresee-com-rules.yml
- group: design
  href: https://artifacts.apis.io/go-foresee-com/json-ld/go-foresee-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/go-foresee-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/go-foresee-com/vocabulary/go-foresee-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/go-foresee-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/go-foresee-com/data-model/go-foresee-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/go-foresee-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/go-foresee-com/errors/go-foresee-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/go-foresee-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/go-foresee-com/conformance/go-foresee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/go-foresee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/go-foresee-com/llms/go-foresee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/go-foresee-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/go-foresee-com/well-known/go-foresee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/go-foresee-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/go-foresee-com/hosts/go-foresee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/go-foresee-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go-foresee.com/terms
- group: operate
  title: ''
  type: Support
  url: https://go-foresee.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://go-foresee.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go-foresee.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://go-foresee.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://go-foresee.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/go-foresee-com/security/go-foresee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go-foresee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://go-foresee.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://go-foresee.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Foresee Insurance Services, LLC provides personal-lines insurance quote estimates for AI agents across all U.S. states, with live auto insurance quoting in California. The platform offers instant MCP quoting without an API key, enabling AI assistants to compare home and auto insurance from every carrier.
image: https://go-foresee.com/apple-touch-icon.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: go-foresee-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: go-foresee-com-json-rpc-response
- name: LiveQuoteArgs
  property_count: 5
  slug: go-foresee-com-live-quote-args
- name: QuoteInsuranceArgs
  property_count: 4
  slug: go-foresee-com-quote-insurance-args
jsonld:
- class_count: 9
  name: Go Foresee Com Context
  property_count: 46
  slug: go-foresee-com-context
layout: provider
modified: '2026-11-10'
name: Foresee Insurance Services, LLC
nav: Providers
network: true
overview: 'Foresee Insurance Services, LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Confirm API, Estimate API, MCP API, and 1 more. Tagged areas include Insurance, Artificial Intelligence, Personal Finance, Quote Engine, and Company.


  The Foresee Insurance Services, LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foresee Insurance Services, LLC''s developer surface includes support, documentation, API reference, and 17 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Foresee Insurance Services, LLC API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: go-foresee-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 27.2
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/go-foresee-com/go-foresee-com-2026-12-08T212617.png
security:
- kind: domain-security
  name: Foresee Insurance Services, LLC Domain Security
  slug: go-foresee-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: go-foresee-com
tags:
- Insurance
- Artificial Intelligence
- Personal Finance
- Quote Engine
- Company
website: https://go-foresee.com/
---
