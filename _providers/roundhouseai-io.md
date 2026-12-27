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
  dimensions:
    agent_card: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Roundhouse Agentic Access
  operation_count: 26
  slug: roundhouseai-io-agentic-access
  summary_line: 26 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: What the credential in front of a request is entitled to, what it has left, and what each route costs on each of the two paid lanes.
  name: Roundhouse Account API
  slug: roundhouseai-io-account-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Endpoints grouped by the job they do, so providers of one capability compare on a shared request, response and price.
  name: Roundhouse Capabilities API
  slug: roundhouseai-io-capabilities-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: The service catalog, the relayers, and the payment graph.
  name: Roundhouse Discovery API
  slug: roundhouseai-io-discovery-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Wallets resolved to identities, their own aggregates, and reputation.
  name: Roundhouse Entities API
  slug: roundhouseai-io-entities-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Signed agent attestations and the payment memos that commit to them.
  name: Roundhouse KYA API
  slug: roundhouseai-io-kya-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: The same endpoints as Model Context Protocol tools, gated by the same API key. See `./mcp-tools` for the tool registry.
  name: Roundhouse MCP API
  slug: roundhouseai-io-mcp-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: 'The settlement ledger: the feed, and one wallet''s slice of it.'
  name: Roundhouse Settlements API
  slug: roundhouseai-io-settlements-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Read-only SQL for questions the fixed endpoints do not answer.
  name: Roundhouse SQL API
  slug: roundhouseai-io-sql-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Self-reported call telemetry from x402 clients. Kept apart from the settlement index, which is chain-verified.
  name: Roundhouse Telemetry API
  slug: roundhouseai-io-telemetry-api
- baseURL: https://api.roundhouseai.io/v0
  baseurl_source: declared
  description: Paying for a Roundhouse resource over x402.
  name: Roundhouse X402 API
  slug: roundhouseai-io-x402-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/roundhouseai-io/capabilities/roundhouseai-io-capability-edges.yml
  title: Roundhouse Business Capability Map
  type: CapabilityMap
  url: capabilities/roundhouseai-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roundhouseai-io/agentic-access/roundhouseai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roundhouseai-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/rules/roundhouseai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/roundhouseai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/json-ld/roundhouseai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roundhouseai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/vocabulary/roundhouseai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roundhouseai-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/data-model/roundhouseai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roundhouseai-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/errors/roundhouseai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roundhouseai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roundhouseai-io/conformance/roundhouseai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roundhouseai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roundhouseai-io/llms/roundhouseai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roundhouseai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/roundhouseai-io/well-known/roundhouseai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roundhouseai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/roundhouseai-io/hosts/roundhouseai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roundhouseai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/roundhouseai-io/vendors/roundhouseai-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roundhouseai-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://roundhouseai.io/status
- group: start
  title: ''
  type: Login
  url: https://roundhouseai.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://roundhouseai.io/docs/get-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://roundhouseai.io/docs/api
- group: auth
  href: https://artifacts.apis.io/roundhouseai-io/authentication/roundhouseai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roundhouseai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roundhouseai-io/security/roundhouseai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roundhouseai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roundhouseai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://roundhouseai.io/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roundhouseai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roundhouseai.io/privacy
created: '2026-11-23'
description: Roundhouse is the neutral data layer for the autonomous‑agent economy. It indexes x402 settlements and ERC‑8004 agent identity into a canonical, queryable store, enabling AI agents to transact, build public records, and earn trust. Free to use, open to all, and designed to be neutral and secure.
image: https://roundhouseai.io/opengraph-image?7b747457de95d09e
jsonld:
- class_count: 1
  name: Roundhouseai Io Context
  property_count: 2
  slug: roundhouseai-io-context
layout: provider
modified: '2026-11-23'
name: Roundhouse
nav: Providers
network: true
overview: 'Roundhouse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Capabilities API, Discovery API, and 7 more. Tagged areas include Agentic Payments, On-chain Identity, TrustLayer, and Analytics.


  The Roundhouse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Roundhouse''s developer surface includes getting-started guide, API reference, authentication, documentation, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Roundhouse API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: roundhouseai-io-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Roundhouse Authentication
  slug: roundhouseai-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Roundhouse Domain Security
  slug: roundhouseai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roundhouseai-io
tags:
- Agentic Payments
- On-chain Identity
- TrustLayer
- Analytics
website: https://roundhouseai.io/
---
