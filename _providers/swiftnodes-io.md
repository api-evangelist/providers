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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fast multi-chain blockchain RPC endpoints.
  name: SwiftNodes RPC API
  slug: swiftnodes-rpc-api
- baseURL: https://rpc.swiftnodes.io
  baseurl_source: declared
  description: 'SwiftNodes API as documented publicly: 23 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SwiftNodes API
  slug: swiftnodes-io-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/swiftnodes-io/capabilities/swiftnodes-io-capability-edges.yml
  title: SwiftNodes Business Capability Map
  type: CapabilityMap
  url: capabilities/swiftnodes-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/swiftnodes-io/rate-limits/swiftnodes-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swiftnodes-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swiftnodes-io/plans/swiftnodes-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiftnodes-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swiftnodes-io/rules/swiftnodes-io-rules.yml
  title: ''
  type: Spectral
  url: rules/swiftnodes-io-rules.yml
- group: design
  href: https://artifacts.apis.io/swiftnodes-io/json-ld/swiftnodes-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swiftnodes-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/swiftnodes-io/vocabulary/swiftnodes-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swiftnodes-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swiftnodes-io/data-model/swiftnodes-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swiftnodes-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/swiftnodes-io/cli/swiftnodes-io-cli.yml
  title: ''
  type: CLI
  url: cli/swiftnodes-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/swiftnodes-io/authentication/swiftnodes-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swiftnodes-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/swiftnodes-io/conformance/swiftnodes-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiftnodes-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swiftnodes-io/llms/swiftnodes-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftnodes-io-llms.txt
- group: other
  href: https://artifacts.apis.io/swiftnodes-io/hosts/swiftnodes-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiftnodes-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiftnodes-io/vendors/swiftnodes-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiftnodes-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swiftnodes.io/docs/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://swiftnodes.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftnodes.io/docs/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swiftnodes
- group: auth
  href: https://artifacts.apis.io/swiftnodes-io/security/swiftnodes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftnodes-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiftnodes.io/
- group: docs
  title: ''
  type: Documentation
  url: https://swiftnodes.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://swiftnodes.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://swiftnodes.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://swiftnodes.io/contact?topic=support
- group: company
  title: ''
  type: Blog
  url: https://swiftnodes.io/blog
coverage:
  checked: '2026-11-25'
  detail: API reference page lists RPC endpoints but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://swiftnodes.io/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SwiftNodes provides fast, multi-chain blockchain RPC endpoints with a unified API key covering 143 networks. It offers flat‑rate monthly pricing, no per‑request fees, and supports HTTP and WebSocket connections. Users can sign up instantly via Google, GitHub, email or crypto wallet, and a demo key is available for testing. The service includes rate‑limit burst credit, archive node access on paid plans, and comprehensive documentation for getting started, supported chains, and pricing.
image: https://swiftnodes.io/opengraph-image?09ceb5f0b8b6862f
json_schemas:
- name: PostApiAuthEmailStartResponse
  property_count: 2
  slug: swiftnodes-io-post-api-auth-email-start-response
- name: PostApiAuthEmailVerifyRequest
  property_count: 2
  slug: swiftnodes-io-post-api-auth-email-verify-request
- name: PostApiAuthLinkWalletRequest
  property_count: 2
  slug: swiftnodes-io-post-api-auth-link-wallet-request
- name: PostApiAuthVerifyRequest
  property_count: 2
  slug: swiftnodes-io-post-api-auth-verify-request
- name: PostRpcChainRequest
  property_count: 4
  slug: swiftnodes-io-post-rpc-chain-request
- name: PostRpcChainResponse
  property_count: 4
  slug: swiftnodes-io-post-rpc-chain-response
jsonld:
- class_count: 14
  name: Swiftnodes Io Context
  property_count: 12
  slug: swiftnodes-io-context
layout: provider
modified: '2026-11-25'
name: SwiftNodes
nav: Providers
network: true
overview: 'SwiftNodes is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, RPC, Multi-Chain, and Cloud.


  The SwiftNodes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SwiftNodes'' developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
plans:
- name: SwiftNodes Plans Pricing
  plan_count: 6
  slug: swiftnodes-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: SwiftNodes Rate Limits
  slug: swiftnodes-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SwiftNodes API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 2
  slug: swiftnodes-io-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 40.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SwiftNodes Authentication
  slug: swiftnodes-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SwiftNodes Domain Security
  slug: swiftnodes-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftnodes-io
tags:
- Blockchain
- RPC
- Multi-Chain
- Cloud
website: https://swiftnodes.io/
---
