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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The service gateway behind NEXT''s ATLAS transportation management system and its shipper, carrier and managed-carrier portals. Twenty-nine service paths were enumerated from the ATLAS web application '
  name: NEXT ATLAS Platform API
  slug: next-atlas-platform-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://nexttrucking.com/
- group: company
  title: ''
  type: About
  url: https://nexttrucking.com/company/
- group: operate
  title: ''
  type: Support
  url: https://nexttrucking.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://nexttrucking.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nexttrucking.com/feed/
- group: company
  title: ''
  type: Press
  url: https://nexttrucking.com/press/
- group: start
  title: ''
  type: SignUp
  url: https://nexttrucking.com/sign-up-hub/
- group: start
  title: ''
  type: Login
  url: https://app.nexttrucking.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexttrucking.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexttrucking.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NextDeveloperTeam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/next-trucking
- group: auth
  href: https://artifacts.apis.io/next-trucking/authentication/next-trucking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/next-trucking-authentication.yml
- group: auth
  href: https://artifacts.apis.io/next-trucking/scopes/next-trucking-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/next-trucking-scopes.yml
- group: agent
  href: https://artifacts.apis.io/next-trucking/well-known/next-trucking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/next-trucking-well-known.yml
- group: design
  href: https://artifacts.apis.io/next-trucking/conformance/next-trucking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/next-trucking-conformance.yml
- group: design
  href: https://artifacts.apis.io/next-trucking/lifecycle/next-trucking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/next-trucking-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/next-trucking/security/next-trucking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/next-trucking-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/next-trucking/plans/next-trucking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/next-trucking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/next-trucking/rate-limits/next-trucking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/next-trucking-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/next-trucking/llms/next-trucking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/next-trucking-llms.txt
- group: commercial
  href: https://artifacts.apis.io/next-trucking/terms/next-trucking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/next-trucking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/next-trucking/privacy/next-trucking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/next-trucking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/next-trucking/eligibility/next-trucking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/next-trucking-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/next-trucking/ai-preferences/next-trucking-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/next-trucking-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/next-trucking/data-license/next-trucking-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/next-trucking-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: NEXT's ATLAS service gateway is live and serves the springdoc Swagger UI shell for 22 services, but the OpenAPI documents that UI is configured to load (/<service>/v3/api-docs) are unrouted at the gateway and every service path returns nginx "401 Authorization Required" to an anonymous caller, so the contract is generated and then withheld behind a shipper/carrier agreement.
  evidence:
  - status: 200
    url: https://svcs.us-west-2.prod.aws.nexttrucking.com/shippers/swagger-ui/index.html
  - status: 404
    url: https://svcs.us-west-2.prod.aws.nexttrucking.com/shippers/v3/api-docs
  - status: 401
    url: https://svcs.us-west-2.prod.aws.nexttrucking.com/shippers
  - status: 404
    url: https://nexttrucking.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: 'NEXT Trucking (branded "NEXT") is a FreightTech company founded in 2015 and headquartered in the Los Angeles area, operating a digital freight marketplace focused on drayage at the Ports of Los Angeles and Long Beach, plus transloading, full-truckload over-the-road and expedited (NEXTpedited) service. Its technology core is ATLAS, a proprietary transportation management system that carries a container from delivery-order ingestion through job creation, dispatch, billing and payout, and that connects shippers, carriers, terminals, yards and chassis providers. The company markets EDI and API connectivity alongside its shipper/carrier portals and driver mobile apps, but publishes no developer portal, no API reference and no machine-readable contract: its service gateway answers every anonymous request with HTTP 401. NEXT was acquired by Chicago-based digital freight broker CDL 1000 in February 2024; the nexttrucking.com brand, marketplace and applications remain live. Backers
  before the acquisition included Sequoia Capital, Brookfield Growth, GLP Capital and Mucker Capital.'
image: https://nexttrucking.com/wp-content/uploads/2023/04/NEXT.svg
layout: provider
modified: '2026-08-26'
name: NEXT Trucking
nav: Providers
network: true
overview: 'NEXT Trucking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Trucking, and Drayage.


  NEXT Trucking''s developer surface includes support, engineering blog, signup flow, authentication, and 22 more developer resources.'
plans:
- name: NEXT Trucking Plans Pricing
  plan_count: 0
  slug: next-trucking-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: NEXT Trucking Rate Limits
  slug: next-trucking-rate-limits
scopes:
- name: NEXT Trucking Scopes
  scope_count: 14
  slug: next-trucking-scopes
  summary_line: 14 scopes · authorization_code/client_credentials
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/next-trucking/next-trucking-2026-09-02T150750.png
security:
- kind: authentication
  name: NEXT Trucking Authentication
  slug: next-trucking-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: NEXT Trucking Domain Security
  slug: next-trucking-domain-security
  summary_line: TLSv1.3 · DMARC
slug: next-trucking
tags:
- Company
- Logistics
- Freight
- Trucking
- Drayage
- Supply Chain
- Transportation
- Marketplace
- Transportation Management
- Shipping
website: https://nexttrucking.com/
---
