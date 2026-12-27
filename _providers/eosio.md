---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: EOSIO Agentic Access
  operation_count: 10
  slug: eosio-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: The history_api_plugin exposes endpoints under /v1/history for retrieving historical actions, transactions, key accounts, and controlled accounts. On modern Antelope deployments this is typically repl
  name: EOSIO Nodeos History API
  slug: nodeos-history-api
- description: The producer_api_plugin exposes endpoints under /v1/producer for controlling block production on a node, including pause, resume, schedule snapshots, and manage protocol features. Restricted to operat
  name: EOSIO Nodeos Producer API
  slug: nodeos-producer-api
- description: The net_api_plugin exposes endpoints under /v1/net for inspecting and managing peer-to-peer connections of an Antelope node, including connections, status, connect, and disconnect operations.
  name: EOSIO Nodeos Net API
  slug: nodeos-net-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Abi API from EOSIO — 1 operation(s) for get abi.
  name: EOSIO Get Abi API
  slug: eosio-get-abi-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Account API from EOSIO — 1 operation(s) for get account.
  name: EOSIO Get Account API
  slug: eosio-get-account-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Block API from EOSIO — 1 operation(s) for get block.
  name: EOSIO Get Block API
  slug: eosio-get-block-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Code API from EOSIO — 1 operation(s) for get code.
  name: EOSIO Get Code API
  slug: eosio-get-code-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Currency Balance API from EOSIO — 1 operation(s) for get currency balance.
  name: EOSIO Get Currency Balance API
  slug: eosio-get-currency-balance-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  conformant_ops: 1
  description: The Get Info API from EOSIO — 1 operation(s) for get info.
  name: EOSIO Get Info API
  slug: eosio-get-info-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Required Keys API from EOSIO — 1 operation(s) for get required keys.
  name: EOSIO Get Required Keys API
  slug: eosio-get-required-keys-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Get Table Rows API from EOSIO — 1 operation(s) for get table rows.
  name: EOSIO Get Table Rows API
  slug: eosio-get-table-rows-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Push Transaction API from EOSIO — 1 operation(s) for push transaction.
  name: EOSIO Push Transaction API
  slug: eosio-push-transaction-api
- baseURL_template: '{node}/v1/chain'
  baseurl_source: spec_template
  description: The Send Transaction API from EOSIO — 1 operation(s) for send transaction.
  name: EOSIO Send Transaction API
  slug: eosio-send-transaction-api
artifact_total: 30
collections:
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi API
  slug: open-eosio-get-abi-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Account API
  slug: open-eosio-get-account-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Block API
  slug: open-eosio-get-block-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Code API
  slug: open-eosio-get-code-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Currency Balance API
  slug: open-eosio-get-currency-balance-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Info API
  slug: open-eosio-get-info-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Required Keys API
  slug: open-eosio-get-required-keys-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Get Table Rows API
  slug: open-eosio-get-table-rows-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain API
  slug: open-eosio-nodeos-chain-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Push Transaction API
  slug: open-eosio-push-transaction-api
- collection_type: open
  name: EOSIO / Antelope Nodeos Chain Get Abi Send Transaction API
  slug: open-eosio-send-transaction-api
common:
- group: commercial
  href: https://artifacts.apis.io/eosio/plans/eosio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eosio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eosio/rate-limits/eosio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eosio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eosio/finops/eosio-finops.yml
  title: ''
  type: FinOps
  url: finops/eosio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eosnetwork.com/press/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AntelopeIO/leap/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/AntelopeIO/leap/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/eosio/agentic-access/eosio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eosio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eosio/security/eosio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eosio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eosio
- group: company
  title: EOS Network Foundation
  type: Website
  url: https://eosnetwork.com/
- group: start
  title: Developer Portal
  type: Portal
  url: https://developers.eos.io/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developers.eos.io/welcome/latest/getting-started-guide/index
- group: learn
  title: Tutorials
  type: Tutorials
  url: https://developers.eos.io/welcome/latest/tutorials/index
- group: docs
  title: Documentation
  type: Documentation
  url: https://developers.eos.io/welcome/latest/reference/index
- group: operate
  title: FAQ
  type: FAQ
  url: https://developers.eos.io/welcome/latest/faq/index
- group: build
  title: AntelopeIO GitHub Organization
  type: GitHubOrganization
  url: https://github.com/AntelopeIO
- group: build
  title: Leap (nodeos) GitHub Repository
  type: GitHubRepository
  url: https://github.com/AntelopeIO/leap
- group: operate
  title: Leap Releases
  type: ChangeLog
  url: https://github.com/AntelopeIO/leap/releases
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://eos.io/legal/privacy-policy/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://eos.io/legal/terms-of-use/
created: '2025-02-08'
description: EOSIO, now known as the Antelope protocol, is a free, open-source blockchain software protocol that provides developers and entrepreneurs with a platform on which to build, deploy, and run high-performing blockchain applications. Reference node software (nodeos) exposes HTTP/JSON RPC plugins for chain reads, history queries, transaction submission, and producer operations.
finops:
- has_sources: true
  method: generated
  name: EOSIO Finops
  primary_unit: ''
  service_category: Blockchain Infrastructure
  slug: eosio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eosio.png
layout: provider
modified: '2026-10-06'
name: EOSIO
nav: Providers
network: true
overview: 'EOSIO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Get Abi API, Get Account API, Get Block API, and 10 more. Tagged areas include Antelope, Blockchain, and EOS.


  The EOSIO catalog on APIs.io includes 1 Spectral governance ruleset.


  EOSIO''s developer surface includes engineering blog, developer portal, getting-started guide, documentation, FAQ, changelog, and 14 more developer resources.'
plans:
- name: EOSIO Plans Pricing
  plan_count: 2
  slug: eosio-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: EOSIO Rate Limits
  slug: eosio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: EOSIO API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: eosio-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eosio/eosio-2026-10-11T104236.png
security:
- kind: domain-security
  name: EOSIO Domain Security
  slug: eosio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eosio
tags:
- Antelope
- Blockchain
- EOS
website: https://eosnetwork.com/
---
