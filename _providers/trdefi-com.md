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
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: TRDEFI Agentic Access
  operation_count: 15
  slug: trdefi-com-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: shields.io endpoint payloads for repository READMEs.
  name: TRDEFI Badges API
  slug: trdefi-com-badges-api
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: Read-only roll-ups of the live liquidity catalogue.
  name: TRDEFI Catalogue API
  slug: trdefi-com-catalogue-api
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: Same-origin helpers that back the public testnet demo. Not general-purpose APIs.
  name: TRDEFI Demo API
  slug: trdefi-com-demo-api
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: Free, read-only pricing through 1inch Fusion for positions a maker gated behind a credential. `prepare` builds an EIP-712 order and `submit` forwards an already-signed one. The API never signs; the si
  name: TRDEFI Fusion API
  slug: trdefi-com-fusion-api
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: The prepare-only write path. Returns UNSIGNED transactions for your own wallet to sign. Requires a key carrying the `prepare` scope. The API never signs and never broadcasts. Tracking a client's own s
  name: TRDEFI Positions API
  slug: trdefi-com-positions-api
- baseURL: https://yield.trdefi.com
  baseurl_source: declared
  description: Indicative pricing. Nothing here signs or moves funds.
  name: TRDEFI Quotes API
  slug: trdefi-com-quotes-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/trdefi-com/capabilities/trdefi-com-capability-edges.yml
  title: TRDEFI Business Capability Map
  type: CapabilityMap
  url: capabilities/trdefi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trdefi-com/agentic-access/trdefi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trdefi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/rules/trdefi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trdefi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/json-ld/trdefi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trdefi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trdefi-com/vocabulary/trdefi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trdefi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trdefi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/data-model/trdefi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trdefi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/conventions/trdefi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trdefi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/conventions/trdefi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trdefi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/errors/trdefi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trdefi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trdefi-com/conformance/trdefi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trdefi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trdefi-com/llms/trdefi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trdefi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trdefi-com/a2a/trdefi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trdefi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trdefi-com/well-known/trdefi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trdefi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trdefi-com/hosts/trdefi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trdefi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trdefi-com/vendors/trdefi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trdefi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trdefi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trdefi.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://trdefi.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TRDEFI
- group: auth
  href: https://artifacts.apis.io/trdefi-com/authentication/trdefi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trdefi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trdefi-com/security/trdefi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trdefi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trdefi.com/
created: '2026-11-26'
description: TRDEFI provides secure crypto wallet management for individuals and a powerful B2B payment infrastructure for businesses, enabling instant USDC payments across multiple blockchains such as Ethereum, Polygon, Base, and Solana. The platform supports multi‑chain wallet creation, credit‑card and Apple/Google Pay on‑ramps, and operates in over 190 countries without requiring KYC for sign‑up.
image: https://trdefi.com/og-image.png
json_schemas:
- name: PositionRequest
  property_count: 7
  slug: trdefi-com-position-request
- name: PositionStatus
  property_count: 2
  slug: trdefi-com-position-status
- name: PreparedPosition
  property_count: 2
  slug: trdefi-com-prepared-position
- name: PreparedSwap
  property_count: 2
  slug: trdefi-com-prepared-swap
- name: StatsResponse
  property_count: 2
  slug: trdefi-com-stats-response
- name: StrategyInventory
  property_count: 9
  slug: trdefi-com-strategy-inventory
jsonld:
- class_count: 14
  name: Trdefi Com Context
  property_count: 59
  slug: trdefi-com-context
layout: provider
modified: '2026-11-26'
name: TRDEFI
nav: Providers
network: true
overview: 'TRDEFI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Badges API, Catalogue API, Demo API, and 3 more. Tagged areas include Non-Custodial Wallet and Multi-Chain.


  The TRDEFI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TRDEFI''s developer surface includes engineering blog, authentication, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: TRDEFI API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 5
  slug: trdefi-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 15.7
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TRDEFI Authentication
  slug: trdefi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TRDEFI Domain Security
  slug: trdefi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: trdefi-com-fusion-trade
  slug: trdefi-com-fusion-trade
  url: https://artifacts.apis.io/trdefi-com/skills/trdefi-com-fusion-trade.md
- name: trdefi-com-prepare-and-track-position
  slug: trdefi-com-prepare-and-track-position
  url: https://artifacts.apis.io/trdefi-com/skills/trdefi-com-prepare-and-track-position.md
slug: trdefi-com
tags:
- Non-Custodial Wallet
- Multi-Chain
website: https://trdefi.com/
---
