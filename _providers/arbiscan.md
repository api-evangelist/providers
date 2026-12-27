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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Arbiscan Agentic Access
  operation_count: 1
  slug: arbiscan-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.etherscan.io/v2/api
  baseurl_source: declared
  conformant_ops: 1
  description: Address balances, transactions, token holdings, and funding origins
  name: Arbiscan Accounts API
  slug: arbiscan-accounts-api
artifact_total: 18
collections:
- collection_type: open
  name: Arbiscan Accounts API
  slug: open-arbiscan-accounts-api
- collection_type: open
  name: Arbiscan Accounts Blocks API
  slug: open-arbiscan-blocks-api
- collection_type: open
  name: Arbiscan Accounts Contracts API
  slug: open-arbiscan-contracts-api
- collection_type: open
  name: Arbiscan Accounts Gas Tracker API
  slug: open-arbiscan-gas-tracker-api
- collection_type: open
  name: Arbiscan Accounts Logs API
  slug: open-arbiscan-logs-api
- collection_type: open
  name: Arbiscan Accounts Stats API
  slug: open-arbiscan-stats-api
- collection_type: open
  name: Arbiscan Accounts Tokens API
  slug: open-arbiscan-tokens-api
- collection_type: open
  name: Arbiscan Accounts Transactions API
  slug: open-arbiscan-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/arbiscan/plans/arbiscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arbiscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arbiscan/rate-limits/arbiscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arbiscan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arbiscan/finops/arbiscan-finops.yml
  title: ''
  type: FinOps
  url: finops/arbiscan-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.arbiscan.io/
- group: agent
  href: https://artifacts.apis.io/arbiscan/agentic-access/arbiscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arbiscan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arbiscan/security/arbiscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arbiscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arbiscan/security/arbiscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbiscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arbiscan/authentication/arbiscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arbiscan-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://arbiscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arbiscan.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://arbiscan.io/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arbiscan.io/apiterms
- group: start
  title: ''
  type: Signup
  url: https://arbiscan.io/myapikey
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.etherscan.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbiscan
- group: commercial
  href: https://artifacts.apis.io/arbiscan/terms/arbiscan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arbiscan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arbiscan/eligibility/arbiscan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arbiscan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arbiscan/ai-preferences/arbiscan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arbiscan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arbiscan/data-license/arbiscan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arbiscan-data-license.yml
created: '2026-06-13'
description: Arbiscan is the official blockchain explorer, search, API, and analytics platform for Arbitrum One, the leading Ethereum Layer 2 scaling network. It enables developers and users to query Arbitrum One transaction histories, token transfers (ERC-20, ERC-721, ERC-1155), smart contract source code and ABIs, block data, and L2 network statistics. The Arbiscan API is part of the Etherscan unified V2 platform, accessible across 60+ EVM-compatible chains with a single API key. A free tier provides 100,000 daily calls at 3 requests per second; paid tiers scale up to enterprise with unmetered access.
finops:
- has_sources: false
  method: generated
  name: Arbiscan Finops
  primary_unit: request
  service_category: API
  slug: arbiscan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arbiscan.png
jsonld:
- class_count: 48
  name: Arbiscan Context
  property_count: 6
  slug: arbiscan-context
layout: provider
modified: '2026-06-13'
name: Arbiscan
nav: Providers
network: true
overview: 'Arbiscan publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Accounts API. Tagged areas include Blockchain, Cryptocurrency, Arbitrum, Layer 2, and EVM.


  The Arbiscan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arbiscan''s developer surface includes authentication, developer portal, documentation, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Arbiscan Plans Pricing
  plan_count: 7
  slug: arbiscan-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 14
  name: Arbiscan Rate Limits
  slug: arbiscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Arbiscan API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: arbiscan-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 41.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/arbiscan/arbiscan-2026-06-20T172358.png
security:
- kind: authentication
  name: Arbiscan Authentication
  slug: arbiscan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Arbiscan Domain Security
  slug: arbiscan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Arbiscan Vulnerability Disclosure
  slug: arbiscan-vulnerability-disclosure
  summary_line: no policy recorded
slug: arbiscan
tags:
- Blockchain
- Cryptocurrency
- Arbitrum
- Layer 2
- EVM
- Web3
website: https://www.arbiscan.io/
---
