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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public catalog feed and marketplace API for discovering and accessing AI services. Provides endpoints for listing services, retrieving service details, and accessing service URLs.
  name: Marketplace API
  slug: marketplace-api
- baseURL: https://public-facilitator.xdcai.tech
  baseurl_source: declared
  description: XDC AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: XDC AI API
  slug: xdcai-tech-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/xdcai-tech/capabilities/xdcai-tech-capability-edges.yml
  title: XDC AI Business Capability Map
  type: CapabilityMap
  url: capabilities/xdcai-tech-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/xdcai-tech/rules/xdcai-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/xdcai-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/xdcai-tech/json-ld/xdcai-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xdcai-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/xdcai-tech/vocabulary/xdcai-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xdcai-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xdcai-tech/data-model/xdcai-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xdcai-tech-data-model.yml
- group: build
  href: https://artifacts.apis.io/xdcai-tech/cli/xdcai-tech-cli.yml
  title: ''
  type: CLI
  url: cli/xdcai-tech-cli.yml
- group: design
  href: https://artifacts.apis.io/xdcai-tech/conformance/xdcai-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xdcai-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xdcai-tech/llms/xdcai-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xdcai-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/xdcai-tech/well-known/xdcai-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xdcai-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/xdcai-tech/hosts/xdcai-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xdcai-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/xdcai-tech/vendors/xdcai-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xdcai-tech-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xdcai.tech/quickstart
- group: auth
  href: https://artifacts.apis.io/xdcai-tech/security/xdcai-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xdcai-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xdcai.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xdcai.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://api.xdcai.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xdcai.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xdcai.tech/privacy
- group: operate
  title: ''
  type: Support
  url: https://xdcai.tech/support
coverage:
  checked: '2026-11-29'
  detail: Docs are rendered via Docusaurus with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 404
    url: https://docs.xdcai.tech/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: XDC AI provides payment rails for autonomous AI agents, enabling non-custodial smart wallets on the XDC network. Agents can pay for API calls in USDC with on-chain spending limits, gasless transactions, and built‑in compliance with EIP‑3009. The platform offers a marketplace for services, developer documentation, and integrations with popular AI models like Claude and ChatGPT.
image: https://xdcai.tech/opengraph-image?be278f15769c0e3a
json_schemas:
- name: GetApiCatalogResponse
  property_count: 9
  slug: xdcai-tech-get-api-catalog-response
- name: GetApiDataResponse
  property_count: 2
  slug: xdcai-tech-get-api-data-response
- name: GetX402RatesResponse
  property_count: 2
  slug: xdcai-tech-get-x402-rates-response
- name: GetX402ResourceResponse
  property_count: 16
  slug: xdcai-tech-get-x402-resource-response
jsonld:
- class_count: 4
  name: Xdcai Tech Context
  property_count: 14
  slug: xdcai-tech-context
layout: provider
modified: '2026-11-28'
name: XDC AI
nav: Providers
network: true
overview: 'XDC AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Payments, Blockchain, Autonomous Agents, and XDCNetwork.


  The XDC AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XDC AI''s developer surface includes CLI, getting-started guide, documentation, API reference, support, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: XDC AI API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: xdcai-tech-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XDC AI Domain Security
  slug: xdcai-tech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: xdcai-tech
tags:
- Artificial Intelligence
- Payments
- Blockchain
- Autonomous Agents
- XDCNetwork
website: https://xdcai.tech/
---
