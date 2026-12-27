---
access_model:
  confidence: medium
  label: Partner / merchant signup; no published API pricing or self-serve key issuance
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.groupon.com/developers/signup
  - plans/groupon-plans-pricing.yml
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Groupon''s own public API gateway. Live and Groupon-operated (responses carry x-brand: groupon and Envoy/GCP upstream headers), but gated: every path, including /v2/deals.json, /graphql and /.well-know'
  name: Groupon API
  slug: groupon-api
- description: 'REST contract for wellness, beauty and services booking systems. Groupon polls the partner''s system roughly every 60 minutes to cache merchants, services, staff and availability, performs a real-time '
  name: Groupon Bookable Appointments API
  slug: groupon-bookable-appointments-api
- description: REST contract connecting a tours, activities and attractions reservation system to Groupon's point of sale, covering availability, reservation creation and retrieval, cancellation and redemption. As w
  name: Groupon Tours and Attractions API
  slug: groupon-tours-and-attractions-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.groupon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.groupon.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.groupon.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.groupon.com/developers/api-reference
- group: start
  title: ''
  type: SignUp
  url: https://www.groupon.com/developers/signup
- group: operate
  title: ''
  type: Support
  url: https://www.groupon.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.groupon.com/legal/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.groupon.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/groupon-eng
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/groupon-eng
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groupon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/groupon
- group: agent
  href: https://artifacts.apis.io/groupon/llms/groupon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groupon-llms.txt
- group: other
  href: https://artifacts.apis.io/groupon/well-known/groupon-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/groupon-robots.txt
- group: auth
  href: https://artifacts.apis.io/groupon/authentication/groupon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groupon-authentication.yml
- group: design
  href: https://artifacts.apis.io/groupon/errors/groupon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groupon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groupon/conventions/groupon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groupon-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupon/lifecycle/groupon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groupon-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/groupon/packages/groupon-packages.yml
  title: ''
  type: Packages
  url: packages/groupon-packages.yml
- group: commercial
  href: https://artifacts.apis.io/groupon/plans/groupon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groupon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/groupon/rate-limits/groupon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groupon-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/groupon/conformance/groupon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/groupon/security/groupon-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/groupon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groupon/security/groupon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/groupon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groupon/security/groupon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/groupon/terms/groupon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groupon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groupon/privacy/groupon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groupon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groupon/eligibility/groupon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groupon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/groupon/data-license/groupon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/groupon-data-license.yml
created: '2026-03-24'
description: 'Groupon is a local-commerce marketplace, founded in Chicago in 2008, where people discover and book discounted experiences, services, goods and travel — things to do, food and drink, beauty and spas, health and fitness, home and auto services, retail goods, getaways and retailer coupons. Its developer surface is a partner and merchant integration programme rather than a public product API: the Groupon Developer Platform publishes REST contracts for Bookable Appointments, Tours and Attractions, Goods Marketplace inventory and point-of-sale redemption, which partner booking and reservation systems implement so Groupon can poll availability, create reservations and signal redemptions. A separate Groupon-operated API gateway runs at api.groupon.com and requires a client_id on every request. The Groupon Partner Network affiliate reporting APIs were permanently closed on 2022-06-15.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groupon.png
layout: provider
modified: '2026-09-04'
name: Groupon
nav: Providers
network: true
overview: 'Groupon is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Local Commerce, Marketplace, E-Commerce, and Deals.


  Groupon''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Groupon Plans Pricing
  plan_count: 0
  slug: groupon-plans-pricing
press:
- date: ''
  title: Groupon adds Amit Shah, forms board AI committee
  url: https://www.stocktitan.net/news/GRPN/groupon-launches-board-level-artificial-intelligence-committee-and-k5ofroarr4yj.html
- date: ''
  title: META_TITLE_QUOTE
  url: https://finance.yahoo.com/quote/GRPN/press-releases/
- date: ''
  title: Groupon, Inc. - Home
  url: https://investor.groupon.com/home/default.aspx
- date: ''
  title: Press Release Details
  url: https://investor.groupon.com/press-releases/press-release-details/2026/Groupon-Launches-Board-Level-Artificial-Intelligence-Committee-and-Appoints-Amit-Shah-to-Board-of-Directors/default.aspx
- date: ''
  title: Groupon, Inc. - Press Releases
  url: https://investor.groupon.com/press-releases/default.aspx
random_paper: 18
rate_limits:
- limit_count: 0
  name: Groupon Rate Limits
  slug: groupon-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupon/groupon-2026-06-20T182418.png
security:
- kind: authentication
  name: Groupon Authentication
  slug: groupon-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Groupon Domain Security
  slug: groupon-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Groupon Vulnerability Disclosure
  slug: groupon-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: groupon
tags:
- Fortune 1000
- Local Commerce
- Marketplace
- E-Commerce
- Deals
- Booking
- Reservations
- Travel
- Retail
website: https://www.groupon.com
---
