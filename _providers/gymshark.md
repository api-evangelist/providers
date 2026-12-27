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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OpenID Connect / OAuth 2.0 authorization server Gymshark operates on its own domain at auth.gymshark.com (an Auth0 tenant) for Gymshark customer accounts across the web storefronts and the Gymshar
  name: Gymshark Identity (OpenID Connect)
  slug: gymshark-identity-openid-connect
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.gymshark.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gymshark.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.gymshark.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.gymshark.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gymshark.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gymshark.com/pages/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.gymshark.com/pages/cookie-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.gymshark.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.gymshark.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gymshark
- group: company
  title: ''
  type: Careers
  url: https://careers.gymshark.com/
- group: company
  title: ''
  type: About
  url: https://www.gymshark.com/pages/about-us
- group: other
  title: ''
  type: Sustainability
  url: https://www.gymshark.com/pages/sustainability
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/gymshark_stock/
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.gymshark.com/.well-known/openid-configuration
- group: agent
  href: https://artifacts.apis.io/gymshark/well-known/gymshark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gymshark-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gymshark/authentication/gymshark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gymshark-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gymshark/scopes/gymshark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gymshark-scopes.yml
- group: design
  href: https://artifacts.apis.io/gymshark/conformance/gymshark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gymshark-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gymshark/llms/gymshark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gymshark-llms.txt
- group: build
  href: https://artifacts.apis.io/gymshark/packages/gymshark-packages.yml
  title: ''
  type: Packages
  url: packages/gymshark-packages.yml
- group: auth
  href: https://artifacts.apis.io/gymshark/security/gymshark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gymshark-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gymshark/security/gymshark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gymshark-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/gymshark
- group: commercial
  href: https://artifacts.apis.io/gymshark/terms/gymshark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gymshark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gymshark/eligibility/gymshark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gymshark-eligibility.yml
created: '2026-08-04'
description: Gymshark is a British fitness apparel and accessories brand founded in 2012 in Birmingham, England, selling gym and workout clothing direct to consumers worldwide through gymshark.com, a set of regional storefronts (uk., eu., row., de., fr., ca., au. and others) and its Gymshark Shop and Gymshark Training mobile apps. The storefront runs on Shopify behind a headless Next.js/OpenNext front end deployed on AWS, and customer identity is handled by an Auth0 tenant Gymshark operates on its own domain at auth.gymshark.com. Gymshark publishes no public developer portal, no developer documentation and no public product API; the only publicly discoverable machine-readable contract on its own hosts is the OpenID Connect / OAuth 2.0 authorization-server metadata served from auth.gymshark.com. Its engineering team does publish open-source Go, JavaScript and Swift libraries under the github.com/gymshark organization, and it runs a public vulnerability disclosure program on HackerOne.
image: https://cdn.shopify.com/s/files/1/0098/8822/files/gymshark_social_banner_1200x1200.jpg?v=1549554764
layout: provider
modified: '2026-08-04'
name: Gymshark
nav: Providers
network: true
overview: 'Gymshark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Fitness.


  Gymshark''s developer surface includes engineering blog, support, signup flow, authentication, and 22 more developer resources.'
random_paper: 30
scopes:
- name: Gymshark Scopes
  scope_count: 14
  slug: gymshark-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/implicit/deviceCode
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 28.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 23.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gymshark/gymshark-2026-08-07T165908.png
security:
- kind: authentication
  name: Gymshark Authentication
  slug: gymshark-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Gymshark Domain Security
  slug: gymshark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gymshark Vulnerability Disclosure
  slug: gymshark-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: gymshark
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Fitness
- Consumer
- Direct to Consumer
- Identity
website: https://www.gymshark.com/
---
