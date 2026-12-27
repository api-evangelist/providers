---
access_model:
  confidence: high
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The only anonymously reachable, machine-readable EasyWebinar API surface. The application host publishes a complete OpenID Connect discovery document and RFC 8414 authorization-server metadata, with l
  name: EasyWebinar OAuth 2.0 / OpenID Connect
  slug: easywebinar-oauth-20-openid-connect
artifact_total: 9
asyncapis:
- description: ''
  name: Easywebinar Webhooks
  slug: easywebinar-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/easywebinar/security/easywebinar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easywebinar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easywebinar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.easywebinar.com/en/
- group: operate
  title: ''
  type: Support
  url: https://support.easywebinar.com/en/
- group: company
  title: ''
  type: Blog
  url: https://easywebinar.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://easywebinar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://easywebinar.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.easywebinar.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easywebinar.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easywebinar.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://easywebinar.com/enterprise/
- group: commercial
  href: https://artifacts.apis.io/easywebinar/plans/easywebinar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easywebinar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/easywebinar/rate-limits/easywebinar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easywebinar-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/easywebinar/authentication/easywebinar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easywebinar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/easywebinar/scopes/easywebinar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/easywebinar-scopes.yml
- group: agent
  href: https://artifacts.apis.io/easywebinar/well-known/easywebinar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easywebinar-well-known.yml
- group: design
  href: https://artifacts.apis.io/easywebinar/conformance/easywebinar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easywebinar-conformance.yml
- group: design
  href: https://artifacts.apis.io/easywebinar/lifecycle/easywebinar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easywebinar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/easywebinar/errors/easywebinar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easywebinar-problem-types.yml
- group: build
  href: https://artifacts.apis.io/easywebinar/packages/easywebinar-packages.yml
  title: ''
  type: Packages
  url: packages/easywebinar-packages.yml
- group: design
  href: https://artifacts.apis.io/easywebinar/asyncapi/easywebinar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/easywebinar-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/easywebinar/llms/easywebinar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easywebinar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/easywebinar/terms/easywebinar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easywebinar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easywebinar/privacy/easywebinar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easywebinar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easywebinar/compliance/easywebinar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/easywebinar-compliance.yml
- group: other
  href: https://artifacts.apis.io/easywebinar/eligibility/easywebinar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easywebinar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easywebinar/ai-preferences/easywebinar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easywebinar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easywebinar/data-license/easywebinar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easywebinar-data-license.yml
created: '2026-08-12'
description: EasyWebinar is a live and automated webinar platform for course creators, marketers, coaches and enterprise teams, combining live webinars, automated/simulive and evergreen webinars, an AI webinar funnel builder, EasyCast multistreaming to YouTube, LinkedIn, Facebook and custom RTMP destinations, built-in checkout for paid webinars, and Easy Suite — a native CRM with lead scoring, email sequences and automated follow-up. The platform scales to 100,000 live attendees on Dolby OptiView (Millicast) WebRTC infrastructure and is SOC 2 Type II certified (audited by Scrut Automation) with GDPR controls, SAML 2.0 SSO and SCIM provisioning on the Enterprise tier. EasyWebinar publicly serves an OAuth 2.0 / OpenID Connect authorization server at app.easywebinar.com and markets a REST API and webhooks covering registration, attendance, lead data, CRM sync and event lifecycle events — but that API is a Scale-plan and Enterprise entitlement, and no public reference, OpenAPI or webhook catalogue
  is published.
finops:
- has_sources: true
  method: derived
  name: EasyWebinar Finops
  primary_unit: subscription
  service_category: ''
  slug: easywebinar-finops
  template: false
image: https://easywebinar.com/images/og-image.png
layout: provider
modified: '2026-09-16'
name: EasyWebinar
nav: Providers
network: true
overview: 'EasyWebinar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Webinars, Video, Live Streaming, and Marketing.


  The EasyWebinar catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  EasyWebinar''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 22 more developer resources.'
plans:
- name: EasyWebinar Plans Pricing
  plan_count: 5
  slug: easywebinar-plans-pricing
- name: EasyWebinar Price Estimates
  plan_count: 0
  slug: easywebinar-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: EasyWebinar Rate Limits
  slug: easywebinar-rate-limits
scopes:
- name: EasyWebinar Scopes
  scope_count: 4
  slug: easywebinar-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials/implicit
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.73
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 48.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easywebinar/easywebinar-2026-08-17T080912.png
security:
- kind: authentication
  name: EasyWebinar Authentication
  slug: easywebinar-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: EasyWebinar Domain Security
  slug: easywebinar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easywebinar
tags:
- Company
- Webinars
- Video
- Live Streaming
- Marketing
- Event
- CRM
- Lead Generation
- Automation
- Identity
- OAuth
- Software-as-a-Service
- Identity Federation
- Authentication
website: https://easywebinar.com/
---
