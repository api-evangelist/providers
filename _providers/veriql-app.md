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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Veriql Agentic Access
  operation_count: 17
  slug: veriql-app-agentic-access
  summary_line: 17 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://veriql.app/api/v1
  baseurl_source: declared
  description: 'Read-only risk checks for agents and programs: wallet approval scans, token and launch safety, payee and USDT send checks, signature checks, deployer history, blocklist lookup, freeze watch and price '
  name: Veriql Risk API
  slug: veriql-risk-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/veriql-app/capabilities/veriql-app-capability-edges.yml
  title: Veriql Business Capability Map
  type: CapabilityMap
  url: capabilities/veriql-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veriql-app/agentic-access/veriql-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veriql-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/veriql-app/rate-limits/veriql-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veriql-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veriql-app/plans/veriql-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veriql-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veriql-app/rules/veriql-app-rules.yml
  title: ''
  type: Spectral
  url: rules/veriql-app-rules.yml
- group: design
  href: https://artifacts.apis.io/veriql-app/json-ld/veriql-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veriql-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/veriql-app/vocabulary/veriql-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veriql-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/veriql-app/data-model/veriql-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veriql-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/veriql-app/conventions/veriql-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veriql-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://veriql.app/terms
- group: design
  href: https://artifacts.apis.io/veriql-app/errors/veriql-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veriql-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veriql-app/conformance/veriql-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veriql-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veriql-app/llms/veriql-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veriql-app-llms.txt
- group: other
  href: https://artifacts.apis.io/veriql-app/a2a/veriql-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/veriql-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/veriql-app/mcp/veriql-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/veriql-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/veriql-app/mcp/veriql-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veriql-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/veriql-app/well-known/veriql-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veriql-app-security.txt
- group: agent
  href: https://artifacts.apis.io/veriql-app/well-known/veriql-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veriql-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/veriql-app/hosts/veriql-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veriql-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/veriql-app/vendors/veriql-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veriql-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/veriql-app/packages/veriql-app-packages.yml
  title: ''
  type: SDKs
  url: packages/veriql-app-packages.yml
- group: build
  href: https://artifacts.apis.io/veriql-app/packages/veriql-app-packages.yml
  title: ''
  type: Packages
  url: packages/veriql-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/veriql-app/authentication/veriql-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veriql-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veriql-app/security/veriql-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veriql-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veriql-app/security/veriql-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veriql-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veriql.app
- group: docs
  title: ''
  type: Documentation
  url: https://veriql.app/api
- group: start
  title: ''
  type: GettingStarted
  url: https://veriql.app/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://veriql.app/learn
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veriql.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veriql.app/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://veriql.app/api#pricing
created: '2026-11-27'
description: Veriql is a read-only, non-custodial USDT and wallet security service. Its Risk API lets programs and AI agents check a payee, token, token launch, deployer, wallet approvals, signature or USDT transfer before paying or signing, reading Tether and Circle freeze state from the issuers' contracts and sanctions and drainer lists, payable with prepaid keys or per call over x402.
image: https://veriql.app/og.png
json_schemas:
- name: Envelope
  property_count: 5
  slug: veriql-app-envelope
jsonld:
- class_count: 3
  name: Veriql App Context
  property_count: 11
  slug: veriql-app-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 11 tools listed.
  name: Veriql MCP server
  slug: veriql-mcp-server
modified: '2026-11-27'
name: Veriql
nav: Providers
network: true
overview: 'Veriql publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Risk API. Tagged areas include Company, Cryptocurrency, Security, Risk Scoring, and Stablecoins.


  The Veriql catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veriql''s developer surface includes authentication, documentation, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Veriql Plans Pricing
  plan_count: 6
  slug: veriql-app-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Veriql Rate Limits
  slug: veriql-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Veriql API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: veriql-app-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 39.5
    discoverability: 81.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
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
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veriql Authentication
  slug: veriql-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Veriql Domain Security
  slug: veriql-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Veriql Vulnerability Disclosure
  slug: veriql-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: veriql-app
tags:
- Company
- Cryptocurrency
- Security
- Risk Scoring
- Stablecoins
- x402
- Wallets
website: https://veriql.app
---
