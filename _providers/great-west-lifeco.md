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
  - sandbox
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Listed in the public API catalog of the Empower developer portal, operated by Great-West Lifeco's U.S. retirement subsidiary Empower. Marked "production" and categorized "financial", it returns partic
  name: Empower Balance API
  slug: empower-balance-api
- description: The authorization API for Empower's API suite, listed as "production" in the public Empower developer portal catalog. It generates bearer access tokens used to authorize calls to the other Empower API
  name: Empower OAuth 2.0 API
  slug: empower-oauth-2-0-api
- description: The production API gateway of Canada Life, Great-West Lifeco's Canadian operating brand, at api.canadalife.com. It publishes no documentation, but it does serve a real OpenID Connect discovery documen
  name: Canada Life API Gateway (OAuth 2.0 / OpenID Connect)
  slug: canada-life-api-gateway
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/great-west-lifeco/lifecycle/great-west-lifeco-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/great-west-lifeco-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/great-west-lifeco/hosts/great-west-lifeco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/great-west-lifeco-hosts.yml
- group: other
  href: https://artifacts.apis.io/great-west-lifeco/vendors/great-west-lifeco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/great-west-lifeco-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.greatwestlifeco.com/global/leadership/dhvani-d-shah.html
- group: auth
  href: https://artifacts.apis.io/great-west-lifeco/security/great-west-lifeco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/great-west-lifeco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greatwestlifeco.com/
- group: company
  title: ''
  type: About
  url: https://www.greatwestlifeco.com/who-we-are/about-us.html
- group: company
  title: ''
  type: News
  url: https://www.greatwestlifeco.com/news-and-events/news.html
- group: start
  title: Empower Retirement Developer Portal (U.S. subsidiary)
  type: DeveloperPortal
  url: https://developer.empower.com/
- group: start
  title: Empower Retirement Developer Portal (U.S. subsidiary)
  type: Portal
  url: https://developer.empower.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.empower.com/docs/get-started
- group: docs
  title: Empower API catalog (reference documentation behind login)
  type: APIReference
  url: https://developer.empower.com/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.empower.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://developer.empower.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.empower.com/docs/status-and-maintenance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.empower.com/DevTerms
- group: start
  title: Empower developer portal registration (Sign Up via the Log in screen)
  type: SignUp
  url: https://developer.empower.com/hybridauth-connect/authenticate/cognito
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greatwestlifeco.com/privacy-policy.html
- group: operate
  title: Empower APIs - live products plus a published "Coming soon" list
  type: Roadmap
  url: https://www.empower.com/financial-professionals/experience/apis
- group: auth
  title: Empower Cybersecurity - SOC 2 Type 2, ISO 27001 / NIST 800-53 / NIST CSF alignment
  type: Compliance
  url: https://www.empower.com/financial-professionals/about-empower/cybersecurity
- group: auth
  href: https://artifacts.apis.io/great-west-lifeco/security/great-west-lifeco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/great-west-lifeco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/great-west-lifeco/authentication/great-west-lifeco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/great-west-lifeco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/great-west-lifeco/scopes/great-west-lifeco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/great-west-lifeco-scopes.yml
- group: agent
  href: https://artifacts.apis.io/great-west-lifeco/well-known/great-west-lifeco-well-known.yml
  title: Canada Life gateway OIDC discovery document (harvested verbatim)
  type: WellKnown
  url: well-known/great-west-lifeco-well-known.yml
- group: design
  href: https://artifacts.apis.io/great-west-lifeco/conventions/great-west-lifeco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/great-west-lifeco-conventions.yml
- group: design
  href: https://artifacts.apis.io/great-west-lifeco/errors/great-west-lifeco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/great-west-lifeco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/great-west-lifeco/lifecycle/great-west-lifeco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/great-west-lifeco-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/great-west-lifeco/changelog/great-west-lifeco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/great-west-lifeco-changelog.yml
- group: start
  href: https://artifacts.apis.io/great-west-lifeco/sandbox/great-west-lifeco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/great-west-lifeco-sandbox.yml
- group: design
  href: https://artifacts.apis.io/great-west-lifeco/conformance/great-west-lifeco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/great-west-lifeco-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/great-west-lifeco/terms/great-west-lifeco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/great-west-lifeco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/great-west-lifeco/privacy/great-west-lifeco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/great-west-lifeco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/great-west-lifeco/eligibility/great-west-lifeco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/great-west-lifeco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/great-west-lifeco/data-license/great-west-lifeco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/great-west-lifeco-data-license.yml
created: '2026-07-25'
description: 'Great-West Lifeco Inc. is a Winnipeg-headquartered international financial services holding company and a member of the Power Corporation group, and one of the largest life insurers in North America. It operates through Canada Life in Canada, the United Kingdom, the Isle of Man and Germany, through Irish Life in Ireland, and through Empower in the United States, spanning individual and group life, health and dental, disability and critical illness insurance, annuities and payout products, segregated funds and wealth management, employer-sponsored retirement recordkeeping, and life reinsurance. Its home market is Canada, where it is federally supervised by OSFI for prudential matters while market conduct is regulated province by province, and where no open-insurance mandate exists (Consumer-Driven Banking excludes insurance outright). Its API posture reflects that absence of a forcing function: the Great-West Lifeco corporate site and the Canadian consumer site canadalife.com
  publish no developer portal and no API documentation, and probes of developer/docs subdomains and /developers, /api, /developer, /partners and /integrations paths return no such surface. Two production API surfaces nevertheless exist inside the group, both partner-gated and unrelated to each other. Canada Life runs an Apigee gateway at api.canadalife.com that serves a real OpenID Connect discovery document anonymously - issuer, JWKS, token, revocation and userinfo endpoints, with the authorization endpoint deliberately published as "authorize-NOT-SUPPORTED" and an empty scopes_supported array - and whose error envelopes point to https://apimarketplace.canadalife.com, a digitalML-hosted API marketplace that does not resolve publicly. The U.S. retirement subsidiary Empower runs a genuine developer portal that lists two production APIs publicly while naming eight API products plus three coming soon on its marketing site, places every piece of reference documentation behind login, documents
  an x-api-key header with OAuth 2.0 client_credentials and private_key_jwt in support of FAPI, publishes release notes, a maintenance window and a mock-data sandbox, and issues credentials only after a reviewed access request. There is no downloadable OpenAPI anywhere, no public Postman collection, no SDK, no MCP server, no webhook or event catalog, and no ACORD, AL3 or IVANS reference on any public property in the group.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Great-West Lifeco
nav: Providers
network: true
overview: 'Great-West Lifeco is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Life Insurance, Health Insurance, and Employee Benefits.


  Great-West Lifeco''s developer surface includes product news, developer portal, documentation, API reference, getting-started guide, support, signup flow, and 27 more developer resources.'
random_paper: 18
scopes:
- name: Great-West Lifeco Scopes
  scope_count: 0
  slug: great-west-lifeco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 16.6
      score: 31.3
      weight: 0.15
    base: 37.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/great-west-lifeco/great-west-lifeco-2026-07-25T220257.png
security:
- kind: authentication
  name: Great-West Lifeco Authentication
  slug: great-west-lifeco-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Great-West Lifeco Domain Security
  slug: great-west-lifeco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Great-West Lifeco Trust Center
  slug: great-west-lifeco-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, NIST 800-53, NIST CSF, OWASP
slug: great-west-lifeco
tags:
- Insurance
- Canada
- Life Insurance
- Health Insurance
- Employee Benefits
- Retirement
- Wealth Management
- Reinsurance
- Annuities
website: https://www.greatwestlifeco.com/
---
