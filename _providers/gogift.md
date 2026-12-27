---
access_model:
  confidence: high
  label: Credentials issued by GoGift; no self-service API signup
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://global.gogift.com/en/pricing
  - https://docs.gogift.io/#authentication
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
    idempotency: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The GoGift REST API for buying and sending digital gift cards. Five documented operations cover the purchase flow end to end: filter the product catalogue, read a product and its purchasable inventory'
  name: GoGift Commerce API
  slug: gogift
artifact_total: 8
asyncapis:
- description: ''
  name: Gogift Webhooks
  slug: gogift-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://global.gogift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gogift.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gogift.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gogift.io/#rest-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://global.gogift.com/en/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.gogift.com/en
- group: company
  title: ''
  type: Blog
  url: https://global.gogift.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://global.gogift.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://global.gogift.com/en/create-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.gogift.com/en/article/dc0cc2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.gogift.com/en/article/355f71
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoGift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gogift
- group: auth
  href: https://artifacts.apis.io/gogift/authentication/gogift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gogift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gogift/scopes/gogift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gogift-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.gogift.io/.well-known/openid-configuration
- group: agent
  href: https://artifacts.apis.io/gogift/well-known/gogift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gogift-well-known.yml
- group: design
  href: https://artifacts.apis.io/gogift/conventions/gogift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gogift-conventions.yml
- group: design
  href: https://artifacts.apis.io/gogift/conventions/gogift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gogift-conventions.yml
- group: design
  href: https://artifacts.apis.io/gogift/errors/gogift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gogift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gogift/asyncapi/gogift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gogift-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gogift/data-model/gogift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gogift-data-model.yml
- group: design
  href: https://artifacts.apis.io/gogift/conformance/gogift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gogift-conformance.yml
- group: start
  href: https://artifacts.apis.io/gogift/sandbox/gogift-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gogift-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gogift/lifecycle/gogift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gogift-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/gogift/packages/gogift-packages.yml
  title: ''
  type: Packages
  url: packages/gogift-packages.yml
- group: agent
  href: https://artifacts.apis.io/gogift/mcp/gogift-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gogift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gogift/llms/gogift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gogift-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gogift/plans/gogift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gogift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gogift/rate-limits/gogift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gogift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gogift/finops/gogift-finops.yml
  title: ''
  type: FinOps
  url: finops/gogift-finops.yml
- group: auth
  href: https://artifacts.apis.io/gogift/security/gogift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gogift-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gogift/terms/gogift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gogift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gogift/privacy/gogift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gogift-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gogift/eligibility/gogift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gogift-eligibility.yml
created: '2025-02-08'
description: GoGift is a global digital gift-card and rewards distributor that sells and delivers gift cards from thousands of brands across more than a hundred markets. Its REST API lets a business filter that catalogue by sales channel, delivery method and the countries a reward must be redeemable in, build a basket of gift cards for named recipients, and finalize it into a paid order that GoGift fulfils by email, SMS, CSV, webhook or physical post. The API is HTTPS-only and JSON-only, authenticated with OpenID Connect client credentials against auth.gogift.io, and served unversioned from api.gogift.io with a full sandbox at api-pre.gogift.io. GoGift supports idempotent replay on basket update and finalisation, page -number pagination, ISO 8601 / 3166 / 4217 / 639 data conventions, and one signed outbound webhook that carries the issued gift-card credentials back to the integrator.
finops:
- has_sources: true
  method: derived
  name: GoGift Finops
  primary_unit: ''
  service_category: ''
  slug: gogift-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gogift.png
layout: provider
modified: '2026-09-12'
name: GoGift
nav: Providers
network: true
overview: 'GoGift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gift Cards, Rewards, Incentives, Loyalty, and Commerce.


  The GoGift catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  GoGift''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: GoGift Plans Pricing
  plan_count: 1
  slug: gogift-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: GoGift Rate Limits
  slug: gogift-rate-limits
scopes:
- name: GoGift Scopes
  scope_count: 11
  slug: gogift-scopes
  summary_line: 11 scopes
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.16
  coverage:
    artifact_dirs: 27
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 54.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 43.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gogift/gogift-2026-06-20T181946.png
security:
- kind: authentication
  name: GoGift Authentication
  slug: gogift-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: GoGift Domain Security
  slug: gogift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gogift
tags:
- Gift Cards
- Rewards
- Incentives
- Loyalty
- Commerce
- Payments
- Employee Recognition
- Loyalty & Incentives
website: https://global.gogift.com/
---
