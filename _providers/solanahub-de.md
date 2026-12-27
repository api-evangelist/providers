---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Scry Wallet Intelligence Agentic Access
  operation_count: 61
  slug: solanahub-de-agentic-access
  summary_line: 61 operations · 2 acting
api_count: 2
apis:
- baseURL: https://scry.solanahub.de
  baseurl_source: declared
  description: Free machine-readable discovery surfaces.
  name: Scry Wallet Intelligence Discovery API
  slug: solanahub-de-discovery-api
- baseURL: https://scry.solanahub.de
  baseurl_source: declared
  description: Free Planet Solana and Scry package catalog surfaces.
  name: Scry Wallet Intelligence Offers API
  slug: solanahub-de-offers-api
- baseURL: https://scry.solanahub.de
  baseurl_source: declared
  description: Paid x402 intelligence endpoints.
  name: Scry Wallet Intelligence X402 Paid API
  slug: solanahub-de-x402-paid-api
artifact_total: 13
common:
- group: auth
  title: ''
  type: Security
  url: https://solanahub.de/en/security/
- group: agent
  href: https://artifacts.apis.io/solanahub-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/solanahub-de/security/solanahub-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/solanahub-de-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/solanahub-de/agentic-access/solanahub-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solanahub-de-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/solanahub-de/plans/solanahub-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solanahub-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/rules/solanahub-de-rules.yml
  title: ''
  type: Spectral
  url: rules/solanahub-de-rules.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/json-ld/solanahub-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solanahub-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/solanahub-de/vocabulary/solanahub-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solanahub-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/data-model/solanahub-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solanahub-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/conventions/solanahub-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solanahub-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/solanahub-de/authentication/solanahub-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solanahub-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/lifecycle/solanahub-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solanahub-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/errors/solanahub-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solanahub-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solanahub-de/conformance/solanahub-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solanahub-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solanahub-de/llms/solanahub-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solanahub-de-llms.txt
- group: other
  href: https://artifacts.apis.io/solanahub-de/a2a/solanahub-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solanahub-de-a2a.yml
- group: build
  href: https://artifacts.apis.io/solanahub-de/mcp/solanahub-de-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/solanahub-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/solanahub-de/mcp/solanahub-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solanahub-de-mcp.yml
- group: auth
  href: https://artifacts.apis.io/solanahub-de/well-known/solanahub-de-scry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/solanahub-de-scry-security.txt
- group: agent
  href: https://artifacts.apis.io/solanahub-de/well-known/solanahub-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solanahub-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/solanahub-de/hosts/solanahub-de-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solanahub-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/solanahub-de/vendors/solanahub-de-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solanahub-de-vendors.yml
- group: build
  href: https://artifacts.apis.io/solanahub-de/packages/solanahub-de-packages.yml
  title: ''
  type: SDKs
  url: packages/solanahub-de-packages.yml
- group: build
  href: https://artifacts.apis.io/solanahub-de/packages/solanahub-de-packages.yml
  title: ''
  type: Packages
  url: packages/solanahub-de-packages.yml
- group: company
  title: ''
  type: Website
  url: https://solanahub.de/
- group: auth
  href: https://artifacts.apis.io/solanahub-de/security/solanahub-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solanahub-de-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://solanahub.de/en/scry/
- group: docs
  title: ''
  type: Documentation
  url: https://solanahub.de/en/scry/agent-discovery/
- group: docs
  title: ''
  type: APIReference
  url: https://solanahub.de/en/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://solanahub.de/en/api/
- group: company
  title: ''
  type: Newsroom
  url: https://solanahub.de/en/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solanahub.de/en/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://solanahub.de/en/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pfeilisolana
- group: other
  title: ''
  type: X
  url: https://x.com/solanahubde
created: '2026-12-23'
description: 'Scry Wallet Intelligence is a pay-per-request Solana wallet intelligence API run by SOLANA·HUB (solanahub.de, a German Solana news and knowledge site). Agents pay in USDC over the x402 protocol, with no API key or subscription, for neutral on-chain evidence: wallet quick-flags, PnL, funding lineage, bundler and private-routing checks, wallet forensics dossiers, pairwise wallet connection evidence, transfer tapes, Pump.fun cohort and launch dossiers, mint risk preflight and Solana priority-fee estimates. Every paid response carries provenance, coverage, confidence and freshness metadata and no trading verdicts; free discovery endpoints, an A2A agent card and a local MCP bridge (scry-mcp) are also published.'
image: https://scry.solanahub.de/x402/assets/scry-wallet-intelligence-512.png
jsonld:
- class_count: 40
  name: Solanahub De Context
  property_count: 117
  slug: solanahub-de-context
layout: provider
mcp_servers:
- description: MCP server; 3 tools listed.
  name: Scry MCP (scry-mcp)
  slug: scry-mcp-scry-mcp
modified: '2026-12-23'
name: Scry Wallet Intelligence
nav: Providers
network: true
overview: 'Scry Wallet Intelligence publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Offers API, and X402 Paid API. Tagged areas include Company, Solana, Blockchain, Cryptocurrency, and Wallet Intelligence.


  The Scry Wallet Intelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scry Wallet Intelligence''s developer surface includes authentication, documentation, API reference, pricing, and 31 more developer resources.'
plans:
- name: Scry Wallet Intelligence Plans Pricing
  plan_count: 19
  slug: solanahub-de-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Scry Wallet Intelligence Rate Limits
  slug: solanahub-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Scry Wallet Intelligence API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: solanahub-de-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 19.5
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.09
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 51.2
    discoverability: 83.3
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scry Wallet Intelligence Authentication
  slug: solanahub-de-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scry Wallet Intelligence Domain Security
  slug: solanahub-de-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Scry Wallet Intelligence Vulnerability Disclosure
  slug: solanahub-de-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: scry-wallet-intelligence
  slug: solanahub-de-scry-wallet-intelligence
  url: https://artifacts.apis.io/solanahub-de/skills/solanahub-de-scry-wallet-intelligence.md
slug: solanahub-de
tags:
- Company
- Solana
- Blockchain
- Cryptocurrency
- Wallet Intelligence
- Forensics
- x402
- Agents
- Payments
website: https://solanahub.de/
---
