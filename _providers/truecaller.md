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
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-12'
api_count: 4
apis:
- description: The backend half of the Truecaller OAuth SDK flow. After the mobile SDK returns an authorization code, partners exchange it at POST /v1/token (authorization_code grant with PKCE code_verifier; refresh
  name: Truecaller OAuth User Verification API
  slug: truecaller-oauth-api
- description: Server-side validation for the drop-call / IM-OTP verification flow that covers users without the Truecaller app. GET /v1/otp/client/installation/phoneNumberDetail/{accessToken} (clientId header) retu
  name: Truecaller Non-Truecaller User Verification API
  slug: truecaller-otp-verification-api
- description: Profile retrieval for the mobile-web (deep link) verification flow. After a user consents in the Truecaller app, Truecaller POSTs the accessToken and requestId to the partner's callback URL together w
  name: Truecaller Web SDK Profile API
  slug: truecaller-web-sdk-profile-api
- description: REST APIs for Truecaller's Verified Business Caller ID platform. Partners exchange a Key ID + Secret API Key for a 60-minute bearer token (POST /clients/{clientAccountId}/token), then push dynamic cal
  name: Truecaller for Business API
  slug: truecaller-for-business-api
artifact_total: 9
asyncapis:
- description: ''
  name: Truecaller Webhooks
  slug: truecaller-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/truecaller/security/truecaller-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truecaller-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.truecaller.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/truecaller/security/truecaller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truecaller-domain-security.yml
- group: build
  href: https://artifacts.apis.io/truecaller/packages/truecaller-packages.yml
  title: ''
  type: Packages
  url: packages/truecaller-packages.yml
- group: build
  href: https://artifacts.apis.io/truecaller/packages/truecaller-packages.yml
  title: ''
  type: SDKs
  url: packages/truecaller-packages.yml
- group: agent
  href: https://artifacts.apis.io/truecaller/well-known/truecaller-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truecaller-well-known.yml
- group: auth
  href: https://artifacts.apis.io/truecaller/well-known/truecaller-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truecaller-security.txt
- group: other
  href: https://artifacts.apis.io/truecaller/well-known/truecaller-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/truecaller-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/truecaller/llms/truecaller-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truecaller-llms.txt
- group: agent
  href: https://artifacts.apis.io/truecaller/llms/truecaller-business-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truecaller-business-llms.txt
- group: auth
  href: https://artifacts.apis.io/truecaller/authentication/truecaller-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truecaller-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truecaller/scopes/truecaller-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truecaller-scopes.yml
- group: design
  href: https://artifacts.apis.io/truecaller/conventions/truecaller-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truecaller-conventions.yml
- group: design
  href: https://artifacts.apis.io/truecaller/errors/truecaller-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/truecaller-error-codes.yml
- group: design
  href: https://artifacts.apis.io/truecaller/lifecycle/truecaller-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truecaller-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.truecaller.com/truecaller-for-business/verified-business-api-documentation/deprecated-apis
- group: design
  href: https://artifacts.apis.io/truecaller/conformance/truecaller-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truecaller-conformance.yml
- group: operate
  href: https://artifacts.apis.io/truecaller/changelog/truecaller-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truecaller-changelog.yml
- group: design
  href: https://artifacts.apis.io/truecaller/components/truecaller-components.yml
  title: ''
  type: Components
  url: components/truecaller-components.yml
- group: design
  href: https://artifacts.apis.io/truecaller/asyncapi/truecaller-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truecaller-webhooks.yml
- group: company
  title: ''
  type: Website
  url: https://www.truecaller.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.truecaller.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.truecaller.com/truecaller-sdk
- group: docs
  title: ''
  type: APIReference
  url: https://docs.truecaller.com/truecaller-for-business/verified-business-api-documentation/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.truecaller.com/truecaller-sdk/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.truecaller.com/support
- group: company
  title: ''
  type: Blog
  url: https://developer.truecaller.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truecaller
- group: start
  title: ''
  type: SignUp
  url: https://sdk-console-noneu.truecaller.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truecaller.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truecaller.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/truecaller/terms/truecaller-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truecaller-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truecaller/privacy/truecaller-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truecaller-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truecaller/eligibility/truecaller-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truecaller-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/truecaller/ai-preferences/truecaller-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/truecaller-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/truecaller/data-license/truecaller-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/truecaller-data-license.yml
created: '2026-07-17'
description: 'Truecaller is the Stockholm-based caller identification and spam-blocking platform (atomico and balderton-capital portfolio) used by hundreds of millions of people to know who is calling. For developers it publishes the Truecaller SDK for Android, iOS, mobile web, Flutter, React Native and Shopify - one-tap phone-number verification built on OAuth 2.0 with PKCE (authorization code + refresh token, OIDC-style userinfo) plus a drop-call / IM-OTP flow for non-Truecaller users. Truecaller for Business adds REST APIs on enterprise-portal-noneu.truecaller.com for verified business caller ID: call personalisation (dynamic caller ID), number management, verified campaigns, and Call Me Back / User Feedback webhooks.'
image: https://www.truecaller.com/open-graph.jpg
layout: provider
modified: '2026-07-21'
name: Truecaller
nav: Providers
network: true
overview: 'Truecaller is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Caller ID, Phone Verification, and Identity.


  The Truecaller catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Truecaller''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
random_paper: 11
scopes:
- name: Truecaller Scopes
  scope_count: 6
  slug: truecaller-scopes
  summary_line: 6 scopes · authorizationCode/refreshToken
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 46.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 50.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truecaller/truecaller-2026-08-17T082447.png
security:
- kind: authentication
  name: Truecaller Authentication
  slug: truecaller-authentication
  summary_line: oauth2/http bearer/apiKey · 5 schemes
- kind: domain-security
  name: Truecaller Domain Security
  slug: truecaller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Truecaller Vulnerability Disclosure
  slug: truecaller-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: truecaller
tags:
- Company
- Consumer
- Caller ID
- Phone Verification
- Identity
- OAuth
- Spam Detection
- Communications
- Mobile SDK
- Authentication
website: https://www.truecaller.com
---
