---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 7
  name: PredictAsiaX Agentic Access
  operation_count: 174
  slug: predictasiax-com-agentic-access
  summary_line: 174 operations · 62 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: App CRUD + client secrets
  name: PredictAsiaX Apps API
  slug: predictasiax-com-apps-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Fill-level attribution ledger
  name: PredictAsiaX Attribution API
  slug: predictasiax-com-attribution-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Public tamper-evident audit chain — Merkle head/root/batches/health/anchor endpoints
  name: PredictAsiaX Audit API
  slug: predictasiax-com-audit-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: The Auth API from PredictAsiaX — 6 operation(s) for auth.
  name: PredictAsiaX Auth API
  slug: predictasiax-com-auth-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Builder identity + revenue
  name: PredictAsiaX Builders API
  slug: predictasiax-com-builders-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Market Composer 3 lanes
  name: PredictAsiaX Composer API
  slug: predictasiax-com-composer-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Historical probability, movers, aggregates
  name: PredictAsiaX Data API
  slug: predictasiax-com-data-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Health + market catalog
  name: PredictAsiaX Discovery API
  slug: predictasiax-com-discovery-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: MM quotes + RFQ + incentive scoring
  name: PredictAsiaX Liquidity API
  slug: predictasiax-com-liquidity-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Built on PredictAsiaX listings + bounties
  name: PredictAsiaX Marketplace API
  slug: predictasiax-com-marketplace-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Resolution manifests + disputes
  name: PredictAsiaX Oracle API
  slug: predictasiax-com-oracle-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: The Orders API from PredictAsiaX — 7 operation(s) for orders.
  name: PredictAsiaX Orders API
  slug: predictasiax-com-orders-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Trader portfolio, positions, balance, order history
  name: PredictAsiaX Portfolio API
  slug: predictasiax-com-portfolio-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Self-service issuance of oracle api-keys — mint, list, and revoke. These endpoints return the resource directly and are not wrapped in the {data,meta} envelope.
  name: PredictAsiaX Provider Keys API
  slug: predictasiax-com-provider-keys-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: 7-actor PAF revenue ledger + payouts (acquisition_builder / execution_builder / operator / market_creator / mm_stipend_pool / lp / platform_net)
  name: PredictAsiaX Revenue API
  slug: predictasiax-com-revenue-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Self-serve sandbox key mint + Builder track applications. Sandbox is a tier on production API (tier=sandbox), not a separate host — keys minted here are sk_live_ prefixed with $10/order + $100/day har
  name: PredictAsiaX Sandbox API
  slug: predictasiax-com-sandbox-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: Subaccounts + on_behalf_of delegation
  name: PredictAsiaX Subaccounts API
  slug: predictasiax-com-subaccounts-api
- baseURL: https://api.predictasiax.com
  baseurl_source: declared
  description: HMAC-signed outbound event delivery
  name: PredictAsiaX Webhooks API
  slug: predictasiax-com-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Predictasiax Com Webhooks
  slug: predictasiax-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/predictasiax-com/capabilities/predictasiax-com-capability-edges.yml
  title: PredictAsiaX Business Capability Map
  type: CapabilityMap
  url: capabilities/predictasiax-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/predictasiax-com/agentic-access/predictasiax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/predictasiax-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/rules/predictasiax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/predictasiax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/json-ld/predictasiax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/predictasiax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/predictasiax-com/vocabulary/predictasiax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/predictasiax-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/predictasiax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/asyncapi/predictasiax-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/predictasiax-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/data-model/predictasiax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/predictasiax-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/conventions/predictasiax-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/predictasiax-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/conventions/predictasiax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/predictasiax-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.predictasiax.com/security
- group: auth
  href: https://artifacts.apis.io/predictasiax-com/authentication/predictasiax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predictasiax-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/predictasiax-com/lifecycle/predictasiax-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/predictasiax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/lifecycle/predictasiax-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/predictasiax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/errors/predictasiax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/predictasiax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/predictasiax-com/conformance/predictasiax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/predictasiax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/predictasiax-com/llms/predictasiax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predictasiax-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/predictasiax-com/well-known/predictasiax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/predictasiax-com-security.txt
- group: auth
  href: https://artifacts.apis.io/predictasiax-com/well-known/predictasiax-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/predictasiax-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/predictasiax-com/well-known/predictasiax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predictasiax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/predictasiax-com/hosts/predictasiax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/predictasiax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/predictasiax-com/vendors/predictasiax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/predictasiax-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/predictasiax-com/packages/predictasiax-com-packages.yml
  title: ''
  type: SDKs
  url: packages/predictasiax-com-packages.yml
- group: build
  href: https://artifacts.apis.io/predictasiax-com/packages/predictasiax-com-packages.yml
  title: ''
  type: Packages
  url: packages/predictasiax-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://predictasiax.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.predictasiax.com/changelog
- group: auth
  href: https://artifacts.apis.io/predictasiax-com/security/predictasiax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/predictasiax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/predictasiax-com/security/predictasiax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predictasiax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predictasiax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.predictasiax.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.predictasiax.com/openapi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.predictasiax.com/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://predictasiax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://predictasiax.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://predictasiax.com/developer
created: '2026-11-21'
description: PredictAsiaX operates Asia's first multi‑chain prediction market exchange, enabling users to create, trade, and combine markets on political, financial, technology, sports, crypto, and entertainment outcomes. The platform provides a marketplace, creator tools, and an API for participants to place bets on event results and earn rewards.
image: https://predictasiax.com/logo.png
json_schemas:
- name: BuilderTier
  property_count: 0
  slug: predictasiax-com-builder-tier
- name: MintedKey
  property_count: 5
  slug: predictasiax-com-minted-key
- name: OracleAttestation
  property_count: 20
  slug: predictasiax-com-oracle-attestation
- name: OracleProvider
  property_count: 12
  slug: predictasiax-com-oracle-provider
- name: OrderIntent
  property_count: 13
  slug: predictasiax-com-order-intent
- name: ProposeAttestationRequest
  property_count: 4
  slug: predictasiax-com-propose-attestation-request
jsonld:
- class_count: 22
  name: Predictasiax Com Context
  property_count: 67
  slug: predictasiax-com-context
layout: provider
modified: '2026-11-21'
name: PredictAsiaX
nav: Providers
network: true
overview: 'PredictAsiaX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Apps API, Attribution API, Audit API, and 15 more. Tagged areas include Prediction-Market, Multi-Chain, Trading, Cryptocurrency, and Finance.


  The PredictAsiaX catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PredictAsiaX''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, and 29 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PredictAsiaX API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: predictasiax-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 20.6
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PredictAsiaX Authentication
  slug: predictasiax-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PredictAsiaX Domain Security
  slug: predictasiax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PredictAsiaX Vulnerability Disclosure
  slug: predictasiax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: predictasiax-com-manage-provider-keys
  slug: predictasiax-com-manage-provider-keys
  url: https://artifacts.apis.io/predictasiax-com/skills/predictasiax-com-manage-provider-keys.md
- name: predictasiax-com-register-oracle-provider
  slug: predictasiax-com-register-oracle-provider
  url: https://artifacts.apis.io/predictasiax-com/skills/predictasiax-com-register-oracle-provider.md
slug: predictasiax-com
tags:
- Prediction-Market
- Multi-Chain
- Trading
- Cryptocurrency
- Finance
- Sports
- Technology
- Entertainment
website: https://predictasiax.com/
---
