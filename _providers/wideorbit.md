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
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Certified-partner API gateway for WideOrbit.io providing real-time, object-level interaction with WideOrbit Traffic, Network, and Omni systems. Access is restricted to authorized, WideOrbit-certified '
  name: WideOrbit.io API Gateway
  slug: wideorbitio-api-gateway
- description: 'REST bulk-export service that provides access to WO Network, WO Traffic and WO Omni data "in a unified version agnostic manner". Every export is asynchronous: a submit call returns a RequestId and the'
  name: WO Data API
  slug: wo-data-api
artifact_total: 8
asyncapis:
- description: ''
  name: Wideorbit Webhooks
  slug: wideorbit-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://wideorbit.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://wideorbit.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/wideorbit/security/wideorbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wideorbit-domain-security.yml
- group: design
  href: https://artifacts.apis.io/wideorbit/conformance/wideorbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wideorbit-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wideorbit/scopes/wideorbit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wideorbit-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.wideorbit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wideorbit.com/io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wideorbit.com/io/
- group: start
  title: ''
  type: SignUp
  url: https://www.wocentral.com/
- group: start
  title: ''
  type: Login
  url: https://www.wocentral.com/
- group: operate
  title: ''
  type: Support
  url: https://www.wideorbit.com/product-support/
- group: company
  title: ''
  type: Blog
  url: https://www.wideorbit.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wideorbit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wideorbit.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wideorbit.com/privacy
- group: agent
  href: https://artifacts.apis.io/wideorbit/well-known/wideorbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wideorbit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wideorbit/authentication/wideorbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wideorbit-authentication.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.wideorbit.com/wp-content/uploads/2022/07/WO-DATA-API-Guide-Version-421_New.pdf
- group: build
  href: https://artifacts.apis.io/wideorbit/packages/wideorbit-packages.yml
  title: ''
  type: Packages
  url: packages/wideorbit-packages.yml
- group: agent
  href: https://artifacts.apis.io/wideorbit/llms/wideorbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wideorbit-llms.txt
- group: design
  href: https://artifacts.apis.io/wideorbit/conventions/wideorbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wideorbit-conventions.yml
- group: design
  href: https://artifacts.apis.io/wideorbit/errors/wideorbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wideorbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wideorbit/data-model/wideorbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wideorbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/wideorbit/lifecycle/wideorbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wideorbit-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/wideorbit/sandbox/wideorbit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wideorbit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wideorbit/asyncapi/wideorbit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wideorbit-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/wideorbit/plans/wideorbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wideorbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wideorbit/rate-limits/wideorbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wideorbit-rate-limits.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.wideorbit.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/wideorbit/terms/wideorbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wideorbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wideorbit/privacy/wideorbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wideorbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wideorbit/eligibility/wideorbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wideorbit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wideorbit/data-license/wideorbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wideorbit-data-license.yml
created: '2026-07-17'
description: WideOrbit is a premium ad management platform for the media industry, giving broadcast television, cable and broadcast networks, radio, and digital publishers a single system to sell, traffic, bill, and reconcile advertising across linear, digital, and cross-media campaigns. Its products span WO Traffic, WO Network, WO Omni, WO Media Sales, WO Programmatic, and the WO Aurora radio automation suite, all reached through the WO Central workspace. For integration partners, WideOrbit.io exposes a certified developer program and an OIDC-secured API gateway that offers real-time, object-level access to Traffic, Network, and Omni data, complemented by the WO Data Bridge cloud data warehouse. WideOrbit manages roughly $33 billion in annual ad revenue for 6,450+ stations and networks. It was surfaced as a portfolio company of Mayfield and enriched in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wideorbit.png
layout: provider
modified: '2026-10-06'
name: WideOrbit
nav: Providers
network: true
overview: 'WideOrbit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Media, and Broadcasting.


  The WideOrbit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  WideOrbit''s developer surface includes engineering blog, documentation, signup flow, support, authentication, API reference, sandbox, and 26 more developer resources.'
plans:
- name: WideOrbit Plans Pricing
  plan_count: 0
  slug: wideorbit-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: WideOrbit Rate Limits
  slug: wideorbit-rate-limits
scopes:
- name: WideOrbit Scopes
  scope_count: 10
  slug: wideorbit-scopes
  summary_line: 10 scopes · authorization_code
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 39.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wideorbit/wideorbit-2026-09-02T170733.png
security:
- kind: authentication
  name: WideOrbit Authentication
  slug: wideorbit-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: WideOrbit Domain Security
  slug: wideorbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wideorbit
tags:
- Company
- Advertising
- AdTech
- Media
- Broadcasting
- Radio
- Television
- Ad Management
- Programmatic
- Media Sales
website: https://www.wideorbit.com
---
