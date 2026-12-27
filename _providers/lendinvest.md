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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.lendinvest.com
- group: company
  title: ''
  type: Blog
  url: https://www.lendinvest.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.lendinvest.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://customerportal.lendinvest.com/s/brokerregistrationform
- group: start
  title: ''
  type: Login
  url: https://customerportal.lendinvest.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendinvest.com/terms-and-conditions/user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendinvest.com/terms-and-conditions/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lend-invest
- group: build
  href: https://artifacts.apis.io/lendinvest/packages/lendinvest-packages.yml
  title: ''
  type: Packages
  url: packages/lendinvest-packages.yml
- group: agent
  href: https://artifacts.apis.io/lendinvest/well-known/lendinvest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lendinvest-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lendinvest/authentication/lendinvest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lendinvest-authentication.yml
- group: other
  href: https://artifacts.apis.io/lendinvest/well-known/lendinvest-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/lendinvest-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/lendinvest/scopes/lendinvest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lendinvest-scopes.yml
- group: design
  href: https://artifacts.apis.io/lendinvest/conformance/lendinvest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lendinvest-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lendinvest/security/lendinvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendinvest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lendinvest/llms/lendinvest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendinvest-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lendinvest/terms/lendinvest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lendinvest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lendinvest/privacy/lendinvest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lendinvest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lendinvest/eligibility/lendinvest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lendinvest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lendinvest/ai-preferences/lendinvest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lendinvest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lendinvest/data-license/lendinvest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lendinvest-data-license.yml
created: '2026-07-17'
description: LendInvest is a London-based fintech property finance platform and mortgage lender, founded in 2013 after spinning out of Montello Bridging Finance, and listed on the London Stock Exchange AIM market under the ticker LINV since July 2021. It originates and services short-term bridging finance, property development finance, buy-to-let and residential mortgages for UK intermediaries, brokers, property developers, landlords and investors, and runs a parallel capital business that lets individual, corporate and institutional investors put money into secured UK property loans. The company distributes almost entirely through mortgage intermediaries via its Mortgages Portal, and was the first UK fintech to securitise its own buy-to-let loan book. LendInvest publishes no public developer API, developer portal or SDKs; its broker and borrower integrations run through hosted portals rather than a documented public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lendinvest.png
layout: provider
modified: '2026-07-19'
name: LendInvest
nav: Providers
network: true
overview: 'LendInvest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Mortgage, and Property Finance.


  LendInvest''s developer surface includes engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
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
  previous_composite: 22.7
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
screenshot: https://apis.io/screenshots/lendinvest/lendinvest-2026-07-25T224903.png
security:
- kind: authentication
  name: LendInvest Authentication
  slug: lendinvest-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LendInvest Domain Security
  slug: lendinvest-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lendinvest
tags:
- Company
- Fintech
- Lending
- Mortgage
- Property Finance
- Real Estate
- Financial Services
- United Kingdom
website: https://www.lendinvest.com
---
