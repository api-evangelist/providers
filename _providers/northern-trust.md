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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The Custody API in the Northern Trust API Store gives institutional clients programmatic access to global custody data — holdings, positions, safekept assets, settlements, and account-level custody in
  name: Northern Trust Custody API
  slug: custody-api
- description: The Fund Accounting API exposes Northern Trust's fund accounting and net asset value (NAV) servicing data to institutional and fund clients — book of record accounting, valuations, income, expenses, a
  name: Northern Trust Fund Accounting API
  slug: fund-accounting-api
- description: The Transfer Agency API provides programmatic access to Northern Trust's transfer agency servicing — shareholder registers, investor transactions, subscriptions and redemptions, dealing, and related t
  name: Northern Trust Transfer Agency API
  slug: transfer-agency-api
- description: The Middle Office API surfaces Northern Trust's whole-office and middle-office outsourcing data — trade lifecycle, post-trade processing, position keeping, reconciliation, and investment operations da
  name: Northern Trust Middle Office API
  slug: middle-office-api
- description: The Data Management API delivers consolidated investment and reference data from Northern Trust's data services — investment book of record, aggregated holdings, reference and market data, and cross-d
  name: Northern Trust Data Management API
  slug: data-management-api
- description: The Risk and Performance API exposes Northern Trust's investment risk and performance measurement data — performance returns, attribution, benchmarks, and risk analytics produced by the firm's perform
  name: Northern Trust Risk and Performance API
  slug: risk-and-performance-api
- description: The Event Notification service in the Northern Trust API Store lets registered clients subscribe to and receive asynchronous notifications about events across their custody and servicing data — a webh
  name: Northern Trust Event Notification API
  slug: event-notification-api
artifact_total: 11
asyncapis:
- description: ''
  name: Northern Trust Event Notification Webhooks
  slug: northern-trust-event-notification-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.northerntrust.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ntrs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ntrs.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ntrs.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.ntrs.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://developer.ntrs.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ntrs.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.ntrs.com/global-privacy-standards
- group: company
  title: ''
  type: Blog
  url: https://www.northerntrust.com/united-states/insights-research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/northern-trust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/northern-trust
- group: auth
  href: https://artifacts.apis.io/northern-trust/security/northern-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northern-trust-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/northern-trust/authentication/northern-trust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northern-trust-authentication.yml
- group: auth
  href: https://artifacts.apis.io/northern-trust/scopes/northern-trust-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/northern-trust-scopes.yml
- group: design
  href: https://artifacts.apis.io/northern-trust/conformance/northern-trust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northern-trust-conformance.yml
- group: agent
  href: https://artifacts.apis.io/northern-trust/well-known/northern-trust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northern-trust-well-known.yml
- group: design
  href: https://artifacts.apis.io/northern-trust/lifecycle/northern-trust-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northern-trust-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/northern-trust/conventions/northern-trust-conventions.yml
  title: ''
  type: Conventions
  url: conventions/northern-trust-conventions.yml
- group: agent
  href: https://artifacts.apis.io/northern-trust/llms/northern-trust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northern-trust-llms.txt
- group: commercial
  href: https://artifacts.apis.io/northern-trust/terms/northern-trust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/northern-trust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/northern-trust/eligibility/northern-trust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/northern-trust-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/northern-trust/data-license/northern-trust-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/northern-trust-data-license.yml
created: '2026-03-21'
description: 'Northern Trust is a Fortune 500 global financial services firm providing asset servicing, asset management, wealth management, and banking to corporations, institutions, family offices, and individuals worldwide. Its first-party developer program, the Northern Trust API Store at developer.ntrs.com, exposes asset-servicing capabilities as REST APIs across custody, fund accounting, transfer agency, middle office, data management, and risk and performance, plus an event-notification service. The catalog is a partner/registration surface: browsing product domains is public, but API reference specifications (downloadable as spec.json) and live access sit behind Okta-based OIDC login. Northern Trust does not publish a public consumer open-banking API; retail account connectivity is reached indirectly through data aggregators.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northern-trust.png
layout: provider
modified: '2026-07-23'
name: Northern Trust
nav: Providers
network: true
overview: 'Northern Trust is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Banking, Wealth Management, Asset Servicing, and Asset Management.


  The Northern Trust catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Northern Trust''s developer surface includes documentation, getting-started guide, signup flow, support, engineering blog, authentication, and 16 more developer resources.'
press:
- date: ''
  title: 'Stewardship in Focus: Artificial Intelligence'
  url: https://www.northerntrust.com/content/dam/northerntrust/pws/nt/documents/asset-management/stewardship-in-focus-artificial-intelligence.pdf
- date: ''
  title: Party Like It's 2026 | The View from Here
  url: https://www.northerntrust.com/japan/insights-research/2026/the-view-from-here/party-like-its-2026
- date: ''
  title: AI's Evolution in Financial Services and Its Impact on the ...
  url: https://www.northerntrust.com/united-states/insights-research/2025/asset-servicing/ai-evolution-financial-services-impact-on-future
- date: ''
  title: Northern Trust Asset Management Forecasts AI-Driven ...
  url: https://www.businesswire.com/news/home/20260114204324/en/Northern-Trust-Asset-Management-Forecasts-AI-Driven-Strength-in-Private-Markets-United-States-Japan-and-Australia-to-Lead-Equity-Returns-over-Next-Decade
- date: ''
  title: Uncovering Alpha In The Networked Economy
  url: https://www.northerntrust.com/content/dam/northerntrust/pws/nt/documents/asset-management/uncovering-alpha-in-the-networked-economy.pdf
random_paper: 23
scopes:
- name: Northern Trust Scopes
  scope_count: 10
  slug: northern-trust-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 20.4
      score: 22.1
      weight: 0.15
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 12.8
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northern-trust/northern-trust-2026-06-20T190416.png
security:
- kind: authentication
  name: Northern Trust Authentication
  slug: northern-trust-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Northern Trust Domain Security
  slug: northern-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northern-trust
tags:
- Fortune 500
- Banking
- Wealth Management
- Asset Servicing
- Asset Management
- Financial Services
- United States
website: https://www.northerntrust.com
---
