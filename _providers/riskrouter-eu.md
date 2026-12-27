---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: false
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
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: RiskRouter Agentic Access
  operation_count: 22
  slug: riskrouter-eu-agentic-access
  summary_line: 22 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.riskrouter.eu
  baseurl_source: declared
  description: 'v2: digest-only evidence of any regulated decision, in an RFC 6962 Merkle tree.'
  name: RiskRouter Evidence API
  slug: riskrouter-eu-evidence-api
- baseURL: https://api.riskrouter.eu
  baseurl_source: declared
  description: The Keys API from RiskRouter — 1 operation(s) for keys.
  name: RiskRouter Keys API
  slug: riskrouter-eu-keys-api
- baseURL: https://api.riskrouter.eu
  baseurl_source: declared
  description: The append-only audit ledger and the material to verify it without trusting us.
  name: RiskRouter Ledger API
  slug: riskrouter-eu-ledger-api
- baseURL: https://api.riskrouter.eu
  baseurl_source: declared
  description: The Pricing API from RiskRouter — 2 operation(s) for pricing.
  name: RiskRouter Pricing API
  slug: riskrouter-eu-pricing-api
- baseURL: https://api.riskrouter.eu
  baseurl_source: declared
  description: The Service API from RiskRouter — 4 operation(s) for service.
  name: RiskRouter Service API
  slug: riskrouter-eu-service-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/riskrouter-eu/agentic-access/riskrouter-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riskrouter-eu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/riskrouter-eu/plans/riskrouter-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riskrouter-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/rules/riskrouter-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/riskrouter-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/json-ld/riskrouter-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riskrouter-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/vocabulary/riskrouter-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riskrouter-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/riskrouter-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/data-model/riskrouter-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riskrouter-eu-data-model.yml
- group: operate
  href: https://artifacts.apis.io/riskrouter-eu/changelog/riskrouter-eu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riskrouter-eu-changelog.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/conventions/riskrouter-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/riskrouter-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/conventions/riskrouter-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riskrouter-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/errors/riskrouter-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riskrouter-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riskrouter-eu/conformance/riskrouter-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riskrouter-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riskrouter-eu/llms/riskrouter-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskrouter-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/riskrouter-eu/mcp/riskrouter-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/riskrouter-eu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/riskrouter-eu/well-known/riskrouter-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskrouter-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/riskrouter-eu/well-known/riskrouter-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskrouter-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskrouter-eu/hosts/riskrouter-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskrouter-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/riskrouter-eu/vendors/riskrouter-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskrouter-eu-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://riskrouter.eu/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskrouter.eu/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://riskrouter.eu/status
- group: auth
  title: ''
  type: Security
  url: https://riskrouter.eu/security
- group: start
  title: ''
  type: Sandbox
  url: https://riskrouter.eu/console
- group: operate
  title: ''
  type: Roadmap
  url: https://riskrouter.eu/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskrouter.eu/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://riskrouter.eu/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://riskrouter.eu/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.riskrouter.eu</code
- group: docs
  title: ''
  type: APIReference
  url: https://riskrouter.eu/docs
- group: auth
  href: https://artifacts.apis.io/riskrouter-eu/authentication/riskrouter-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riskrouter-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/riskrouter-eu/security/riskrouter-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riskrouter-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riskrouter-eu/security/riskrouter-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskrouter-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskrouter.eu/
created: '2026-11-23'
description: RiskRouter provides tamper‑evident, cryptographically signed logs for decisions in finance, AI, security, and compliance contexts. It offers a free sandbox key, live evidence logs, and a validation build that records who decided what, when, and whether the record was altered. The platform supports various industries, from insurers to software vendors, and includes documentation, pricing examples, and a trust framework. Users can seal files in minutes without contracts, and the service integrates with Bitcoin timestamps for immutable proof.
image: https://riskrouter.eu/og/index.png
json_schemas:
- name: Attestation
  property_count: 5
  slug: riskrouter-eu-attestation
- name: EvidenceEntry
  property_count: 10
  slug: riskrouter-eu-evidence-entry
- name: LedgerExport
  property_count: 6
  slug: riskrouter-eu-ledger-export
- name: QuoteResponse
  property_count: 7
  slug: riskrouter-eu-quote-response
- name: SandboxKey
  property_count: 9
  slug: riskrouter-eu-sandbox-key
- name: SignerKeyRegistration
  property_count: 8
  slug: riskrouter-eu-signer-key-registration
jsonld:
- class_count: 14
  name: Riskrouter Eu Context
  property_count: 57
  slug: riskrouter-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.riskrouter.eu.
  name: RiskRouter MCP Server
  slug: riskrouter-eu-mcp-yml
modified: '2026-11-23'
name: RiskRouter
nav: Providers
network: true
overview: 'RiskRouter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Evidence API, Keys API, Ledger API, and 2 more. Tagged areas include Company, Tamper-evident, Compliance, Finance, and Artificial Intelligence.


  The RiskRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RiskRouter''s developer surface includes changelog, sandbox, API reference, authentication, and 29 more developer resources.'
plans:
- name: RiskRouter Plans Pricing
  plan_count: 1
  slug: riskrouter-eu-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: RiskRouter API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: riskrouter-eu-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 36.5
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RiskRouter Authentication
  slug: riskrouter-eu-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: RiskRouter Domain Security
  slug: riskrouter-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RiskRouter Vulnerability Disclosure
  slug: riskrouter-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: riskrouter-eu-main
  slug: riskrouter-eu-main
  url: https://artifacts.apis.io/riskrouter-eu/skills/riskrouter-eu-main.md
slug: riskrouter-eu
tags:
- Company
- Tamper-evident
- Compliance
- Finance
- Artificial Intelligence
website: https://riskrouter.eu/
---
