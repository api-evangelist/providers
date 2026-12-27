---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/marshmallow/security/marshmallow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marshmallow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marshmallow.com/
- group: company
  title: ''
  type: About
  url: https://www.marshmallow.com/our-story
- group: company
  title: ''
  type: Blog
  url: https://www.marshmallow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marshmallow-insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marshmallowltd
- group: other
  href: https://artifacts.apis.io/marshmallow/well-known/marshmallow-openid-configuration.json
  title: ''
  type: OpenIDConfiguration
  url: well-known/marshmallow-openid-configuration.json
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.marshmallow.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/marshmallow/authentication/marshmallow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marshmallow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marshmallow/scopes/marshmallow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/marshmallow-scopes.yml
- group: agent
  href: https://artifacts.apis.io/marshmallow/well-known/marshmallow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marshmallow-well-known.yml
- group: design
  href: https://artifacts.apis.io/marshmallow/conformance/marshmallow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marshmallow-conformance.yml
- group: build
  href: https://artifacts.apis.io/marshmallow/packages/marshmallow-packages.yml
  title: ''
  type: Packages
  url: packages/marshmallow-packages.yml
- group: design
  href: https://artifacts.apis.io/marshmallow/components/marshmallow-components.yml
  title: ''
  type: Components
  url: components/marshmallow-components.yml
- group: agent
  href: https://artifacts.apis.io/marshmallow/llms/marshmallow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marshmallow-llms.txt
- group: start
  title: ''
  type: CustomerPortal
  url: https://account.marshmallow.com/
- group: other
  title: ''
  type: Claims
  url: https://www.marshmallow.com/claims
- group: operate
  title: ''
  type: Support
  url: https://www.marshmallow.com/help
- group: auth
  title: ''
  type: Compliance
  url: https://www.marshmallow.com/solvency-and-financial-condition-report
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marshmallow.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marshmallow.com/terms-and-conditions
- group: other
  href: https://artifacts.apis.io/marshmallow/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/marshmallow/terms/marshmallow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marshmallow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marshmallow/privacy/marshmallow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marshmallow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marshmallow/compliance/marshmallow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/marshmallow-compliance.yml
- group: other
  href: https://artifacts.apis.io/marshmallow/eligibility/marshmallow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marshmallow-eligibility.yml
created: '2026-07-25'
description: 'Marshmallow is a London-headquartered UK insurtech founded in 2017 by twins Alexander and Oliver Kent-Braham with engineer David Goate, built around a single underserved segment: people who have recently moved to the United Kingdom. Traditional UK motor underwriters ignore overseas driving history and price newcomers punitively, so Marshmallow built its own pricing, fraud and underwriting models that consume global rather than only national driving data. It is one of the small number of UK insurtechs that owns the whole value chain rather than renting a carrier''s paper: Marshmallow Financial Services Limited distributes and is authorised and regulated by the Financial Conduct Authority (FRN 797672), Marshmallow Credit Services Limited holds a separate FCA authorisation (FRN 1024606) for its car-finance product, and Marshmallow Insurance Limited is an authorised insurance undertaking regulated by the Gibraltar Financial Services Commission that underwrites motor risk and files
  an annual Solvency and Financial Condition Report. Lines of business are private motor and telematics motor, van, home (buildings, contents and personal possessions) and car finance, sold direct-to-consumer through an app and web quote flow with offices in London and Budapest. The company reached unicorn valuation in 2021 and was ranked Europe''s second fastest-growing company by the Financial Times in 2023. Its API posture is honest and narrow: Marshmallow publishes NO public, self-serve developer portal and NO downloadable OpenAPI. There is no developer., developers. or api-docs surface; api.marshmallow.com and docs.marshmallow.com exist but return 403 to anonymous callers, and account.marshmallow.com / app.marshmallow.com are consumer login walls. The only anonymously reachable machine-readable artifact is an OpenID Connect discovery document at auth.marshmallow.com, which advertises authorization-code with PKCE, client-credentials, refresh-token and token-exchange grants, mTLS client
  authentication and certificate-bound tokens, and publishes only the openid scope — real OAuth infrastructure serving Marshmallow''s own apps and partners, with no public client registration. Marshmallow is therefore a technology-first insurer whose APIs are entirely internal and partner-gated, and no ACORD, AL3, ACORD XML or NGDS reference appears anywhere on its public properties.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Marshmallow
nav: Providers
network: true
overview: 'Marshmallow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Insurtech, Property and Casualty, and Auto Insurance.


  Marshmallow''s developer surface includes engineering blog, authentication, support, and 23 more developer resources.'
random_paper: 31
scopes:
- name: Marshmallow Scopes
  scope_count: 1
  slug: marshmallow-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials/refreshToken/tokenExchange
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 16.6
      score: 30.3
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marshmallow/marshmallow-2026-07-25T230257.png
security:
- kind: authentication
  name: Marshmallow Authentication
  slug: marshmallow-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Marshmallow Domain Security
  slug: marshmallow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marshmallow
tags:
- Insurance
- United Kingdom
- Insurtech
- Property and Casualty
- Auto Insurance
- Home Insurance
- Telematics
- Underwriting
- Claims
- Direct to Consumer
website: https://www.marshmallow.com/
---
