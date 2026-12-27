---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 1
  name: tZERO Agentic Access
  operation_count: 135
  slug: tzero-agentic-access
  summary_line: 135 operations · 63 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: FIX 4.2 / 4.4 protocol surface for low-latency order entry, drop-copy execution reports, market data (snapshot and incremental refresh, trading session status, security status) and Indication of Inter
  name: tZERO FIX API
  slug: fix
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: The Authorization API from tZERO — 2 operation(s) for authorization.
  name: tZERO Authorization API
  slug: tzero-authorization-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: Retrieving fiat balances and asset position balances for an account.
  name: tZERO Balance API
  slug: tzero-balance-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: Managing bank accounts linked to an investor account (add, list, delete, verify).
  name: tZERO Bank Accounts API
  slug: tzero-bank-accounts-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Splits, mergers and other corporate actions — review-gated; on-chain splits broadcast via Fireblocks
  name: tZERO Corporate Actions API
  slug: tzero-corporate-actions-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The Custody Accounts API from tZERO — 12 operation(s) for custody accounts.
  name: tZERO Custody Accounts API
  slug: tzero-custody-accounts-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Supported assets, address validation, and fee estimation (live)
  name: tZERO Custody Assets API
  slug: tzero-custody-assets-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Transfers of assets out of custody vaults
  name: tZERO Custody Transfers API
  slug: tzero-custody-transfers-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: On-chain instances of tokens and their operation history
  name: tZERO Deployments API
  slug: tzero-deployments-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Dividend declarations (cash & stock) — review-gated; on-chain execution via the dividend claim contract
  name: tZERO Dividends API
  slug: tzero-dividends-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Investor document upload and retrieval
  name: tZERO Documents API
  slug: tzero-documents-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: Investments and assets (create, update, submit, cancel, agreements).
  name: tZERO Investments API
  slug: tzero-investments-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The InvestorAccounts API from tZERO — 2 operation(s) for investoraccounts.
  name: tZERO Investor Accounts API
  slug: tzero-investoraccounts-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Investor KYC, accreditation, and holdings management
  name: tZERO Investors API
  slug: tzero-investors-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The Iso API from tZERO — 4 operation(s) for iso.
  name: tZERO Iso API
  slug: tzero-iso-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Primary share issuance requests
  name: tZERO Issuances API
  slug: tzero-issuances-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  conformant_ops: 0
  description: Market schedule information including pre-market, regular, and post-market hours.
  name: tZERO Markets API
  slug: tzero-markets-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: Managing accounts and users (create account, KYC, trusted contact, financial info).
  name: tZERO Onboarding API
  slug: tzero-onboarding-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Shareholder voting — proposal creation and results; off-chain or on-chain (anchored) voting modes
  name: tZERO Proposals API
  slug: tzero-proposals-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Security and instrument definitions
  name: tZERO Securities API
  slug: tzero-securities-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The Settlements API from tZERO — 8 operation(s) for settlements.
  name: tZERO Settlements API
  slug: tzero-settlements-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The Subred API from tZERO — 1 operation(s) for subred.
  name: tZERO Subred API
  slug: tzero-subred-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: The SubRed Embed API from tZERO — 8 operation(s) for subred embed.
  name: tZERO SubRed Embed API
  slug: tzero-subred-embed-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Token configurations — the issuer's token blueprints
  name: tZERO Tokens API
  slug: tzero-tokens-api
- baseURL: https://gateway-web-api.tzero.com/app
  baseurl_source: declared
  description: Order management for secondary-market trading (fees, submit, cancel, list orders).
  name: tZERO Trading API
  slug: tzero-trading-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Book-entry transfer requests (secondary)
  name: tZERO Transfers API
  slug: tzero-transfers-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Custody vaults and their asset wallets
  name: tZERO Vaults API
  slug: tzero-vaults-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Webhook subscription management and event delivery
  name: tZERO Webhooks API
  slug: tzero-webhooks-api
- baseURL: https://api.t0direct.com
  baseurl_source: contract
  description: Approved external addresses for custody transfers
  name: tZERO Whitelist API
  slug: tzero-whitelist-api
artifact_total: 42
asyncapis:
- description: ''
  name: Tzero Institutional Webhooks
  slug: tzero-institutional-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tzero/capabilities/tzero-capability-edges.yml
  title: tZERO Business Capability Map
  type: CapabilityMap
  url: capabilities/tzero-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tzero/agentic-access/tzero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tzero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tzero/security/tzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tzero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tzero/authentication/tzero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tzero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tzero.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.tzero.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.tzero.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.tzero.com/docs/explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.tzero.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.tzero.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.tzero.com/content-hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tZERO-dev
- group: start
  title: ''
  type: SignUp
  url: https://platform.tzero.com/tzero/register
- group: start
  title: ''
  type: Login
  url: https://platform.tzero.com/tzero/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storage.googleapis.com/public-disclosures.tzero.com/tZERO_MasterTermsofUse.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storage.googleapis.com/public-disclosures.tzero.com/Privacy-Policy-and-Privacy-Notices-(TDAS-and-tZERO-Securities).pdf
- group: commercial
  title: ''
  type: LegalHub
  url: https://www.tzero.com/legal
- group: other
  title: ''
  type: Company
  url: https://www.tzero.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.tzero.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tzero/
- group: other
  title: ''
  type: X
  url: https://x.com/tZERO
- group: design
  href: https://artifacts.apis.io/tzero/conventions/tzero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tzero-conventions.yml
- group: design
  href: https://artifacts.apis.io/tzero/conventions/tzero-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tzero-conventions.yml
- group: design
  href: https://artifacts.apis.io/tzero/errors/tzero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tzero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tzero/errors/tzero-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/tzero-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tzero/lifecycle/tzero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tzero-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tzero/changelog/tzero-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tzero-changelog.yml
- group: design
  href: https://artifacts.apis.io/tzero/conformance/tzero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tzero-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tzero.com/legal
- group: design
  href: https://artifacts.apis.io/tzero/data-model/tzero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tzero-data-model.yml
- group: design
  href: https://artifacts.apis.io/tzero/asyncapi/tzero-institutional-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tzero-institutional-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tzero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tzero/llms/tzero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tzero-llms.txt
- group: build
  href: https://artifacts.apis.io/tzero/packages/tzero-packages.yml
  title: ''
  type: Packages
  url: packages/tzero-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tzero/plans/tzero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tzero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tzero/rate-limits/tzero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tzero-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/tzero/overlays/tzero-issuance-secondary-markets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tzero-issuance-secondary-markets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tzero/overlays/tzero-institutional-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tzero-institutional-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/tzero/terms/tzero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tzero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tzero/privacy/tzero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tzero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tzero/eligibility/tzero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tzero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tzero/ai-preferences/tzero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tzero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tzero/data-license/tzero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tzero-data-license.yml
created: '2026-09-01'
description: 'tZERO Technologies is a US financial-technology company building regulated infrastructure for tokenized real-world assets and digital securities. Through its SEC- and FINRA-regulated broker-dealer, Alternative Trading System (tZERO ATS, continuously operating since 2019), special purpose broker-dealer for digital custody, and SEC-registered transfer agent, tZERO covers the full lifecycle: capital formation and token issuance, secondary trading and market data, clearance and settlement, cap-table recordkeeping, corporate actions, dividends and proxy voting. Its developer surface — marketed as tZERO Connect — publishes two public OpenAPI 3.0.3 contracts (an Issuance & Secondary Markets REST API on gateway-web-api.tzero.com and an Institutional transfer-agent / tokenization / custody API on api.t0direct.com) alongside FIX 4.2 / 4.4 specifications for order entry, drop copy and market data.'
finops:
- has_sources: true
  method: derived
  name: tZERO Finops
  primary_unit: ''
  service_category: ''
  slug: tzero-finops
  template: true
image: https://tzero.com/api/sanity-assets/images/jpd7ydtd/pre-prod/bcb9e8e2a5c5bf41d9938781a368d92635b0923a-595x156.svg?w=1200&h=627&fit=crop&auto=format
layout: provider
modified: '2026-09-01'
name: tZERO
nav: Providers
network: true
overview: 'tZERO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Authorization API, Balance API, Bank Accounts API, and 26 more. Tagged areas include Company, Digital Securities, Tokenization, Capital Markets, and Trading.


  The tZERO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  tZERO''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: tZERO Plans Pricing
  plan_count: 0
  slug: tzero-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: tZERO Rate Limits
  slug: tzero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: tZERO API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 13
  slug: tzero-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 20.6
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.19
  coverage:
    artifact_dirs: 37
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 56.9
    developer_ergonomics: 57.6
    discoverability: 57.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tzero/tzero-2026-09-02T164703.png
security:
- kind: authentication
  name: tZERO Authentication
  slug: tzero-authentication
  summary_line: apiKey/http/refreshToken · 4 schemes
- kind: domain-security
  name: tZERO Domain Security
  slug: tzero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Authenticate against the tZERO API
  slug: tzero-authenticate
  url: https://artifacts.apis.io/tzero/skills/tzero-authenticate.md
- name: Declare dividends, corporate actions and votes on the tZERO Institutional API
  slug: tzero-institutional-corporate-actions
  url: https://artifacts.apis.io/tzero/skills/tzero-institutional-corporate-actions.md
- name: Invest in a tZERO primary offering
  slug: tzero-invest-in-offering
  url: https://artifacts.apis.io/tzero/skills/tzero-invest-in-offering.md
- name: Onboard an investor and clear KYC
  slug: tzero-onboard-investor
  url: https://artifacts.apis.io/tzero/skills/tzero-onboard-investor.md
- name: Trade on the tZERO ATS
  slug: tzero-trade-on-ats
  url: https://artifacts.apis.io/tzero/skills/tzero-trade-on-ats.md
slug: tzero
tags:
- Company
- Digital Securities
- Tokenization
- Capital Markets
- Trading
- Alternative Trading System
- Transfer Agent
- Custody
- Blockchain
- Financial Services
- Securities
- Market Data
- FIX Protocol
website: https://www.tzero.com/
---
