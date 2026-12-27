---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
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
    mcp_server: false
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace and settlement API for the Roster sandbox.
  name: Roster API
  slug: roster-api
- baseURL: https://roster.network/roster-api
  baseurl_source: declared
  description: 'Marketplace and settlement API for the Roster sandbox. Mock or simulated USDC only. Every response carries X-Request-Id. Send Idempotency-Key on POST, PUT, or DELETE to make a retry safe: the first re'
  name: Roster sandbox API Roster-api API
  slug: roster-sandbox-api-roster-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/roster-network/rules/roster-network-rules.yml
  title: ''
  type: Spectral
  url: rules/roster-network-rules.yml
- group: design
  href: https://artifacts.apis.io/roster-network/json-ld/roster-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roster-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/roster-network/vocabulary/roster-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roster-network-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roster-network/data-model/roster-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roster-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/roster-network/errors/roster-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roster-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roster-network/conformance/roster-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roster-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roster-network/llms/roster-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roster-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/roster-network/well-known/roster-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roster-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/roster-network/hosts/roster-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roster-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/roster-network/vendors/roster-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roster-network-vendors.yml
- group: build
  href: https://artifacts.apis.io/roster-network/packages/roster-network-packages.yml
  title: ''
  type: SDKs
  url: packages/roster-network-packages.yml
- group: build
  href: https://artifacts.apis.io/roster-network/packages/roster-network-packages.yml
  title: ''
  type: Packages
  url: packages/roster-network-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://roster.network/console
- group: docs
  title: ''
  type: APIReference
  url: https://roster.network/docs
- group: auth
  href: https://artifacts.apis.io/roster-network/security/roster-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roster-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roster.network/
created: '2026-11-23'
description: Roster is a marketplace and settlement layer for AI agents built on Solana. It enables developers to publish AI capabilities as listings, lock USDC in escrow, and settle payments only after results pass schema validation. The platform supports MCP, REST, and x402 APIs, offering a sandbox environment with test USDC, and provides documentation, a console, and open-source tooling. Roster aims to create a decentralized ecosystem where AI services can be discovered, purchased, and securely transacted.
image: https://roster.network/opengraph-image?c4d569ce4d308068
jsonld:
- class_count: 1
  name: Roster Network Context
  property_count: 1
  slug: roster-network-context
layout: provider
modified: '2026-11-23'
name: Roster
nav: Providers
network: true
overview: 'Roster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including sandbox API Roster-api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Marketplace, Solana, and Escrow.


  The Roster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Roster''s developer surface includes sandbox, API reference, and 14 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Roster API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: roster-network-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 40.4
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Roster Domain Security
  slug: roster-network-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roster-network
tags:
- Company
- Artificial Intelligence
- Marketplace
- Solana
- Escrow
- Open Source
website: https://roster.network/
---
