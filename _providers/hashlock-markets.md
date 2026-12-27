---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Hashlock Markets Agentic Access
  operation_count: 37
  slug: hashlock-markets-agentic-access
  summary_line: 37 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Assets API from Hashlock Markets — 1 operation(s) for assets.
  name: Hashlock Markets Assets API
  slug: hashlock-markets-assets-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Keys API from Hashlock Markets — 2 operation(s) for keys.
  name: Hashlock Markets Keys API
  slug: hashlock-markets-keys-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Me API from Hashlock Markets — 1 operation(s) for me.
  name: Hashlock Markets Me API
  slug: hashlock-markets-me-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Rfqs API from Hashlock Markets — 6 operation(s) for rfqs.
  name: Hashlock Markets Rfqs API
  slug: hashlock-markets-rfqs-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Swaps API from Hashlock Markets — 9 operation(s) for swaps.
  name: Hashlock Markets Swaps API
  slug: hashlock-markets-swaps-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Threads API from Hashlock Markets — 4 operation(s) for threads.
  name: Hashlock Markets Threads API
  slug: hashlock-markets-threads-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Tx API from Hashlock Markets — 1 operation(s) for tx.
  name: Hashlock Markets Tx API
  slug: hashlock-markets-tx-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Wallets API from Hashlock Markets — 6 operation(s) for wallets.
  name: Hashlock Markets Wallets API
  slug: hashlock-markets-wallets-api
- baseURL: https://api.hashlock.markets
  baseurl_source: declared
  description: The Webhooks API from Hashlock Markets — 3 operation(s) for webhooks.
  name: Hashlock Markets Webhooks API
  slug: hashlock-markets-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Hashlock Markets Webhooks
  slug: hashlock-markets-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hashlock-markets/capabilities/hashlock-markets-capability-edges.yml
  title: Hashlock Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/hashlock-markets-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hashlock-markets/vendors/hashlock-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hashlock-markets-vendors.yml
- group: agent
  href: https://artifacts.apis.io/hashlock-markets/agentic-access/hashlock-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hashlock-markets-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hashlock-markets/rate-limits/hashlock-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hashlock-markets-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/rules/hashlock-markets-rules.yml
  title: ''
  type: Spectral
  url: rules/hashlock-markets-rules.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/json-ld/hashlock-markets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hashlock-markets-context.jsonld
- group: design
  href: https://artifacts.apis.io/hashlock-markets/vocabulary/hashlock-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hashlock-markets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hashlock-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/asyncapi/hashlock-markets-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hashlock-markets-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/data-model/hashlock-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hashlock-markets-data-model.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/conventions/hashlock-markets-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hashlock-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/conventions/hashlock-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashlock-markets-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://hashlock.markets/legal/terms
- group: auth
  href: https://artifacts.apis.io/hashlock-markets/authentication/hashlock-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashlock-markets-authentication.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/errors/hashlock-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hashlock-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hashlock-markets/conformance/hashlock-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashlock-markets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hashlock-markets/llms/hashlock-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashlock-markets-llms.txt
- group: other
  href: https://artifacts.apis.io/hashlock-markets/a2a/hashlock-markets-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hashlock-markets-a2a.yml
- group: auth
  href: https://artifacts.apis.io/hashlock-markets/well-known/hashlock-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hashlock-markets-security.txt
- group: agent
  href: https://artifacts.apis.io/hashlock-markets/well-known/hashlock-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hashlock-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/hashlock-markets/hosts/hashlock-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hashlock-markets-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hashlock.markets/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hashlock.markets/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hashlock.markets/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hashlock.markets/
- group: docs
  title: ''
  type: APIReference
  url: https://hashlock.markets/developers
- group: auth
  href: https://artifacts.apis.io/hashlock-markets/security/hashlock-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hashlock-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hashlock-markets/security/hashlock-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashlock-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hashlock.markets/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hashlock.markets/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hashlock.markets/.well-known/skills/index.json
created: '2026-11-10'
description: Hashlock Markets provides a non-custodial, peer-to-peer platform for atomic swaps across Bitcoin, Ethereum, Base, Robinhood Chain, TRON, and Solana. Users can request prices, trade directly, and retain full control of private keys, enabling secure cross-chain settlements without bridges or custodial intermediaries.
image: https://hashlock.markets/opengraph-image?v=2
json_schemas:
- name: Asset
  property_count: 11
  slug: hashlock-markets-asset
- name: CreateRfq
  property_count: 8
  slug: hashlock-markets-create-rfq
- name: SigningMaterial
  property_count: 24
  slug: hashlock-markets-signing-material
- name: Swap
  property_count: 39
  slug: hashlock-markets-swap
- name: Thread
  property_count: 14
  slug: hashlock-markets-thread
- name: Webhook
  property_count: 7
  slug: hashlock-markets-webhook
jsonld:
- class_count: 12
  name: Hashlock Markets Context
  property_count: 100
  slug: hashlock-markets-context
layout: provider
modified: '2026-11-10'
name: Hashlock Markets
nav: Providers
network: true
overview: 'Hashlock Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assets API, Keys API, Me API, and 6 more. Tagged areas include Finance, Cryptocurrency, Atomic Swap, Non-custodial, and Cross-Chain.


  The Hashlock Markets catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hashlock Markets'' developer surface includes authentication, getting-started guide, documentation, API reference, and 27 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 3
  name: Hashlock Markets Rate Limits
  slug: hashlock-markets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Hashlock Markets API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 3
  slug: hashlock-markets-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hashlock-markets/hashlock-markets-2026-12-08T214147.png
security:
- kind: authentication
  name: Hashlock Markets Authentication
  slug: hashlock-markets-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hashlock Markets Domain Security
  slug: hashlock-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hashlock Markets Vulnerability Disclosure
  slug: hashlock-markets-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: hashlock-markets-quote-rfq
  slug: hashlock-markets-quote-rfq
  url: https://artifacts.apis.io/hashlock-markets/skills/hashlock-markets-quote-rfq.md
slug: hashlock-markets
tags:
- Finance
- Cryptocurrency
- Atomic Swap
- Non-custodial
- Cross-Chain
website: https://hashlock.markets/
---
