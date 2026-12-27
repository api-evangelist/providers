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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Counterparty Check Agentic Access
  operation_count: 6
  slug: counterpartycheck-com-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  description: The Account API from Counterparty Check — 1 operation(s) for account.
  name: Counterparty Check Account API
  slug: counterpartycheck-com-account-api
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  description: The Check API from Counterparty Check — 1 operation(s) for check.
  name: Counterparty Check Check API
  slug: counterpartycheck-com-check-api
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  description: The Mcp API from Counterparty Check — 1 operation(s) for mcp.
  name: Counterparty Check MCP API
  slug: counterpartycheck-com-mcp-api
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from Counterparty Check — 1 operation(s) for pricing.
  name: Counterparty Check Pricing API
  slug: counterpartycheck-com-pricing-api
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  description: The Receipts API from Counterparty Check — 1 operation(s) for receipts.
  name: Counterparty Check Receipts API
  slug: counterpartycheck-com-receipts-api
- baseURL: https://counterpartycheck.com
  baseurl_source: declared
  description: The Screen API from Counterparty Check — 1 operation(s) for screen.
  name: Counterparty Check Screen API
  slug: counterpartycheck-com-screen-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/counterpartycheck-com/capabilities/counterpartycheck-com-capability-edges.yml
  title: Counterparty Check Business Capability Map
  type: CapabilityMap
  url: capabilities/counterpartycheck-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/counterpartycheck-com/agentic-access/counterpartycheck-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/counterpartycheck-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/counterpartycheck-com/rate-limits/counterpartycheck-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/counterpartycheck-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/counterpartycheck-com/plans/counterpartycheck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/counterpartycheck-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/rules/counterpartycheck-com-rules.yml
  title: ''
  type: Spectral
  url: rules/counterpartycheck-com-rules.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/json-ld/counterpartycheck-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/counterpartycheck-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/vocabulary/counterpartycheck-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/counterpartycheck-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/counterpartycheck-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/data-model/counterpartycheck-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/counterpartycheck-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/conventions/counterpartycheck-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/counterpartycheck-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/counterpartycheck-com/authentication/counterpartycheck-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/counterpartycheck-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/counterpartycheck-com/lifecycle/counterpartycheck-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/counterpartycheck-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/lifecycle/counterpartycheck-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/counterpartycheck-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/errors/counterpartycheck-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/counterpartycheck-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/counterpartycheck-com/conformance/counterpartycheck-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/counterpartycheck-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/counterpartycheck-com/overlays/counterpartycheck-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/counterpartycheck-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/counterpartycheck-com/llms/counterpartycheck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/counterpartycheck-com-llms.txt
- group: build
  href: https://artifacts.apis.io/counterpartycheck-com/mcp/counterpartycheck-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/counterpartycheck-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/counterpartycheck-com/mcp/counterpartycheck-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/counterpartycheck-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/counterpartycheck-com/well-known/counterpartycheck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/counterpartycheck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/counterpartycheck-com/hosts/counterpartycheck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/counterpartycheck-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/counterpartycheck-com/security/counterpartycheck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/counterpartycheck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://counterpartycheck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://counterpartycheck.com/docs
- group: docs
  title: ''
  type: Guides
  url: https://counterpartycheck.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://counterpartycheck.com/#pricing
- group: agent
  title: ''
  type: LLMsTxt
  url: https://counterpartycheck.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://counterpartycheck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://counterpartycheck.com/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://counterpartycheck.com/refunds
- group: operate
  title: ''
  type: Support
  url: mailto:chtwebllc@gmail.com
- group: commercial
  href: https://artifacts.apis.io/counterpartycheck-com/terms/counterpartycheck-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/counterpartycheck-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/counterpartycheck-com/privacy/counterpartycheck-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/counterpartycheck-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/counterpartycheck-com/eligibility/counterpartycheck-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/counterpartycheck-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/counterpartycheck-com/ai-preferences/counterpartycheck-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/counterpartycheck-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/counterpartycheck-com/data-license/counterpartycheck-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/counterpartycheck-com-data-license.yml
created: '2026-11-04'
description: 'Counterparty Check, operated by CHT Web, LLC, is a pre-payment counterparty risk API for AI agents: one call before money moves screens a payee against OFAC SDN and consolidated sanctions lists (including listed crypto wallets), detects lookalike vendor, executive and brand impersonation domains, checks domain age and email authentication, validates routing numbers, IBANs, SWIFT/BIC and wallet checksums, and flags invoice-fraud and bank-detail-change patterns. It returns a proceed, review or block verdict with reasons and a signed receipt, and is offered as a REST API (POST /v1/check, /v1/screen, /v1/receipts/verify) and a remote MCP server, paid per call via x402/MPP in USDC on Base or with a prepaid API key.'
json_schemas:
- name: CheckRequest
  property_count: 3
  slug: counterpartycheck-com-check-request
jsonld:
- class_count: 2
  name: Counterpartycheck Com Context
  property_count: 15
  slug: counterpartycheck-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at counterpartycheck.com requiring an API key; 4 tools listed.
  name: Counterparty Check MCP Server
  slug: counterparty-check
modified: '2026-11-04'
name: Counterparty Check
nav: Providers
network: true
overview: 'Counterparty Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Check API, MCP API, and 3 more. Tagged areas include Company, Payments, Fraud Prevention, Sanctions Screening, and Compliance.


  The Counterparty Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Counterparty Check''s developer surface includes authentication, documentation, pricing, support, and 32 more developer resources.'
plans:
- name: Counterparty Check Plans Pricing
  plan_count: 6
  slug: counterpartycheck-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Counterparty Check Rate Limits
  slug: counterpartycheck-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Counterparty Check API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: counterpartycheck-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.61
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.2
    catalog_earned_first_party: 20.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.7
    developer_ergonomics: 27.3
    discoverability: 71.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Counterparty Check Authentication
  slug: counterpartycheck-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Counterparty Check Domain Security
  slug: counterpartycheck-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: check-a-payee-before-paying
  slug: counterpartycheck-com-check-a-payee-before-paying
  url: https://artifacts.apis.io/counterpartycheck-com/skills/counterpartycheck-com-check-a-payee-before-paying.md
- name: screen-a-payee-for-sanctions
  slug: counterpartycheck-com-screen-a-payee-for-sanctions
  url: https://artifacts.apis.io/counterpartycheck-com/skills/counterpartycheck-com-screen-a-payee-for-sanctions.md
slug: counterpartycheck-com
tags:
- Company
- Payments
- Fraud Prevention
- Sanctions Screening
- Compliance
- AI Agents
- MCP
- x402
- Know Your Counterparty
website: https://counterpartycheck.com/
---
