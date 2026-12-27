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
- description: The OpenID Connect / OAuth 2.0 authorization server that authenticates E.ON Next customers into the online account and mobile app. It is an Auth0-hosted E.ON group CIAM tenant (certificate CN eon-next
  name: E.ON Next Customer Identity (OpenID Connect)
  slug: identity
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/eon-next/well-known/eon-next-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eon-next-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eon-next/well-known/eon-next-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eon-next-security.txt
- group: auth
  href: https://artifacts.apis.io/eon-next/authentication/eon-next-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eon-next-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eon-next/scopes/eon-next-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eon-next-scopes.yml
- group: design
  href: https://artifacts.apis.io/eon-next/conformance/eon-next-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eon-next-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eon-next/llms/eon-next-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eon-next-llms.txt
- group: auth
  href: https://artifacts.apis.io/eon-next/security/eon-next-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eon-next-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.eonnext.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/eon-next/security/eon-next-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eon-next-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eonnext.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/e-on-next
- group: company
  title: ''
  type: Blog
  url: https://www.eonnext.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.eonnext.com/help
- group: operate
  title: ''
  type: Forum
  url: https://community.eonnext.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eonnext.com/tariffs
- group: company
  title: ''
  type: About
  url: https://www.eonnext.com/about
- group: start
  title: ''
  type: Login
  url: https://www.eonnext.com/dashboard/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eonnext.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eonnext.com/privacy
- group: commercial
  href: https://artifacts.apis.io/eon-next/terms/eon-next-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eon-next-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eon-next/eligibility/eon-next-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eon-next-eligibility.yml
created: '2026-07-27'
description: 'E.ON Next Energy Limited is the United Kingdom retail supply arm of the E.ON Group, formed after E.ON''s 2019 acquisition of npower and serving roughly five million British households and small businesses with electricity, gas, smart meters, solar, home batteries, heat pumps and EV charging tariffs. It sits at the retail end of the GB energy value chain — buying wholesale, settling through Elexon, reading SMETS2 smart meters over the licensed Smart DCC network, and billing the customer — and it runs its entire operation on Kraken, the API-first, GraphQL-based energy operating system licensed from Kraken Technologies (Octopus Energy Group), onto which 5.8 million customers were migrated between June 2020 and June 2022. Its API posture is the exact opposite of its platform''s reputation: the Kraken architecture underneath is API-first, but almost nothing is published outward. There is no developer portal, no API documentation, no OpenAPI, and no third-party route to a customer''s
  usage or billing data; developer.eonnext.com and docs.eonnext.com do not resolve, and both api.eonnext.com and data.eonnext.com answer every path with an unauthenticated AWS API Gateway 403 "Missing Authentication Token". The one machine-readable contract E.ON Next does publish is its customer identity layer — auth.eonnext.com, an Auth0 CIAM tenant, serves a complete anonymous OpenID Connect / RFC 8414 discovery document and JWKS — which describes how a customer signs in, not how a developer gets access. Britain mandated the metering infrastructure, not the data right: E.ON Next is bound by the Smart Energy Code and the DCC, which is live and implemented, but no consumer data-portability mandate equivalent to Australia''s CDR or Ontario''s Green Button applies to it, and none of the open GB market data (NESO Carbon Intensity, Elexon BSC, DNO open-data portals) originates here. Consumer data is closed, market data is published by other parties, and the only public contract is identity.'
image: https://images.ctfassets.net/fxmb2pqc184n/5oYVaG0Ukc9ErXnwbIcXe8/c18e22523f4b37a96b9b41997100ad8c/social-logo.png
layout: provider
modified: '2026-07-27'
name: E.ON Next
nav: Providers
network: true
overview: 'E.ON Next is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  E.ON Next''s developer surface includes authentication, engineering blog, support, pricing, and 17 more developer resources.'
random_paper: 14
scopes:
- name: E.ON Next Scopes
  scope_count: 14
  slug: eon-next-scopes
  summary_line: 14 scopes · authorizationCode/implicit/clientCredentials/deviceCode
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.2
      score: 30.8
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eon-next/eon-next-2026-08-07T164948.png
security:
- kind: authentication
  name: E.ON Next Authentication
  slug: eon-next-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: E.ON Next Domain Security
  slug: eon-next-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: E.ON Next Vulnerability Disclosure
  slug: eon-next-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: eon-next
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Energy Retail
- Kraken
- Solar
- EV Charging
- Identity
website: https://www.eonnext.com/
---
