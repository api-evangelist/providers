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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Cuvva''s fleet of public single-purpose service APIs — auth (OAuth 2.0), vehicle lookup, MOT status, motor-coverage quotes/policies, billing, promo, profile, upload, terms, notification and more. Most '
  name: Cuvva Services API
  slug: cuvva-services-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cuvva.com/news
- group: company
  title: ''
  type: Website
  url: https://www.cuvva.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/cuvva/docs
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cuvva/docs/tree/master/apis
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/cuvva/docs/tree/master/apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuvva
- group: operate
  title: ''
  type: Support
  url: https://support.cuvva.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cuvva.com/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cuvva.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.cuvva.com/en/articles/5907873-cuvva-s-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.cuvva.com/en/articles/5907862-cuvva-s-privacy-notice
- group: auth
  href: https://artifacts.apis.io/cuvva/authentication/cuvva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuvva-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cuvva/scopes/cuvva-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cuvva-scopes.yml
- group: build
  href: https://artifacts.apis.io/cuvva/packages/cuvva-packages.yml
  title: ''
  type: Packages
  url: packages/cuvva-packages.yml
- group: build
  href: https://artifacts.apis.io/cuvva/packages/cuvva-packages.yml
  title: ''
  type: SDKs
  url: packages/cuvva-packages.yml
- group: design
  href: https://artifacts.apis.io/cuvva/errors/cuvva-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cuvva-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cuvva/conventions/cuvva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuvva-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuvva/lifecycle/cuvva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuvva-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cuvva/conformance/cuvva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cuvva-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cuvva/security/cuvva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuvva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cuvva/security/cuvva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cuvva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cuvva/security/cuvva-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cuvva-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cuvva/llms/cuvva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuvva-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cuvva/terms/cuvva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuvva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuvva/privacy/cuvva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuvva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuvva/eligibility/cuvva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuvva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cuvva/ai-preferences/cuvva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cuvva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cuvva/data-license/cuvva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuvva-data-license.yml
created: '2026-07-17'
description: Cuvva is a UK insurtech that pioneered flexible, short-term car and van insurance sold entirely through its mobile apps. Founded in 2015 as the first app to sell temporary car insurance in the UK, it offers policies from one hour up to 28 days, learner-driver cover, drive-away cover for newly purchased vehicles, temporary van and motorhome insurance, and a rolling subscription product (formerly Flexi). Cuvva is FCA-authorised and has sold over 16 million policies to 1.7M+ drivers. Its engineering is built on a fleet of small single-purpose service APIs (auth, vehicle, MOT, motor-coverage, billing, promo, profile, upload, terms, notification and more), publicly documented on GitHub and secured with an in-house OAuth 2.0 implementation using JWT bearer tokens.
image: https://www.cuvva.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Cuvva
nav: Providers
network: true
overview: 'Cuvva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Car Insurance, and Financial Services.


  Cuvva''s developer surface includes engineering blog, documentation, API reference, support, authentication, and 23 more developer resources.'
random_paper: 29
scopes:
- name: Cuvva Scopes
  scope_count: 1
  slug: cuvva-scopes
  summary_line: 1 scope · authorizationCode/refreshToken
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 16.6
      score: 37.2
      weight: 0.15
    base: 30.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 33.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuvva/cuvva-2026-07-25T211014.png
security:
- kind: authentication
  name: Cuvva Authentication
  slug: cuvva-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Cuvva Domain Security
  slug: cuvva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cuvva Vulnerability Disclosure
  slug: cuvva-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: cuvva
tags:
- Company
- Insurance
- Insurtech
- Car Insurance
- Financial Services
- Mobile
- OAuth
- United Kingdom
- Authentication
website: https://www.cuvva.com
---
