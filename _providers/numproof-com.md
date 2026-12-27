---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NumProof provides deterministic verification of numeric and financial claims via its MCP endpoint and OpenAPI spec.
  name: NumProof API
  slug: numproof-api
- baseURL: https://numproof.com
  baseurl_source: declared
  description: 'Deterministic verification of numeric & financial claims for AI agents and spreadsheets — VERIFY/REFUTE/ABSTAIN with provenance and signed, offline-re-checkable receipts. Audits, covenant checks, and '
  name: NumProof Api API
  slug: numproof-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/numproof-com/rules/numproof-com-rules.yml
  title: ''
  type: Spectral
  url: rules/numproof-com-rules.yml
- group: design
  href: https://artifacts.apis.io/numproof-com/json-ld/numproof-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numproof-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/numproof-com/vocabulary/numproof-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numproof-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/numproof-com/plans/numproof-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numproof-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/numproof-com/data-model/numproof-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numproof-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/numproof-com/authentication/numproof-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numproof-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/numproof-com/errors/numproof-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numproof-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numproof-com/conformance/numproof-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numproof-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numproof-com/mcp/numproof-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/numproof-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/numproof-com/well-known/numproof-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/numproof-com-security.txt
- group: agent
  href: https://artifacts.apis.io/numproof-com/well-known/numproof-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numproof-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/numproof-com/hosts/numproof-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numproof-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numproof.com/terms
- group: auth
  title: ''
  type: Security
  url: https://numproof.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numproof.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://numproof.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://numproof.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://numproof.com/docs
- group: auth
  href: https://artifacts.apis.io/numproof-com/security/numproof-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/numproof-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/numproof-com/security/numproof-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numproof-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numproof.com/
created: '2026-11-19'
description: NumProof provides deterministic verification of numeric and financial claims made by AI systems. It offers an API that can verify or refute statements with cell‑level provenance and signed receipts, enabling zero‑trust audits for finance workflows. The service includes tools for single claim verification, batch processing, audit bundles, and covenant rule evaluation, all accessible via a simple MCP endpoint without requiring an API key for basic demos.
json_schemas:
- name: Rows
  property_count: 0
  slug: numproof-com-rows
- name: VerifyResult
  property_count: 14
  slug: numproof-com-verify-result
jsonld:
- class_count: 2
  name: Numproof Com Context
  property_count: 15
  slug: numproof-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at numproof.com.
  name: NumProof MCP Server
  slug: numproof-com-mcp-yml
modified: '2026-11-19'
name: NumProof
nav: Providers
network: true
overview: 'NumProof publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Artificial Intelligence, Finance, Verification, and Zero Trust.


  The NumProof catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NumProof''s developer surface includes authentication, pricing, engineering blog, API reference, and 17 more developer resources.'
plans:
- name: NumProof Plans Pricing
  plan_count: 5
  slug: numproof-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: NumProof API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: numproof-com-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 55.3
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 41.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NumProof Authentication
  slug: numproof-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NumProof Domain Security
  slug: numproof-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NumProof Vulnerability Disclosure
  slug: numproof-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: numproof-com
tags:
- Artificial Intelligence
- Finance
- Verification
- Zero Trust
website: https://numproof.com/
---
