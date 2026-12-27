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
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PolygonScan Agentic Access
  operation_count: 1
  slug: polygonscan-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.etherscan.io/v2/api
  baseurl_source: declared
  description: The PolygonScan API API from PolygonScan — 1 operation(s) for polygonscan api.
  name: PolygonScan PolygonScan API
  slug: polygonscan-polygonscan-api-api
artifact_total: 15
collections:
- collection_type: open
  name: PolygonScan API API
  slug: open-polygonscan-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/polygonscan/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/polygonscan/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polygonscan/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/polygonscan/agentic-access/polygonscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polygonscan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polygonscan/security/polygonscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polygonscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polygonscan/security/polygonscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polygonscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polygonscan/authentication/polygonscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polygonscan-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://polygonscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.etherscan.io/etherscan-v2
- group: start
  title: ''
  type: Signup
  url: https://polygonscan.com/register
- group: start
  title: ''
  type: Login
  url: https://polygonscan.com/login
- group: company
  title: ''
  type: Blog
  url: https://polygonscan.com/blogs
- group: operate
  title: ''
  type: Status
  url: https://etherscan.freshstatus.io/
- group: commercial
  title: ''
  type: Terms
  url: https://polygonscan.com/terms
- group: commercial
  title: ''
  type: Privacy
  url: https://polygonscan.com/privacypolicy
- group: operate
  title: ''
  type: Contact
  url: https://polygonscan.com/contactus
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/polygonscan
- group: commercial
  href: https://artifacts.apis.io/polygonscan/terms/polygonscan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polygonscan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polygonscan/privacy/polygonscan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polygonscan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polygonscan/eligibility/polygonscan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polygonscan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polygonscan/ai-preferences/polygonscan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polygonscan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polygonscan/data-license/polygonscan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polygonscan-data-license.yml
created: '2026-06-13'
description: PolygonScan is the leading blockchain explorer, search, API, and analytics platform for the Polygon PoS network. It provides a REST API for querying transactions, token transfers, smart contract source code, ERC-20/ERC-721/ERC-1155 balances, gas prices, and network statistics on the Polygon blockchain (Chain ID 137). API access is unified under Etherscan API V2, enabling access with a single API key across 60+ EVM-compatible chains.
examples:
- key_count: 5
  name: Get Balance
  slug: get-balance
- key_count: 5
  name: Get Contract Abi
  slug: get-contract-abi
- key_count: 5
  name: Get Gas Oracle
  slug: get-gas-oracle
- key_count: 5
  name: Get Transactions
  slug: get-transactions
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://polygonscan.com/images/svg/brands/main.svg?v=24.1.2.0
json_schemas:
- name: PolygonScan API Response
  property_count: 3
  slug: api-response
layout: provider
modified: '2026-09-16'
name: PolygonScan
nav: Providers
network: true
overview: 'PolygonScan publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: PolygonScan API. Tagged areas include Blockchain, Polygon, Explorer, Web3, and EVM.


  The PolygonScan catalog on APIs.io includes 1 Spectral governance ruleset.


  PolygonScan''s developer surface includes authentication, documentation, signup flow, engineering blog, status page, terms of service, privacy policy, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 7
  slug: plans
random_paper: 37
rate_limits:
- limit_count: 7
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PolygonScan — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: polygonscan-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 35.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 52.7
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 37.1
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
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/polygonscan/polygonscan-2026-06-20T191911.png
security:
- kind: authentication
  name: PolygonScan Authentication
  slug: polygonscan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PolygonScan Domain Security
  slug: polygonscan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PolygonScan Vulnerability Disclosure
  slug: polygonscan-vulnerability-disclosure
  summary_line: no policy recorded
slug: polygonscan
tags:
- Blockchain
- Polygon
- Explorer
- Web3
- EVM
- Smart Contracts
- DeFi
- Cryptocurrency
website: https://polygonscan.com/
---
