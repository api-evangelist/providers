---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/globacap/security/globacap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globacap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globacap.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.apexgroup.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globacap.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globacap.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Globacap
- group: operate
  title: ''
  type: Support
  url: https://knowledge.globacap.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.globacap.com/
- group: auth
  href: https://artifacts.apis.io/globacap/security/globacap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/globacap-trust-center.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/globacap-stock
- group: agent
  href: https://artifacts.apis.io/globacap/well-known/globacap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globacap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/globacap/authentication/globacap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globacap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/globacap/scopes/globacap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/globacap-scopes.yml
- group: design
  href: https://artifacts.apis.io/globacap/conformance/globacap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/globacap-conformance.yml
- group: design
  href: https://artifacts.apis.io/globacap/lifecycle/globacap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/globacap-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/globacap/plans/globacap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globacap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/globacap/rate-limits/globacap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/globacap-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/globacap/llms/globacap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globacap-llms.txt
- group: other
  href: https://artifacts.apis.io/globacap/privacy/globacap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/globacap-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: Globacap sells private-markets workflow SaaS to institutions and has never run a developer program — api./developer./docs.globacap.com are all NXDOMAIN and absent from the Wayback index — and since the Apex Group acquisition globacap.com has collapsed to a single acquisition-announcement page that returns an S3 AccessDenied on every product, news and /llms.txt path.
  evidence:
  - status: 403
    url: https://globacap.com/products/register/
  - status: 403
    url: https://globacap.com/llms.txt
  - status: 401
    url: https://investor.globacap.com/api/graphql
  - status: 302
    url: https://globacap.zendesk.com/api/v2/help_center/en-gb/categories.json
  - status: 200
    url: https://login.globacap.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Globacap is a London-based private capital markets technology company, founded in 2017, that builds workflow-automation software-as-a-service for issuance, share register management, ongoing administration, transferability and settlement of private securities. Its platform is used by securities exchanges, securities firms, private banks and asset managers to run primary placements and secondary liquidity events, and the company states its technology has supported 200+ primary placements, matched and settled $800m+ of secondaries and administered $30bn+ in private markets assets. Globacap operates an FCA-regulated UK entity and a US-registered broker-dealer and alternative trading system. In November 2025 Apex Group agreed to acquire the company; the change of control completed in early 2026 and Globacap technology now sits inside Apex Group's digital/tokenisation initiative alongside Tokeny. As of this profile the public globacap.com site has been reduced to a single acquisition
  announcement page and Globacap publishes no public developer program, API reference or machine-readable API contract.
image: https://globacap.com/globacap-logo.svg
layout: provider
modified: '2026-08-22'
name: Globacap
nav: Providers
network: true
overview: 'Globacap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Capital Markets, Capital Markets, Securities, and Financial Services.


  Globacap''s developer surface includes support, authentication, and 17 more developer resources.'
plans:
- name: Globacap Plans Pricing
  plan_count: 0
  slug: globacap-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Globacap Rate Limits
  slug: globacap-rate-limits
scopes:
- name: Globacap Scopes
  scope_count: 6
  slug: globacap-scopes
  summary_line: 6 scopes · authorization_code
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 15.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globacap/globacap-2026-09-02T145609.png
security:
- kind: authentication
  name: Globacap Authentication
  slug: globacap-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Globacap Domain Security
  slug: globacap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Globacap Trust Center
  slug: globacap-trust-center
  summary_line: trust center published
slug: globacap
tags:
- Company
- Private Capital Markets
- Capital Markets
- Securities
- Financial Services
- Fintech
- Tokenization
- Share Register
- Secondary Market
- United Kingdom
website: https://globacap.com/
---
