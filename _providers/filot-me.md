---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public, read-only MCP server that gives AI assistants seven tools for gold: the world gold price in any currency, zakat on gold, the world gold price on a past date, Indonesian dealer buyback prices, '
  name: FiLot MCP
  slug: filot-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/filot-me/rate-limits/filot-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filot-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filot-me/plans/filot-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filot-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filot-me/conventions/filot-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filot-me-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filot-me/security/filot-me-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/filot-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filot-me/authentication/filot-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filot-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/filot-me/conformance/filot-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filot-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filot-me/llms/filot-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filot-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/filot-me/well-known/filot-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filot-me-security.txt
- group: agent
  href: https://artifacts.apis.io/filot-me/well-known/filot-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filot-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/filot-me/hosts/filot-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filot-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/filot-me/vendors/filot-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filot-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filot-me/security/filot-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filot-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filot-me/security/filot-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filot-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filot.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://filot.me/plans/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filot.me/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filot.me/terms/
- group: start
  title: ''
  type: SignUp
  url: https://beta.filot.me/
- group: operate
  title: ''
  type: Support
  url: https://filot.me/faq/
- group: company
  title: ''
  type: Blog
  url: https://filot.me/articles/
- group: start
  title: ''
  type: GettingStarted
  url: https://filot.me/how-it-works/
created: '2026-11-07'
description: FiLot is a chat-first, non-custodial companion app for physical gold bookkeeping and Solana DeFi. Users photograph gold bars, invoices and certificates and FiLot reads weights and prices into a ledger valued at today's gold price, then lets them ask questions in plain language and prepare Solana swaps and liquidity-pool deposits they approve themselves in Phantom or Solflare. The product is explicitly non-custodial -- keys never leave the user's wallet -- and offers tiered Lite, Pro and Max plans with sentinel alerts, deep research reports and a $FILOT loyalty perk.
image: https://filot.me/opengraph-v4.jpg
layout: provider
mcp_servers:
- description: ''
  name: FiLot MCP Server
  slug: mcp
modified: '2026-11-07'
name: FiLot
nav: Providers
network: true
overview: 'FiLot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gold, DeFi, Solana, Non-Custodial Wallet, and Chat-First.


  FiLot''s developer surface includes authentication, pricing, signup flow, support, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: FiLot Plans Pricing
  plan_count: 3
  slug: filot-me-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: FiLot Rate Limits
  slug: filot-me-rate-limits
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    base: 32.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 34.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FiLot Authentication
  slug: filot-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FiLot Domain Security
  slug: filot-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FiLot Vulnerability Disclosure
  slug: filot-me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: filot-me
tags:
- Gold
- DeFi
- Solana
- Non-Custodial Wallet
- Chat-First
- Portfolio
- Liquidity Pools
- Consumer Finance
website: https://filot.me/
---
