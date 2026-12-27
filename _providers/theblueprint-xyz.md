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
    agent_card: flavored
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
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Blueprint Agentic Access
  operation_count: 39
  slug: theblueprint-xyz-agentic-access
  summary_line: 39 operations · 14 acting
api_count: 1
apis:
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Non-custodial automated staking — set a signed policy and Solentic builds unsigned stake transactions for the agent to sign and submit when idle SOL accumulates
  name: Blueprint Autopilot API
  slug: theblueprint-xyz-autopilot-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Staking simulations and portfolio dashboards
  name: Blueprint Intelligence API
  slug: theblueprint-xyz-intelligence-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Health, analytics, and epoch timing
  name: Blueprint Platform API
  slug: theblueprint-xyz-platform-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Build unsigned stake/unstake/withdraw transactions and manage positions
  name: Blueprint Staking API
  slug: theblueprint-xyz-staking-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Donation-supported infrastructure — build unsigned donation transactions
  name: Blueprint Support API
  slug: theblueprint-xyz-support-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Address type detection and helper endpoints
  name: Blueprint Utility API
  slug: theblueprint-xyz-utility-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Live validator stats, APY, performance, and infrastructure
  name: Blueprint Validator API
  slug: theblueprint-xyz-validator-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Third-party links, code integrity, transaction proofs, and source transparency
  name: Blueprint Verification API
  slug: theblueprint-xyz-verification-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Wallet generation and balance queries
  name: Blueprint Wallet API
  slug: theblueprint-xyz-wallet-api
- baseURL: https://solentic.theblueprint.xyz
  baseurl_source: declared
  description: Push notifications for stake state changes — register callback URLs for withdraw_ready, epoch_complete, stake_activated, stake_deactivated events
  name: Blueprint Webhooks API
  slug: theblueprint-xyz-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/theblueprint-xyz/capabilities/theblueprint-xyz-capability-edges.yml
  title: Blueprint Business Capability Map
  type: CapabilityMap
  url: capabilities/theblueprint-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/theblueprint-xyz/agentic-access/theblueprint-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theblueprint-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/rules/theblueprint-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/theblueprint-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/json-ld/theblueprint-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theblueprint-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/vocabulary/theblueprint-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theblueprint-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/theblueprint-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/data-model/theblueprint-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theblueprint-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/errors/theblueprint-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theblueprint-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theblueprint-xyz/conformance/theblueprint-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theblueprint-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theblueprint-xyz/llms/theblueprint-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theblueprint-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/theblueprint-xyz/a2a/theblueprint-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theblueprint-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/theblueprint-xyz/well-known/theblueprint-xyz-solentic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theblueprint-xyz-solentic-security.txt
- group: agent
  href: https://artifacts.apis.io/theblueprint-xyz/well-known/theblueprint-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theblueprint-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/theblueprint-xyz/hosts/theblueprint-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theblueprint-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/theblueprint-xyz/vendors/theblueprint-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theblueprint-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theblueprint.xyz/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theblueprint.xyz/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.theblueprint.xyz/
- group: auth
  href: https://artifacts.apis.io/theblueprint-xyz/security/theblueprint-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theblueprint-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theblueprint.xyz/
created: '2026-11-26'
description: Blueprint provides a unified platform for digital asset orchestration, offering portfolio management, staking infrastructure, and audit‑ready reporting for institutional investors. It replaces fragmented tools and manual workflows with an institutional‑grade system that streamlines operations, reduces risk, and supports modular access to capabilities as needed.
json_schemas:
- name: AnalyticsSummaryResponse
  property_count: 7
  slug: theblueprint-xyz-analytics-summary-response
- name: CodeIntegrityResponse
  property_count: 8
  slug: theblueprint-xyz-code-integrity-response
- name: SimulateStakeResponse
  property_count: 10
  slug: theblueprint-xyz-simulate-stake-response
- name: StakingSummaryResponse
  property_count: 7
  slug: theblueprint-xyz-staking-summary-response
- name: TransactionResponse
  property_count: 10
  slug: theblueprint-xyz-transaction-response
- name: WalletGenerateResponse
  property_count: 6
  slug: theblueprint-xyz-wallet-generate-response
jsonld:
- class_count: 32
  name: Theblueprint Xyz Context
  property_count: 150
  slug: theblueprint-xyz-context
layout: provider
modified: '2026-11-26'
name: Blueprint
nav: Providers
network: true
overview: 'Blueprint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Autopilot API, Intelligence API, Platform API, and 7 more. Tagged areas include Company, Finance, Digital Assets, Portfolio Management, and Staking.


  The Blueprint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blueprint''s developer surface includes documentation and 19 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Blueprint API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: theblueprint-xyz-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 11.0
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Blueprint Domain Security
  slug: theblueprint-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: theblueprint-xyz-generate-wallet-balance
  slug: theblueprint-xyz-generate-wallet-balance
  url: https://artifacts.apis.io/theblueprint-xyz/skills/theblueprint-xyz-generate-wallet-balance.md
- name: theblueprint-xyz-manage-webhooks
  slug: theblueprint-xyz-manage-webhooks
  url: https://artifacts.apis.io/theblueprint-xyz/skills/theblueprint-xyz-manage-webhooks.md
- name: theblueprint-xyz-stake-sol
  slug: theblueprint-xyz-stake-sol
  url: https://artifacts.apis.io/theblueprint-xyz/skills/theblueprint-xyz-stake-sol.md
slug: theblueprint-xyz
tags:
- Company
- Finance
- Digital Assets
- Portfolio Management
- Staking
website: https://theblueprint.xyz/
---
