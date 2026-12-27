---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Provides programmatic access to Bloomberg's comprehensive financial data including pricing, reference data, fundamentals, and historical information. Content can be accessed via a REST API, SFTP, or n
  name: Bloomberg Data License API
  slug: bloomberg-data-license-api
- description: Desktop API enabling custom applications to access Bloomberg data and functionality programmatically through the Bloomberg Terminal. Supports development in C++, Java, C# (.NET), Python, and other lan
  name: Bloomberg API (BLPAPI)
  slug: bloomberg-api-blpapi
- description: Server-side API delivering the same real-time market data, historical data, premium reference data, and calculation tools available with the Bloomberg Terminal for seamless use in proprietary and Bloo
  name: Bloomberg SAPI (Server API)
  slug: bloomberg-sapi-server-api
- description: Real-time streaming market data feed providing access to 35 million instruments across all asset classes, aggregated from 330+ exchanges and 5,000+ contributors. Supports Bloomberg composite tickers a
  name: Bloomberg B-PIPE
  slug: bloomberg-b-pipe
- description: 'Provides programmatic access to Data License content with a combination of request-response and subscription-based services. Available content includes reference, pricing, regulatory, and alternative '
  name: Bloomberg Hypermedia API (HAPI)
  slug: bloomberg-hypermedia-api-hapi
- description: HTTP wrapper making the Bloomberg Open API available via HTTP and WebSockets, allowing clients to access reference and historical request/response data as well as make subscriptions for live data with
  name: Bloomberg HTTP API
  slug: bloomberg-http-api
- description: Enables synchronization of actions across third-party applications and the Bloomberg Terminal. Allows developers to initiate Bloomberg functions within external applications and synchronize with Bloom
  name: Bloomberg Terminal Connect API
  slug: bloomberg-terminal-connect-api
- description: Platform for building, connecting, and scaling third-party applications within the Bloomberg Terminal ecosystem. Developers can create extensions published and distributed to Bloomberg Terminal subscr
  name: Bloomberg App Portal
  slug: bloomberg-app-portal
- description: Fully managed, public cloud-based data management solution that brings Bloomberg data together in a centralized platform for easier and more consistent delivery to downstream systems.
  name: Bloomberg Data License Plus (DL+)
  slug: bloomberg-data-license-plus-dl
artifact_total: 36
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-professional-service/well-known/bloomberg-professional-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-professional-service-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-professional-service/well-known/bloomberg-professional-service-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-professional-service-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-professional-service/well-known/bloomberg-professional-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-professional-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-professional-service/hosts/bloomberg-professional-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-professional-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-professional-service/vendors/bloomberg-professional-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-professional-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-professional-service/packages/bloomberg-professional-service-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-professional-service-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-professional-service/security/bloomberg-professional-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-professional-service-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-professional-service/plans/bloomberg-professional-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-professional-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-professional-service/rate-limits/bloomberg-professional-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-professional-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-professional-service/finops/bloomberg-professional-service-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-professional-service-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bloomberg/blpapi-http/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bloomberg/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bloomberg/blpapi-http/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bloomberg/blpapi-http/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/bloomberg-professional-service/security/bloomberg-professional-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-professional-service-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/bloomberg-professional-service
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bloomberg.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bloomberg.com/professional/solutions/asset-management/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://bloomberg.github.io/blpapi-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/support/api-library/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bloomberg.com/professional/support/software-updates/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: other
  title: ''
  type: Resources
  url: https://bloomberg.github.io/
- group: other
  title: ''
  type: Resources
  url: https://www.bloomberg.com/professional/products/data/data-connectivity/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/notices/
- group: operate
  title: ''
  type: Contact
  url: https://www.bloomberg.com/professional/request-demo/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-professional-service/terms/bloomberg-professional-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-professional-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-professional-service/eligibility/bloomberg-professional-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-professional-service-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-professional-service/ai-preferences/bloomberg-professional-service-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-professional-service-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-professional-service/data-license/bloomberg-professional-service-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-professional-service-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com renders only a "Log In" link for its Data License/HAPI REST documentation and no OpenAPI, MCP or agent card is published anonymously (api.bloomberg.com/mcp answers 401); only the BLPAPI SDK reference on bloomberg.github.io is public, while www.bloomberg.com/professional answers our crawler with a robot challenge.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 200
    url: https://bloomberg.github.io/blpapi-docs/
  - status: 403
    url: https://www.bloomberg.com/professional/support/api-library/
  reason: customer-only-docs
  state: gated
created: 2024-01-20 00:00:00+00:00
description: Bloomberg Professional Service is a comprehensive financial data, news, and analytics platform serving investment professionals worldwide. It provides real-time and historical market data, trading capabilities, news, research, and analytical tools for financial markets.
features:
- Real-time and historical market data access
- Desktop API for Bloomberg Terminal integration
- Server-side API for enterprise applications
- B-PIPE low-latency streaming data feed
- Hypermedia API for Data License content
- HTTP/WebSocket wrapper for BLPAPI
- Terminal Connect for third-party app synchronization
- App Portal for Terminal ecosystem extensions
finops:
- has_sources: false
  method: generated
  name: Bloomberg Professional Service Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-professional-service-finops
  template: true
image: https://www.bloomberg.com/company/press/wp-content/uploads/sites/40/2018/02/Bloomberg_Logo_2018.png
integrations:
- Bloomberg Terminal
- AWS
- Microsoft Azure
- Python
- Java
- C++ / .NET
- Node.js
- Haskell
layout: provider
modified: '2026-09-16'
name: Bloomberg Professional Service
nav: Providers
network: true
overview: 'Bloomberg Professional Service is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Cloud, Data Management, Enterprise, and Financial Services.


  Bloomberg Professional Service''s developer surface includes developer portal, documentation, support, and 33 more developer resources.'
plans:
- name: Bloomberg Professional Service Plans Pricing
  plan_count: 3
  slug: bloomberg-professional-service-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Bloomberg Professional Service Rate Limits
  slug: bloomberg-professional-service-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    - against: base
      contribution: 0.88
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 39.5
    discoverability: 82.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 33.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-professional-service/bloomberg-professional-service-2026-06-20T173510.png
security:
- kind: domain-security
  name: Bloomberg Professional Service Domain Security
  slug: bloomberg-professional-service-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Professional Service Vulnerability Disclosure
  slug: bloomberg-professional-service-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-professional-service
tags:
- Analytics
- Cloud
- Data Management
- Enterprise
- Financial Services
- Market Data
- Open Source
- Real-Time Data
- Trading
use_cases:
- Algorithmic and quantitative trading
- Portfolio management and risk analysis
- Financial data integration and reporting
- Real-time market data distribution
- Custom Terminal application development
- Enterprise data management and analytics
website: https://bloomberg.com
---
