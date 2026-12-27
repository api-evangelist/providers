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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public request-for-quote (RFQ) minting and redemption API for USDe. Whitelisted participants check asset availability, request a firm 15-minute quote, fetch the fee schedule, sign the order with EIP-7
  name: Ethena Minting API
  slug: ethena-minting-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://ethena.fi/blog
- group: company
  title: ''
  type: Website
  url: https://ethena.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ethena.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ethena.fi/api-documentation/overview
- group: docs
  title: ''
  type: APIReference
  url: https://public.api.ethena.fi/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ethena.fi/technical-design/minting-usde
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ethena-labs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ethena.fi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.ethena.fi/resources/usde-mint-user-agreement
- group: auth
  title: ''
  type: TrustCenter
  url: https://docs.ethena.fi/resources/audits
- group: operate
  title: ''
  type: Support
  url: https://docs.ethena.fi
- group: agent
  href: https://artifacts.apis.io/ethena-labs/llms/ethena-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethena-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/ethena-labs/packages/ethena-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ethena-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ethena-labs/packages/ethena-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ethena-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/ethena-labs/authentication/ethena-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ethena-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/ethena-labs/errors/ethena-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ethena-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ethena-labs/conventions/ethena-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ethena-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ethena-labs/conventions/ethena-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ethena-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ethena-labs/lifecycle/ethena-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ethena-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ethena-labs/lifecycle/ethena-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ethena-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ethena-labs/changelog/ethena-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ethena-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/ethena-labs/conformance/ethena-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ethena-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ethena-labs/security/ethena-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ethena-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ethena-labs/security/ethena-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ethena-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ethena-labs/security/ethena-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethena-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ethena-labs/mcp/ethena-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ethena-labs-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/ethena-labs/terms/ethena-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ethena-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ethena-labs/eligibility/ethena-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ethena-labs-eligibility.yml
created: '2026-07-17'
description: 'Ethena Labs is the crypto-native protocol behind USDe, a synthetic dollar backed by spot crypto assets, onchain custody, and delta-neutral hedging positions on centralized liquidity venues, alongside the staked savings instrument sUSDe (the "Internet Bond"), the governance token ENA, and USDtb. Ethena exposes a public Minting API for whitelisted institutional participants to mint and redeem USDe: a request-for-quote (RFQ) flow returns firm 15-minute quotes that are signed with EIP-712 (or EIP-1271 for smart-contract wallets) and submitted onchain. This profile was surfaced as a portfolio company of Ribbit Capital and enriched with the real developer surface documented at docs.ethena.fi.'
image: https://ethena.fi/shared/ethena-logo.svg
layout: provider
modified: '2026-10-06'
name: Ethena Labs
nav: Providers
network: true
overview: 'Ethena Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Stablecoins, DeFi, and Synthetic Dollar.


  Ethena Labs'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, changelog, and 21 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethena-labs/ethena-labs-2026-07-25T213648.png
security:
- kind: authentication
  name: Ethena Labs Authentication
  slug: ethena-labs-authentication
  summary_line: ip-allowlist/wallet-allowlist/signature · 4 schemes
- kind: domain-security
  name: Ethena Labs Domain Security
  slug: ethena-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ethena Labs Vulnerability Disclosure
  slug: ethena-labs-vulnerability-disclosure
  summary_line: contact published
slug: ethena-labs
tags:
- Company
- Cryptocurrency
- Stablecoins
- DeFi
- Synthetic Dollar
- Minting
- Blockchain
- Ethereum
website: https://ethena.fi
---
