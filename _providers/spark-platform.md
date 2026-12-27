---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: FBS's proprietary REST API over Flexmls MLS content. Documented services include Listings (plus photos, documents, floor plans, videos, virtual tours, open houses, rooms, units, history and rules), Co
  name: Spark API
  slug: spark-api
- description: Spark's implementation of the RESO Web API, exposed as an OData service at the /Reso/OData endpoint and serving data shaped by the RESO Data Dictionary. Version 3 is the recommended service root; vers
  name: Spark RESO Web API
  slug: spark-reso-web-api
- description: 'Outbound webhook delivery from the Spark platform. When a Property, Member or Office record changes in an upstream MLS, Spark POSTs a RESO Web API Entity Event payload over HTTPS to a subscriber URL, '
  name: Spark Webhooks
  slug: spark-webhooks
artifact_total: 12
asyncapis:
- description: ''
  name: Spark Platform Webhooks
  slug: spark-platform-webhooks
collections:
- collection_type: postman
  name: Spark Web API Queries
  slug: postman-spark-platform-spark-web-api-queries
common:
- group: commercial
  href: https://artifacts.apis.io/spark-platform/plans/spark-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spark-platform-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/spark-platform/security/spark-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-platform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sparkplatform.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://sparkplatform.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sparkplatform.com/docs/api_services/read_first
- group: start
  title: ''
  type: GettingStarted
  url: https://sparkplatform.com/docs/overview/set_up_access
- group: operate
  title: ''
  type: Support
  url: https://www.sparkapi.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.sparkapi.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sparkapi.io/feed/
- group: start
  title: ''
  type: SignUp
  url: https://sparkplatform.com/register/developers
- group: start
  title: ''
  type: Login
  url: https://sparkplatform.com/ticket
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sparkapi
- group: auth
  title: ''
  type: Authentication
  url: https://sparkplatform.com/docs/authentication/authentication
- group: auth
  href: https://artifacts.apis.io/spark-platform/authentication/spark-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spark-platform-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spark-platform/scopes/spark-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spark-platform-scopes.yml
- group: other
  href: https://artifacts.apis.io/spark-platform/authentication/spark-platform-openid-configuration.json
  title: ''
  type: OpenIDConnectDiscovery
  url: authentication/spark-platform-openid-configuration.json
- group: other
  href: https://artifacts.apis.io/spark-platform/authentication/spark-platform-openid-jwks.json
  title: ''
  type: JSONWebKeySet
  url: authentication/spark-platform-openid-jwks.json
- group: agent
  href: https://artifacts.apis.io/spark-platform/well-known/spark-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spark-platform-well-known.yml
- group: build
  href: https://artifacts.apis.io/spark-platform/packages/spark-platform-packages.yml
  title: ''
  type: Packages
  url: packages/spark-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/spark-platform/packages/spark-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/spark-platform-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/25548936/2s935snM26
- group: build
  href: https://artifacts.apis.io/spark-platform/postman/spark-platform-spark-web-api-queries.postman_collection.json
  title: ''
  type: PostmanCollection
  url: postman/spark-platform-spark-web-api-queries.postman_collection.json
- group: build
  href: https://artifacts.apis.io/spark-platform/examples/spark-platform-request-examples.yml
  title: ''
  type: Examples
  url: examples/spark-platform-request-examples.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/conventions/spark-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spark-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/errors/spark-platform-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/spark-platform-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/spark-platform/rate-limits/spark-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spark-platform-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/lifecycle/spark-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spark-platform-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/data-model/spark-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spark-platform-data-model.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/components/spark-platform-components.yml
  title: ''
  type: Components
  url: components/spark-platform-components.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/asyncapi/spark-platform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spark-platform-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spark-platform/conformance/spark-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spark-platform-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://services.reso.org/orgs?showStats=true&showEndorsements=true
- group: agent
  href: https://artifacts.apis.io/spark-platform/llms/spark-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spark-platform-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkplatform.com/docs/terms_of_use/developer_agreement_and_terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkplatform.com/docs/terms_of_use/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sparkapi.io/developers/
- group: auth
  title: ''
  type: Certification
  url: https://services.reso.org/orgs?showStats=true&showEndorsements=true
- group: commercial
  href: https://artifacts.apis.io/spark-platform/terms/spark-platform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spark-platform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spark-platform/privacy/spark-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spark-platform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spark-platform/eligibility/spark-platform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spark-platform-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spark-platform/ai-preferences/spark-platform-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spark-platform-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spark-platform/data-license/spark-platform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spark-platform-data-license.yml
created: '2026-07-26'
description: 'Spark Platform is the MLS data platform built by FBS, a 100% employee-owned company in Fargo, North Dakota that has served the US Multiple Listing Service industry for over 30 years and operates the Flexmls MLS system for more than 120 MLS organizations. Spark sits in the distribution layer of US residential real estate: it takes MLS content out of Flexmls and exposes it to third-party developers through two documented interfaces — the proprietary Spark API (https://sparkapi.com/v1, SparkQL filtering, listings, contacts, saved searches, market statistics, portals/VOW accounts) and a RESO Web API implementation at the /Reso/OData endpoint (https://replication.sparkapi.com/Version/3/Reso/OData/) serving Property, Member, Office, Media, OpenHouse, Room, Unit, GreenVerification, PowerProduction and Lookup resources against the RESO Data Dictionary. FBS is a RESO Certified technology provider (Unique Organization Identifier T00000052, status "Certified Current") and appears as the
  certifying provider on RESO Web API Core 2.0.0 and Data Dictionary 1.7 / 2.0 endorsements for 138 MLS organizations plus one commercial board in the public RESO organizations feed; FBS itself additionally holds RESO webhooks 1.0.0 and RESO Common Format 2.0 endorsements. The API posture must be stated honestly: the documentation is genuinely public and unusually complete, developer registration is a free public form, and the endpoints are live — but they are not open. Every probed data endpoint, including the OData $metadata document, returns HTTP 401 "Invalid API key and/or request signed improperly" anonymously. Real data requires a Developer Agreement with FBS, an MLS-approved data plan purchased through the Spark Datamart under an IDX, VOW or Private role, and a per-MLS fee. Certification here is real and verifiable; reachability is licensed. Home market is the United States.'
finops:
- has_sources: true
  method: derived
  name: Spark Platform Finops
  primary_unit: mls
  service_category: ''
  slug: spark-platform-finops
  template: false
image: https://www.sparkapi.io/wp-content/uploads/2023/07/cropped-Spark_Pin_Favicon-192x192.png
layout: provider
modified: '2026-07-26'
name: Spark Platform
nav: Providers
network: true
overview: 'Spark Platform is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United States, MLS, RESO, and Property Listings.


  The Spark Platform catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Spark Platform''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 36 more developer resources.'
plans:
- name: Spark Platform Plans Pricing
  plan_count: 1
  slug: spark-platform-plans-pricing
- name: Spark Platform Price Estimates
  plan_count: 0
  slug: spark-platform-price-estimates
random_paper: 19
rate_limits:
- limit_count: 4
  name: Spark Platform Rate Limits
  slug: spark-platform-rate-limits
scopes:
- name: Spark Platform Scopes
  scope_count: 7
  slug: spark-platform-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    base: 56.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.92
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.0
    catalog_earned_first_party: 20.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 67.4
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spark-platform/spark-platform-2026-08-17T082017.png
security:
- kind: authentication
  name: Spark Platform Authentication
  slug: spark-platform-authentication
  summary_line: http-bearer/oauth2/openIdConnect/saml/apiKey-signed · 4 schemes
- kind: domain-security
  name: Spark Platform Domain Security
  slug: spark-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spark-platform
tags:
- Real Estate
- United States
- MLS
- RESO
- Property Listings
- IDX
- PropTech
- Listing Data Infrastructure
- OData
website: https://www.sparkapi.io/
---
