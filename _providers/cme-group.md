---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: A set of JSON RESTful web service APIs that provide access to product and instrument reference data for CME Group, BrokerTec, EBS, hosted partners, and CME Group-cleared markets. Supports OAuth-secure
  name: CME Reference Data API
  slug: cme-reference-data-api
- description: Real-time market data API delivering futures and options price, volume, and open-interest information across CME Group markets. Available via REST and WebSocket on a monthly subscription basis from th
  name: Real-Time Futures and Options Data API
  slug: real-time-futures-options-api
- description: JSON-over-REST API delivering CME Term SOFR Reference Rates - the IOSCO-compliant forward-looking term Secured Overnight Financing Rate at 1-month, 3-month, 6-month, and 12-month tenors - with real-ti
  name: CME Term SOFR API
  slug: cme-term-sofr-api
- description: 'REST API exposing the data behind the CME FedWatch Tool: market-implied probabilities of FOMC rate-change decisions derived from 30-Day Fed Funds futures pricing.'
  name: CME FedWatch API
  slug: fedwatch-api
- description: REST API delivering CME-calculated option Greeks (delta, gamma, vega, theta, rho) and implied volatility surfaces for CME Group options markets. JSON payloads accessed via the Data Services self-servi
  name: Greeks and Implied Volatility API
  slug: greeks-iv-api
- description: JSON-over-REST API delivering the CME-administered EUR/USD Cross Currency Basis Index with real-time updates and full history.
  name: EUR/USD Cross Currency Basis Index API
  slug: eurusd-basis-api
- description: The CME ClearPort API enables electronic submission of bilaterally negotiated OTC trades for clearing through CME ClearPort. Used by brokers, exchanges, and trading systems to automate trade submissio
  name: CME ClearPort API
  slug: cme-clearport-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/cme-group/hosts/cme-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cme-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/cme-group/integrations/cme-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cme-group-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cme-group/vendors/cme-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cme-group-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/cme-group/plans/cme-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cme-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cme-group/rate-limits/cme-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cme-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cme-group/finops/cme-group-finops.yml
  title: ''
  type: FinOps
  url: finops/cme-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/cme-group/security/cme-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cme-group-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CMEGroupPublic
- group: build
  href: https://artifacts.apis.io/cme-group/packages/cme-group-packages.yml
  title: ''
  type: Packages
  url: packages/cme-group-packages.yml
- group: build
  href: https://artifacts.apis.io/cme-group/packages/cme-group-packages.yml
  title: ''
  type: SDKs
  url: packages/cme-group-packages.yml
- group: agent
  href: https://artifacts.apis.io/cme-group/well-known/cme-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cme-group-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cme-group/authentication/cme-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cme-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cme-group/scopes/cme-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cme-group-scopes.yml
- group: design
  href: https://artifacts.apis.io/cme-group/errors/cme-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cme-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cme-group/conventions/cme-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cme-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/cme-group/lifecycle/cme-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cme-group-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cme-group/changelog/cme-group-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cme-group-changelog.yml
- group: start
  href: https://artifacts.apis.io/cme-group/sandbox/cme-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cme-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cme-group/conformance/cme-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cme-group-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cme-group/security/cme-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cme-group-vulnerability-disclosure.yml
- group: auth
  title: CME Group Vulnerability Disclosure Program (HackerOne)
  type: Security
  url: https://hackerone.com/cmegroup
- group: docs
  title: CME Group Client Systems Wiki API Reference
  type: APIReference
  url: https://cmegroupclientsite.atlassian.net/wiki/display/EPICSANDBOX
- group: start
  title: CME Group Login Registration
  type: SignUp
  url: https://login.cmegroup.com/sso/register/
- group: company
  title: CME Group Website
  type: Website
  url: https://www.cmegroup.com
- group: start
  title: Market Data APIs
  type: Portal
  url: https://www.cmegroup.com/market-data/market-data-api.html
- group: start
  title: CME Data Services Portal
  type: Portal
  url: https://dataservices.cmegroup.com/pages/CME-Data-Via-API
- group: docs
  title: CME Group Client Systems Wiki
  type: Documentation
  url: https://cmegroupclientsite.atlassian.net/wiki/display/EPICSANDBOX
- group: start
  title: Onboarding CME Group Cloud-Based Market Data APIs
  type: GettingStarted
  url: https://www.cmegroup.com/tools-information/webhelp/data-services-portal/Content/Onboarding%20CME%20Group%20Cloud-Based%20Market%20Data%20APIs.html
- group: company
  title: Markets
  type: About
  url: https://www.cmegroup.com/markets.html
- group: company
  title: About CME Group
  type: About
  url: https://www.cmegroup.com/company/about-us.html
- group: operate
  title: Contact Us
  type: Support
  url: https://www.cmegroup.com/contact-us.html
- group: commercial
  title: Disclaimer
  type: TermsOfService
  url: https://www.cmegroup.com/disclaimer.html
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.cmegroup.com/privacy-policy.html
- group: company
  title: OpenMarkets Blog
  type: Blog
  url: https://www.cmegroup.com/openmarkets.html
- group: other
  title: CME Group on X
  type: X
  url: https://twitter.com/CMEGroup
- group: company
  title: CME Group on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/cme-group/
created: '2026-03-23'
description: CME Group is the world's largest derivatives exchange and operator of the CME, CBOT, NYMEX, and COMEX markets, offering futures and options across interest rates, equity indexes, foreign exchange, energy, agricultural products, and metals. CME Group exposes a portfolio of REST and streaming APIs through its Data Services Portal - including CME Reference Data API, Real-Time Futures and Options Data API, CME Term SOFR API, FedWatch API, Greeks and Implied Volatility API, EUR/USD Cross Currency Basis Index API, the CME ClearPort API for OTC trade submission, and iLink/MDP 3.0 connectivity to CME Globex for execution and market data.
finops:
- has_sources: true
  method: generated
  name: CME Group Finops
  primary_unit: ''
  service_category: Market Data / Exchange Connectivity
  slug: cme-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cme-group.png
layout: provider
modified: '2026-07-22'
name: CME Group
nav: Providers
network: true
overview: 'CME Group is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Capital Markets, Derivatives, Exchange, Financial Markets, and Futures.


  CME Group''s developer surface includes authentication, changelog, sandbox, API reference, signup flow, developer portal, documentation, and 29 more developer resources.'
plans:
- name: CME Group Plans Pricing
  plan_count: 3
  slug: cme-group-plans-pricing
press:
- date: ''
  title: Market data policy education center
  url: https://www.cmegroup.com/market-data/license-data/market-data-policy-education-center.html
- date: ''
  title: 'CME Group''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/cme-group-ai-strategy-analysis-of-dominance-in-financial-ai-commodities/
- date: ''
  title: CME Group and Silicon Data Launch Compute Futures ...
  url: https://www.linkedin.com/posts/carmenrli_today-were-announcing-that-cme-group-and-activity-7460040679461679106-zsyL
- date: ''
  title: CME Group and Google Cloud Announce New Chicago ...
  url: https://www.cmegroup.com/media-room/press-releases/2024/6/26/cme_group_and_googlecloudannouncenewchicagoareaprivatecloudregio.html
- date: ''
  title: CME Group and Silicon Data Partner to Launch First ...
  url: https://www.prnewswire.com/news-releases/cme-group-and-silicon-data-partner-to-launch-first-compute-futures-302769215.html
random_paper: 31
rate_limits:
- limit_count: 3
  name: CME Group Rate Limits
  slug: cme-group-rate-limits
scopes:
- name: CME Group Scopes
  scope_count: 5
  slug: cme-group-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 20.6
      score: 51.4
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.46
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 38.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 51.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cme-group/cme-group-2026-06-20T174629.png
security:
- kind: authentication
  name: CME Group Authentication
  slug: cme-group-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CME Group Domain Security
  slug: cme-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CME Group Vulnerability Disclosure
  slug: cme-group-vulnerability-disclosure
  summary_line: Hackerone · security.txt
slug: cme-group
tags:
- Capital Markets
- Derivatives
- Exchange
- Financial Markets
- Futures
- Market Data
- Options
- Reference Data
- Trading
- Fortune 1000
website: https://www.cmegroup.com
---
