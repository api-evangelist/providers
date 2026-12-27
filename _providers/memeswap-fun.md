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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: MemeSwap Agentic Access
  operation_count: 9
  slug: memeswap-fun-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://memeswap.fun
  baseurl_source: declared
  description: Read-only token, chain, and public-address observations.
  name: MemeSwap Research API
  slug: memeswap-fun-research-api
- baseURL: https://memeswap.fun
  baseurl_source: declared
  description: Provider quotes and unsigned transaction construction.
  name: MemeSwap Routing API
  slug: memeswap-fun-routing-api
- baseURL: https://memeswap.fun
  baseurl_source: declared
  description: Allowlisted reads and bounded relay of already-signed bytes.
  name: MemeSwap Solana RPC API
  slug: memeswap-fun-solana-rpc-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/memeswap-fun/capabilities/memeswap-fun-capability-edges.yml
  title: MemeSwap Business Capability Map
  type: CapabilityMap
  url: capabilities/memeswap-fun-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/memeswap-fun/agentic-access/memeswap-fun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memeswap-fun-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/memeswap-fun/rules/memeswap-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/memeswap-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/memeswap-fun/json-ld/memeswap-fun-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memeswap-fun-context.jsonld
- group: design
  href: https://artifacts.apis.io/memeswap-fun/vocabulary/memeswap-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memeswap-fun-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/memeswap-fun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/memeswap-fun/data-model/memeswap-fun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memeswap-fun-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://memeswap.fun/safety.html
- group: design
  href: https://artifacts.apis.io/memeswap-fun/errors/memeswap-fun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memeswap-fun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memeswap-fun/conformance/memeswap-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memeswap-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memeswap-fun/llms/memeswap-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memeswap-fun-llms.txt
- group: auth
  href: https://artifacts.apis.io/memeswap-fun/well-known/memeswap-fun-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memeswap-fun-security.txt
- group: agent
  href: https://artifacts.apis.io/memeswap-fun/well-known/memeswap-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memeswap-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/memeswap-fun/hosts/memeswap-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memeswap-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/memeswap-fun/vendors/memeswap-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memeswap-fun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/memeswap-fun/security/memeswap-fun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memeswap-fun-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memeswap-fun/security/memeswap-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memeswap-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memeswap.fun/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://memeswap.fun/developers.html
- group: docs
  title: ''
  type: Documentation
  url: https://memeswap.fun/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memeswap.fun/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memeswap.fun/terms.html
- group: operate
  title: ''
  type: Roadmap
  url: https://memeswap.fun/roadmap.html
created: '2026-11-18'
description: 'memeswap-fun is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://memeswap.fun/assets/brand/og-1200x630.png?v=20260909c
json_schemas:
- name: BuildRequest
  property_count: 7
  slug: memeswap-fun-build-request
- name: BuildResult
  property_count: 13
  slug: memeswap-fun-build-result
- name: Chain
  property_count: 13
  slug: memeswap-fun-chain
- name: CrossChainQuote
  property_count: 11
  slug: memeswap-fun-cross-chain-quote
- name: Quote
  property_count: 14
  slug: memeswap-fun-quote
- name: TokenProfile
  property_count: 9
  slug: memeswap-fun-token-profile
jsonld:
- class_count: 12
  name: Memeswap Fun Context
  property_count: 78
  slug: memeswap-fun-context
layout: provider
modified: '2026-11-18'
name: MemeSwap
nav: Providers
network: true
overview: 'MemeSwap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Research API, Routing API, and Solana RPC API. Tagged areas include Cryptocurrency, Meme Coins, Swap, Bridge, and Non-custodial.


  The MemeSwap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MemeSwap''s developer surface includes documentation and 22 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MemeSwap API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: memeswap-fun-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 11.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/memeswap-fun/memeswap-fun-2026-12-08T230713.png
security:
- kind: domain-security
  name: MemeSwap Domain Security
  slug: memeswap-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MemeSwap Vulnerability Disclosure
  slug: memeswap-fun-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: memeswap-fun-routing-swap
  slug: memeswap-fun-routing-swap
  url: https://artifacts.apis.io/memeswap-fun/skills/memeswap-fun-routing-swap.md
slug: memeswap-fun
tags:
- Cryptocurrency
- Meme Coins
- Swap
- Bridge
- Non-custodial
- iPhone App
website: https://memeswap.fun/
---
