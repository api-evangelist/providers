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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Wagyu Swap Agentic Access
  operation_count: 35
  slug: wagyu-xyz-agentic-access
  summary_line: 35 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Read redacted recent completed activity.
  name: Wagyu Swap Activity API
  slug: wagyu-xyz-activity-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Create and track XMR ⇄ HXMR bridge orders.
  name: Wagyu Swap Bridge API
  slug: wagyu-xyz-bridge-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: The Coinflip API from Wagyu Swap, for coinflip.
  name: Wagyu Swap Coinflip API
  slug: wagyu-xyz-coinflip-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Read client configuration a wallet build should not hardcode.
  name: Wagyu Swap Config API
  slug: wagyu-xyz-config-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Manage session-owned order actions and history.
  name: Wagyu Swap Orders API
  slug: wagyu-xyz-orders-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Read public Wagyu points balances and rankings.
  name: Wagyu Swap Points API
  slug: wagyu-xyz-points-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Read protocol activity statistics.
  name: Wagyu Swap Stats API
  slug: wagyu-xyz-stats-api
- baseURL: https://api.wagyu.xyz
  baseurl_source: declared
  description: Discover assets, obtain quotes, create swaps, and track their durable state.
  name: Wagyu Swap Swaps API
  slug: wagyu-xyz-swaps-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/wagyu-xyz/capabilities/wagyu-xyz-capability-edges.yml
  title: Wagyu Swap Business Capability Map
  type: CapabilityMap
  url: capabilities/wagyu-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wagyu-xyz/agentic-access/wagyu-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wagyu-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/rules/wagyu-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/wagyu-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/json-ld/wagyu-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wagyu-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/vocabulary/wagyu-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wagyu-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wagyu-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/data-model/wagyu-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wagyu-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wagyu-xyz/changelog/wagyu-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wagyu-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/conventions/wagyu-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wagyu-xyz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wagyu-xyz/authentication/wagyu-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wagyu-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/errors/wagyu-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wagyu-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wagyu-xyz/conformance/wagyu-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wagyu-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wagyu-xyz/llms/wagyu-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wagyu-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/wagyu-xyz/hosts/wagyu-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wagyu-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/wagyu-xyz/vendors/wagyu-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wagyu-xyz-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wagyu.xyz/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wagyu.xyz`
- group: auth
  href: https://artifacts.apis.io/wagyu-xyz/security/wagyu-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagyu-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wagyu.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wagyu.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wagyu.xyz/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wagyu.xyz/getting-started
- group: company
  title: ''
  type: Blog
  url: https://wagyu.xyz/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wagyu.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wagyu.xyz/compliance
created: '2026-11-28'
description: Wagyu Swap provides a decentralized platform for swapping Monero (XMR) and other cryptocurrencies privately. The service offers a bridge, coin flip games, and point-based rewards, with compliance checks that screen orders for sanctions and illicit funds before execution. Users can trade via the web interface or the app, access documentation, and read blog posts about Monero swaps and related topics.
image: https://wagyu.xyz/og-card-4.jpg
json_schemas:
- name: BridgeOrder
  property_count: 0
  slug: wagyu-xyz-bridge-order
- name: CoinflipOrder
  property_count: 51
  slug: wagyu-xyz-coinflip-order
- name: ProtocolStats
  property_count: 4
  slug: wagyu-xyz-protocol-stats
- name: SwapOrder
  property_count: 60
  slug: wagyu-xyz-swap-order
- name: SwapQuoteRequest
  property_count: 0
  slug: wagyu-xyz-swap-quote-request
- name: SwapTerms
  property_count: 6
  slug: wagyu-xyz-swap-terms
jsonld:
- class_count: 54
  name: Wagyu Xyz Context
  property_count: 219
  slug: wagyu-xyz-context
layout: provider
modified: '2026-11-28'
name: Wagyu Swap
nav: Providers
network: true
overview: 'Wagyu Swap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Bridge API, Coinflip API, and 5 more. Tagged areas include Finance, Cryptocurrency, Decentralized, Swap, and Privacy.


  The Wagyu Swap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wagyu Swap''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Wagyu Swap API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: wagyu-xyz-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.41
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wagyu Swap Authentication
  slug: wagyu-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wagyu Swap Domain Security
  slug: wagyu-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: wagyu-xyz-bridge-order
  slug: wagyu-xyz-bridge-order
  url: https://artifacts.apis.io/wagyu-xyz/skills/wagyu-xyz-bridge-order.md
- name: wagyu-xyz-place-and-cashout-coinflip
  slug: wagyu-xyz-place-and-cashout-coinflip
  url: https://artifacts.apis.io/wagyu-xyz/skills/wagyu-xyz-place-and-cashout-coinflip.md
- name: wagyu-xyz-submit-order-review
  slug: wagyu-xyz-submit-order-review
  url: https://artifacts.apis.io/wagyu-xyz/skills/wagyu-xyz-submit-order-review.md
- name: wagyu-xyz-swap-order
  slug: wagyu-xyz-swap-order
  url: https://artifacts.apis.io/wagyu-xyz/skills/wagyu-xyz-swap-order.md
slug: wagyu-xyz
tags:
- Finance
- Cryptocurrency
- Decentralized
- Swap
- Privacy
website: https://wagyu.xyz/
---
