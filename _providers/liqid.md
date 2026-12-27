---
access_model:
  confidence: high
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/liqid/security/liqid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liqid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liqid/security/liqid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liqid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liqid.de/
- group: start
  title: ''
  type: SignUp
  url: https://www.liqid.de/kunde-werden
- group: start
  title: ''
  type: Login
  url: https://authentication.liqid.de/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liqid.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liqid.de/ueber-uns/impressum
- group: operate
  title: ''
  type: Support
  url: https://www.liqid.de/ueber-uns/kontakt
- group: company
  title: ''
  type: Blog
  url: https://www.liqid.de/wissen/liqid-smart-letter
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LIQIDTechnology
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liqid.de/loesungen/wealth-management/ueberblick
- group: agent
  href: https://artifacts.apis.io/liqid/well-known/liqid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liqid-well-known.yml
- group: auth
  href: https://artifacts.apis.io/liqid/well-known/liqid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liqid-security.txt
- group: auth
  href: https://artifacts.apis.io/liqid/security/liqid-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/liqid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liqid/authentication/liqid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liqid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liqid/scopes/liqid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liqid-scopes.yml
- group: design
  href: https://artifacts.apis.io/liqid/conformance/liqid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liqid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/liqid/conformance/liqid-conformance.yml
  title: ''
  type: Compliance
  url: conformance/liqid-conformance.yml
- group: design
  href: https://artifacts.apis.io/liqid/lifecycle/liqid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liqid-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/liqid/rate-limits/liqid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liqid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liqid/plans/liqid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liqid-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/liqid/packages/liqid-packages.yml
  title: ''
  type: Packages
  url: packages/liqid-packages.yml
- group: agent
  href: https://artifacts.apis.io/liqid/llms/liqid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liqid-llms.txt
- group: other
  href: https://artifacts.apis.io/liqid/privacy/liqid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liqid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liqid/compliance/liqid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liqid-compliance.yml
coverage:
  checked: '2026-08-25'
  detail: LIQID sells discretionary wealth management to private clients through a web dashboard and a mobile app and runs no developer program at all - developer.liqid.de and docs.liqid.de do not resolve, and its own backend api.liqid.de returns {"message":"unauthorized"} with HTTP 401 on every path probed except /health.
  evidence:
  - status: 401
    url: https://api.liqid.de/openapi.json
  - status: 200
    url: https://api.liqid.de/health
  - status: 404
    url: https://www.liqid.de/openapi.json
  - status: 404
    url: https://www.liqid.de/.well-known/api-catalog
  - status: 404
    url: https://www.liqid.de/.well-known/agent-card.json
  - status: 200
    url: https://www.liqid.de/.well-known/security.txt
  - status: 200
    url: https://authentication.liqid.de/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'LIQID Investments GmbH (Berlin, founded 2016) is one of Europe''s largest digital wealth managers, serving affluent private clients with more than EUR 4 billion in assets under management and 12,000+ customers. Through its regulated subsidiary LIQID Asset Management GmbH — a securities institution supervised by BaFin and the Deutsche Bundesbank — it offers digitally delivered discretionary portfolio management (LIQID Global, Global Future, Select and Income ETF strategies from EUR 100,000), cash management, and access to private markets: Private Markets NXT from EUR 20,000 and Private Equity PRO / Venture PRO from EUR 200,000 for semi-professional investors. Custody sits with V-Bank. LIQID delivers the product through a web dashboard and a mobile app, not through a public developer program: it publishes no OpenAPI, no developer portal and no SDKs. The public machine-readable surface it does serve is a security.txt pointing at a vulnerability disclosure policy and OpenID Connect
  discovery metadata for its Auth0-backed customer login; its own application API at api.liqid.de answers 401 on every path.'
image: https://cdn.prod.website-files.com/64ef741eda12a184cd3a1b42/69397469b5838bd712bbb8bb_LIQID-HOME_OpenGraph_1200x630_small.png
layout: provider
modified: '2026-08-25'
name: LIQID Investments
nav: Providers
network: true
overview: 'LIQID Investments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Investing, Financial Services, and Private Equity.


  LIQID Investments'' developer surface includes signup flow, support, engineering blog, pricing, authentication, and 20 more developer resources.'
plans:
- name: LIQID Investments Plans Pricing
  plan_count: 6
  slug: liqid-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: LIQID Investments Rate Limits
  slug: liqid-rate-limits
scopes:
- name: LIQID Investments Scopes
  scope_count: 14
  slug: liqid-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 34.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liqid/liqid-2026-09-02T150304.png
security:
- kind: authentication
  name: LIQID Investments Authentication
  slug: liqid-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: LIQID Investments Domain Security
  slug: liqid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LIQID Investments Vulnerability Disclosure
  slug: liqid-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LIQID Investments Trust Center
  slug: liqid-trust-center
  summary_line: BaFin / Deutsche Bundesbank supervision, B Corp certification, IVA-Zertifizierung, VuV membership
slug: liqid
tags:
- Company
- Wealth Management
- Investing
- Financial Services
- Private Equity
- Venture Capital
- Asset Management
- Fintech
- Germany
- BA Fin
website: https://www.liqid.de/
---
