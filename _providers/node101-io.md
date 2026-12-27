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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Managed RPC API providing HTTP and WebSocket access to 101+ blockchain networks.
  name: node101 RPC
  slug: node101-rpc
- description: node101 RPC API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: node101 RPC API
  slug: node101-io-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/node101-io/plans/node101-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/node101-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/node101-io/rules/node101-io-rules.yml
  title: ''
  type: Spectral
  url: rules/node101-io-rules.yml
- group: design
  href: https://artifacts.apis.io/node101-io/json-ld/node101-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/node101-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/node101-io/vocabulary/node101-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/node101-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/node101-io/data-model/node101-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/node101-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://node101.io/trust-center/en/security-policy-summary.pdf
- group: auth
  href: https://artifacts.apis.io/node101-io/authentication/node101-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/node101-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/node101-io/conformance/node101-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/node101-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/node101-io/llms/node101-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/node101-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/node101-io/well-known/node101-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/node101-io-security.txt
- group: agent
  href: https://artifacts.apis.io/node101-io/well-known/node101-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/node101-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/node101-io/hosts/node101-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/node101-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/node101-io/vendors/node101-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/node101-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://node101.io/en/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://node101.io/legal/en/terms-of-use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://node101.io/legal/en/privacy-notice.pdf
- group: start
  title: ''
  type: Login
  url: https://app.node101.io/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://node101.io/en/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/node101-io
- group: company
  title: ''
  type: Blog
  url: https://blog.node101.io/
- group: auth
  href: https://artifacts.apis.io/node101-io/security/node101-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/node101-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/node101-io/security/node101-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/node101-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://node101.io/en/rpc
- group: docs
  title: ''
  type: Documentation
  url: https://node101.io/en/rpc/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://node101.io/en/rpc/pricing
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://node101.io/openapi.json
  - status: 404
    url: https://node101.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: node101 RPC is a blockchain infrastructure company founded in 2022. It provides managed RPC API services giving developers HTTP and WebSocket access to over 101 blockchain networks, including Ethereum, Solana, Base, Arbitrum, Avalanche and Bitcoin. The platform supports validator services, product development, consulting, and enterprise solutions for decentralized applications, aiming to simplify blockchain integration for developers and enterprises alike.
image: https://node101.io/_astro/og-image._-yZHcQf.webp
json_schemas:
- name: GetCosmosBaseNodeV1Beta1StatusResponse
  property_count: 5
  slug: node101-io-get-cosmos-base-node-v1-beta1-status-response
- name: GetCosmosBaseTendermintV1Beta1AbciQueryResponse
  property_count: 6
  slug: node101-io-get-cosmos-base-tendermint-v1-beta1-abci-query-response
- name: GetCosmosGovV1ParamsTypeResponse
  property_count: 4
  slug: node101-io-get-cosmos-gov-v1-params-type-response
- name: GetCosmosTxV1Beta1TxsBlockHeightResponse
  property_count: 4
  slug: node101-io-get-cosmos-tx-v1-beta1-txs-block-height-response
- name: GetV2MainnetTransactionConfirmedIdResponse
  property_count: 5
  slug: node101-io-get-v2-mainnet-transaction-confirmed-id-response
- name: GetV2MainnetTransactionIdResponse
  property_count: 4
  slug: node101-io-get-v2-mainnet-transaction-id-response
jsonld:
- class_count: 120
  name: Node101 Io Context
  property_count: 90
  slug: node101-io-context
layout: provider
modified: '2026-12-23'
name: node101 RPC
nav: Providers
network: true
overview: 'node101 RPC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, RPC, Infrastructure, and Developer Tools.


  The node101 RPC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  node101 RPC''s developer surface includes authentication, engineering blog, documentation, pricing, and 21 more developer resources.'
plans:
- name: node101 RPC Plans Pricing
  plan_count: 16
  slug: node101-io-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: node101 RPC API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: node101-io-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: node101 RPC Authentication
  slug: node101-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: node101 RPC Domain Security
  slug: node101-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: node101 RPC Vulnerability Disclosure
  slug: node101-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: node101-io
tags:
- Company
- Blockchain
- RPC
- Infrastructure
- Developer Tools
- Ethereum
website: https://node101.io/en/rpc
---
