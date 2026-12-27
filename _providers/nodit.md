---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://web3.nodit.io
  baseurl_source: declared
  description: Nodit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Nodit API
  slug: nodit-api
artifact_total: 14
asyncapis:
- description: ''
  name: Nodit Webhooks
  slug: nodit-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/nodit/rate-limits/nodit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodit/plans/nodit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodit/rules/nodit-rules.yml
  title: ''
  type: Spectral
  url: rules/nodit-rules.yml
- group: design
  href: https://artifacts.apis.io/nodit/json-ld/nodit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nodit-context.jsonld
- group: design
  href: https://artifacts.apis.io/nodit/vocabulary/nodit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nodit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nodit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nodit/asyncapi/nodit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nodit-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nodit/data-model/nodit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nodit-data-model.yml
- group: build
  href: https://artifacts.apis.io/nodit/cli/nodit-cli.yml
  title: ''
  type: CLI
  url: cli/nodit-cli.yml
- group: design
  href: https://artifacts.apis.io/nodit/conventions/nodit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodit-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nodit/authentication/nodit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodit-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nodit.io
- group: design
  href: https://artifacts.apis.io/nodit/lifecycle/nodit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nodit/conformance/nodit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nodit/llms/nodit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodit-llms.txt
- group: other
  href: https://artifacts.apis.io/nodit/hosts/nodit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nodit-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodit/vendors/nodit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nodit-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.nodit.io/products/webhook
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nodit.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nodit.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.nodit.io/guides/quickstart-for-enterprise
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nodit.io/
- group: auth
  href: https://artifacts.apis.io/nodit/security/nodit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nodit.io/
coverage:
  checked: '2026-12-16'
  detail: Developer portal pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known endpoints.
  evidence:
  - status: 401
    url: https://api.nodit.io/openapi.json
  - status: 401
    url: https://api.nodit.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Nodit provides on‑chain infrastructure, data services, and AI tooling for institutional digital‑asset operations. It supports over 70 blockchain networks, offering node infrastructure, wallet solutions, and data APIs. The platform is SOC 2 Type I & II certified, emphasizing security and compliance for financial institutions.
json_schemas:
- name: PostChainNetworkBlockchainGetgaspriceResponse
  property_count: 5
  slug: nodit-post-chain-network-blockchain-getgasprice-response
- name: PostChainNetworkBlockchainIscontractRequest
  property_count: 1
  slug: nodit-post-chain-network-blockchain-iscontract-request
- name: PostChainNetworkBlockchainIsmintaddressRequest
  property_count: 1
  slug: nodit-post-chain-network-blockchain-ismintaddress-request
- name: PostChainNetworkBlockchainSearcheventsRequest
  property_count: 34
  slug: nodit-post-chain-network-blockchain-searchevents-request
- name: PostChainNetworkStatsGetaccountstatsResponse
  property_count: 7
  slug: nodit-post-chain-network-stats-getaccountstats-response
- name: PostV1ChainNetworkBlockchainSearcheventsRequest
  property_count: 5
  slug: nodit-post-v1-chain-network-blockchain-searchevents-request
jsonld:
- class_count: 12
  name: Nodit Context
  property_count: 12
  slug: nodit-context
layout: provider
modified: '2026-12-15'
name: Nodit
nav: Providers
network: true
overview: 'Nodit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Infrastructure, Data, Artificial Intelligence, and Institutional.


  The Nodit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nodit''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Nodit Plans Pricing
  plan_count: 9
  slug: nodit-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Nodit Rate Limits
  slug: nodit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Nodit API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: nodit-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 41.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 50.5
    discoverability: 69.6
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nodit Authentication
  slug: nodit-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nodit Domain Security
  slug: nodit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nodit
tags:
- Blockchain
- Infrastructure
- Data
- Artificial Intelligence
- Institutional
website: https://www.nodit.io/
---
