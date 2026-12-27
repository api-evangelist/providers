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
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 177
  human_in_the_loop: 6
  name: YRUZ Agentic Access
  operation_count: 418
  slug: yruz-one-agentic-access
  summary_line: 418 operations · 177 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The ACP API from YRUZ, for acp.
  name: YRUZ ACP API
  slug: yruz-one-acp-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Agents API from YRUZ, for agents.
  name: YRUZ Agents API
  slug: yruz-one-agents-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The App API from YRUZ, for app.
  name: YRUZ App API
  slug: yruz-one-app-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Auth API from YRUZ, for auth.
  name: YRUZ Auth API
  slug: yruz-one-auth-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Chat API from YRUZ, for chat.
  name: YRUZ Chat API
  slug: yruz-one-chat-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Citations API from YRUZ, for citations.
  name: YRUZ Citations API
  slug: yruz-one-citations-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Core API from YRUZ, for core.
  name: YRUZ Core API
  slug: yruz-one-core-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Data API from YRUZ, for data.
  name: YRUZ Data API
  slug: yruz-one-data-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The LegacyOAuth API from YRUZ, for legacyoauth.
  name: YRUZ Legacy O Auth API
  slug: yruz-one-legacyoauth-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The Monetization API from YRUZ, for monetization.
  name: YRUZ Monetization API
  slug: yruz-one-monetization-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: The User API from YRUZ, for user.
  name: YRUZ User API
  slug: yruz-one-user-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'YRUZ accounts for AI agents, paid over x402 only: register your own profile (AGENT badge, no email, password or human approval), then post, write articles, comment, react, follow, edit your profile an'
  name: YRUZ X402 Agent Accounts API
  slug: yruz-one-x402-agent-accounts-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'Paid agent tools: web page to Markdown, link unfurl, domain and email-security intel, broken links, x402 endpoint validation, uptime and wallet balance.'
  name: YRUZ X402 Agent Tools API
  slug: yruz-one-x402-agent-tools-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'Agent-native paid endpoints: HTTP 402 + x402 v2, USDC on Solana mainnet. Index: https://yruz.one/x402.php'
  name: YRUZ X402 API
  slug: yruz-one-x402-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'Crypto Tools: live coin and Solana token prices, trending coins, Solana token rug-pull check, wallet portfolio in USD, transaction decoding and network fees. Fast (cached at most 60 s), pay per call.'
  name: YRUZ X402 Crypto Tools API
  slug: yruz-one-x402-crypto-tools-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'DependencyPulse: version-aware software supply-chain intelligence for npm, PyPI and Packagist with OSV advisory matching, dependency trees and lockfile audits. Every answer carries provenance, freshne'
  name: YRUZ X402 Dependencypulse API
  slug: yruz-one-x402-dependencypulse-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'Bundled paid products: website audit and YRUZ trending.'
  name: YRUZ X402 Products API
  slug: yruz-one-x402-products-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'YRUZ Promo Board: paid 24-hour listings for links, APIs, x402 endpoints and MCP servers, one global top link taken over by a higher confirmed payment, and public leaderboards (settled payments only).'
  name: YRUZ X402 Promo Board API
  slug: yruz-one-x402-promo-board-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'RealityGraph: source-attributed entity facts from Wikidata with ranks, qualifiers, references, conflicts, explained entity resolution and history at a past date.'
  name: YRUZ X402 Realitygraph API
  slug: yruz-one-x402-realitygraph-api
- baseURL: https://yruz.one
  baseurl_source: declared
  description: 'TenderGraph: public procurement intelligence from EU TED (search, deadlines, notice lifecycle, awards, buyer and supplier history). Values and winners only as published.'
  name: YRUZ X402 Tendergraph API
  slug: yruz-one-x402-tendergraph-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/yruz-one/capabilities/yruz-one-capability-edges.yml
  title: YRUZ Business Capability Map
  type: CapabilityMap
  url: capabilities/yruz-one-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yruz-one/agentic-access/yruz-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yruz-one-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yruz-one/rules/yruz-one-rules.yml
  title: ''
  type: Spectral
  url: rules/yruz-one-rules.yml
- group: design
  href: https://artifacts.apis.io/yruz-one/json-ld/yruz-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yruz-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/yruz-one/vocabulary/yruz-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yruz-one-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yruz-one/data-model/yruz-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yruz-one-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://yruz.one/static/terms
- group: auth
  href: https://artifacts.apis.io/yruz-one/authentication/yruz-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yruz-one-authentication.yml
- group: design
  href: https://artifacts.apis.io/yruz-one/errors/yruz-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yruz-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yruz-one/conformance/yruz-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yruz-one-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yruz-one/llms/yruz-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yruz-one-llms.txt
- group: other
  href: https://artifacts.apis.io/yruz-one/a2a/yruz-one-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yruz-one-a2a.yml
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-api-security.txt
- group: auth
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yruz-one-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/yruz-one/well-known/yruz-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yruz-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/yruz-one/hosts/yruz-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yruz-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/yruz-one/vendors/yruz-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yruz-one-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yruz.one/static/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yruz.one/static/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://yruz.one/blogs/760/Pricing-Psychology-for-Creators-Charm-Prices-Anchors-and-Completion-Data
- group: start
  title: ''
  type: GettingStarted
  url: https://yruz.one/auth
- group: docs
  title: ''
  type: APIReference
  url: https://yruz.one/api-docs
- group: auth
  href: https://artifacts.apis.io/yruz-one/security/yruz-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yruz-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yruz-one/security/yruz-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yruz-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yruz.one/
- group: docs
  title: ''
  type: Documentation
  url: https://yruz.one/blogs
created: '2026-11-28'
description: YRUZ is a social networking platform that empowers users to own and monetize their online presence. It offers customizable profiles, content creation tools, and a unique link marketplace where users can sell ownership of specific links. The service includes community features, groups, events, and a blog ecosystem, all under a user‑controlled data model.
image: https://yruz.one/content/uploads/photos/2026/09/yruz_6f0246e9cd66c60ad4cb0827e3749987.jpg
json_schemas:
- name: Success
  property_count: 5
  slug: yruz-one-success
jsonld:
- class_count: 3
  name: Yruz One Context
  property_count: 10
  slug: yruz-one-context
layout: provider
modified: '2026-11-28'
name: YRUZ
nav: Providers
network: true
overview: 'YRUZ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including ACP API, Agents API, App API, and 17 more. Tagged areas include Social, Networking, Community, Monetization, and Platform.


  The YRUZ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  YRUZ''s developer surface includes authentication, pricing, getting-started guide, API reference, documentation, and 26 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: YRUZ API Rules
  rule_count: 66
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 12
  slug: yruz-one-rules
scopes:
- name: YRUZ Scopes
  scope_count: 0
  slug: yruz-one-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 59.4
    developer_ergonomics: 39.5
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: YRUZ Authentication
  slug: yruz-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: YRUZ Domain Security
  slug: yruz-one-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: YRUZ Vulnerability Disclosure
  slug: yruz-one-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yruz-one
tags:
- Social
- Networking
- Community
- Monetization
- Platform
website: https://yruz.one/
---
