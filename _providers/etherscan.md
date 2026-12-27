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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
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
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Etherscan Agentic Access
  operation_count: 1
  slug: etherscan-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.etherscan.io/v2/api
  baseurl_source: declared
  conformant_ops: 1
  description: Address balances, transactions, and token holdings
  name: Etherscan Accounts API
  phrasing_intents:
  - id: callApi
    intent: Call the unified Etherscan API endpoint
    question: How do I get an address's balance on a specific chain?
  phrasing_ops: 1
  slug: etherscan-accounts-api
artifact_total: 18
collections:
- collection_type: open
  name: Etherscan Accounts API
  slug: open-etherscan-accounts-api
- collection_type: open
  name: Etherscan Accounts Blocks API
  slug: open-etherscan-blocks-api
- collection_type: open
  name: Etherscan Accounts Contracts API
  slug: open-etherscan-contracts-api
- collection_type: open
  name: Etherscan Accounts Gas Tracker API
  slug: open-etherscan-gas-tracker-api
- collection_type: open
  name: Etherscan Accounts Stats API
  slug: open-etherscan-stats-api
- collection_type: open
  name: Etherscan Accounts Tokens API
  slug: open-etherscan-tokens-api
- collection_type: open
  name: Etherscan Accounts Transactions API
  slug: open-etherscan-transactions-api
- collection_type: open
  name: Etherscan API
  slug: open-etherscan
common:
- group: other
  href: https://artifacts.apis.io/etherscan/capabilities/etherscan-capability-edges.yml
  title: Etherscan Business Capability Map
  type: CapabilityMap
  url: capabilities/etherscan-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/etherscan/plans/etherscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/etherscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/etherscan/rate-limits/etherscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/etherscan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/etherscan/finops/etherscan-finops.yml
  title: ''
  type: FinOps
  url: finops/etherscan-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.etherscan.io/
- group: agent
  href: https://artifacts.apis.io/etherscan/agentic-access/etherscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etherscan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/etherscan/security/etherscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/etherscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/etherscan/security/etherscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etherscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/etherscan/authentication/etherscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etherscan-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/etherscan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/etherscan
- group: start
  title: ''
  type: Portal
  url: https://etherscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.etherscan.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://etherscan.io/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etherscan.io/apiterms
- group: start
  title: ''
  type: Signup
  url: https://etherscan.io/myapikey
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.etherscan.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/etherscan-blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/etherscan/skills
created: '2025-02-17'
description: Etherscan is the leading blockchain explorer, search, API, and analytics platform for Ethereum and other EVM-compatible chains. It allows users to easily access and explore blockchain data, including transaction histories, smart contracts, token balances, and network activity. Etherscan's unified V2 API covers 60+ chains under a single account and API key, with a free tier offering 100,000 daily calls and paid tiers up to enterprise.
finops:
- has_sources: false
  method: generated
  name: Etherscan Finops
  primary_unit: request
  service_category: API
  slug: etherscan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etherscan.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.etherscan.io over HTTP.
  name: Etherscan MCP Server
  slug: etherscan
modified: '2026-05-19'
name: Etherscan
nav: Providers
network: true
overview: 'Etherscan publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Accounts API. Tagged areas include Blockchain, Cryptocurrency, Ethereum, EVM, and Web3.


  The Etherscan catalog on APIs.io includes 1 Spectral governance ruleset.


  Etherscan''s developer surface includes authentication, developer portal, documentation, pricing, signup flow, engineering blog, and 13 more developer resources.'
plans:
- name: Etherscan Plans Pricing
  plan_count: 3
  slug: etherscan-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Etherscan Rate Limits
  slug: etherscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Etherscan API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: etherscan-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 38.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/etherscan/etherscan-2026-06-20T180843.png
security:
- kind: authentication
  name: Etherscan Authentication
  slug: etherscan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Etherscan Domain Security
  slug: etherscan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Etherscan Vulnerability Disclosure
  slug: etherscan-vulnerability-disclosure
  summary_line: no policy recorded
slug: etherscan
tags:
- Blockchain
- Cryptocurrency
- Ethereum
- EVM
- Web3
website: https://www.etherscan.io/
---
