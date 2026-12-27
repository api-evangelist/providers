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
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: TAL's partner-facing OpenID Connect identity tenant (Okta org talpartner-au.okta.com), and the only machine-readable API contract TAL serves anonymously. Full OIDC discovery and RFC 8414 authorization
  name: TAL Partner Identity
  slug: tal-partner-identity
- description: The integration estate behind TAL's group insurance business with superannuation funds — underwriting in/out (uwin, uwout), claims in/out (claimsin, claimsout), a common service, a delivery service an
  name: TAL Group Life B2B (glsb2b)
  slug: tal-group-life-b2b-glsb2b
- description: A live production GraphQL endpoint serving TAL's Underwriting Rules Engine. It answers anonymous POSTs and reports a query root type of CaseQuery with no mutation or subscription type, but field-level
  name: TAL Underwriting Rules Engine (URE) GraphQL
  slug: tal-underwriting-rules-engine-ure-graphql
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/tal-australia/well-known/tal-australia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tal-australia-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://login.talpartner.tal.com.au/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/tal-australia/authentication/tal-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tal-australia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tal-australia/scopes/tal-australia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tal-australia-scopes.yml
- group: docs
  href: https://artifacts.apis.io/tal-australia/graphql/tal-australia-ure-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/tal-australia-ure-graphql.yml
- group: design
  href: https://artifacts.apis.io/tal-australia/conformance/tal-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tal-australia-conformance.yml
- group: design
  href: https://artifacts.apis.io/tal-australia/errors/tal-australia-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tal-australia-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tal-australia/conventions/tal-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tal-australia-conventions.yml
- group: design
  href: https://artifacts.apis.io/tal-australia/lifecycle/tal-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tal-australia-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/tal-australia/packages/tal-australia-packages.yml
  title: ''
  type: Packages
  url: packages/tal-australia-packages.yml
- group: agent
  href: https://artifacts.apis.io/tal-australia/llms/tal-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tal-australia-llms.txt
- group: auth
  href: https://artifacts.apis.io/tal-australia/security/tal-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tal-australia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tal.com.au/
- group: company
  title: ''
  type: About
  url: https://www.tal.com.au/about-us
- group: start
  title: ''
  type: PartnerPortal
  url: https://adviser.tal.com.au/
- group: start
  title: ''
  type: PartnerPortal
  url: https://www.grouphq.tal.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.tal.com.au/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.tal.com.au/tools-and-faqs/insurance-faqs
- group: start
  title: ''
  type: Login
  url: https://mytal.tal.com.au/login
- group: company
  title: ''
  type: Blog
  url: https://www.tal.com.au/slice-of-life-blog
- group: company
  title: ''
  type: Press
  url: https://www.tal.com.au/about-us/media-centre
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tal.com.au/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.tal.com.au/security
- group: other
  title: ''
  type: Complaints
  url: https://www.tal.com.au/contact-us/complaint-handling-process
- group: company
  title: ''
  type: Careers
  url: https://www.tal.com.au/about-us/careers
- group: other
  title: ''
  type: Sitemap
  url: https://www.tal.com.au/sitemap.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tal-australia
- group: other
  href: https://artifacts.apis.io/tal-australia/privacy/tal-australia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tal-australia-privacy-policy.yml
created: '2026-07-25'
description: 'TAL is Australia''s largest life insurer by inforce risk-only premium (NMG Consulting, 2023), owned by Japan''s Dai-ichi Life Group and underwriting through TAL Life Limited (ABN 70 050 109 450, AFSL 237848). Operating in the Australian market for roughly 150 years, TAL writes life cover, income protection, total and permanent disability and critical illness, and reports paying $4.7 billion in benefits to 57,000 customers and their families in its most recent year. It distributes through three channels — financial advisers via the login-gated TAL Adviser Centre, group insurance inside superannuation funds, and direct/embedded offers including backd by TAL, a payroll-embedded product built with Sydney insurtech Cover Genius. TAL is not API-less, it is API-private: certificate transparency and live probing surface a real partner API estate — an OpenID Connect partner identity tenant, a bearer-protected Group Life B2B integration estate (glsb2b), per-distributor API hosts including
  one named for the Iress adviser software, and a production Underwriting Rules Engine GraphQL endpoint — none of which is documented, registrable or self-serve. There is no developer portal, no public API reference, no downloadable OpenAPI, and no published ACORD or AL3 position. Australia''s Consumer Data Right was designated to extend to insurance but was deferred, so no open-insurance mandate forces a public surface here.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: TAL
nav: Providers
network: true
overview: 'TAL is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Australia, Life Insurance, Income Protection, and Group Insurance.


  TAL''s developer surface includes authentication, support, FAQ, engineering blog, and 24 more developer resources.'
random_paper: 12
scopes:
- name: TAL Scopes
  scope_count: 7
  slug: tal-australia-scopes
  summary_line: 7 scopes · authorizationCode/deviceCode
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 16.6
      score: 27.8
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tal-australia/tal-australia-2026-09-02T162444.png
security:
- kind: authentication
  name: TAL Authentication
  slug: tal-australia-authentication
  summary_line: openIdConnect/oauth2/http · 5 schemes
- kind: domain-security
  name: TAL Domain Security
  slug: tal-australia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tal-australia
tags:
- Insurance
- Australia
- Life Insurance
- Income Protection
- Group Insurance
- Superannuation
- Underwriting
- Claims
- Carrier
- Embedded Insurance
- GraphQL
- Identity
website: https://www.tal.com.au/
---
