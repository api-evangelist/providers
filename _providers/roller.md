---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: General-purpose real-time REST API for the ROLLER platform. Retrieve products, sessions and availability, and create and manage real-time bookings to power external checkout and booking journeys. Auth
  name: ROLLER REST API
  slug: roller-rest-api
- description: Read-only Data/Reporting API that gives venues a mechanism to extract a copy of their ROLLER data and syndicate it to an external database, data warehouse or BI/analytics platform. Designed for period
  name: ROLLER Reporting API
  slug: roller-reporting-api
artifact_total: 9
asyncapis:
- description: ''
  name: Roller Webhooks
  slug: roller-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/roller/plans/roller-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roller-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.roller.software/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/roller/security/roller-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roller-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.roller.software/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.roller.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.roller.app/docs/api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.roller.app/docs/api/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.roller.app/docs/api/getting-api-access
- group: auth
  href: https://artifacts.apis.io/roller/authentication/roller-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roller-authentication.yml
- group: design
  href: https://artifacts.apis.io/roller/asyncapi/roller-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roller-webhooks.yml
- group: design
  href: https://artifacts.apis.io/roller/conventions/roller-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/roller-conventions.yml
- group: design
  href: https://artifacts.apis.io/roller/conventions/roller-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roller-conventions.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.roller.app/docs/api/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roller.app/
- group: operate
  title: ''
  type: Roadmap
  url: https://launchpad.roller.app/
- group: design
  href: https://artifacts.apis.io/roller/lifecycle/roller-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/roller-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/roller/conformance/roller-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roller-conformance.yml
- group: auth
  href: https://artifacts.apis.io/roller/security/roller-trust-center.yml
  title: ''
  type: Compliance
  url: security/roller-trust-center.yml
- group: build
  title: ''
  type: Postman
  url: https://docs.roller.app/docs/api/postman-collection
- group: operate
  title: ''
  type: Support
  url: https://mysupport.roller.software/
- group: operate
  title: ''
  type: HelpCenter
  url: https://mysupport.roller.software/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.roller.software/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.roller.software/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.roller.software/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roller.software/master-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roller.software/legal/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/roller/rate-limits/roller-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roller-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/roller/security/roller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roller-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/roller/well-known/roller-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roller-well-known.yml
- group: agent
  href: https://artifacts.apis.io/roller/llms/roller-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roller-llms.txt
- group: commercial
  href: https://artifacts.apis.io/roller/terms/roller-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roller-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roller/privacy/roller-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roller-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roller/compliance/roller-compliance.yml
  title: ''
  type: Attestations
  url: compliance/roller-compliance.yml
- group: other
  href: https://artifacts.apis.io/roller/eligibility/roller-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roller-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roller/ai-preferences/roller-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roller-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roller/data-license/roller-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roller-data-license.yml
created: '2026-07-17'
description: ROLLER is a cloud-based venue management platform for the attractions and leisure industry — trampoline parks, family entertainment centers, museums, zoos, aquariums, water parks and amusement venues. It unifies ticketing and online bookings, point of sale, memberships and passes, digital waivers, integrated payments, a CRM and guest experience score, self-serve kiosks and gift cards in a single system. ROLLER exposes two public APIs — a real-time REST API for products, sessions, availability and bookings, and a Reporting (Data) API for extracting venue data to external warehouses and BI tools — plus webhooks for event-driven integrations and OCTO API compatibility for channel/distribution partners. API access is an add-on to a ROLLER subscription and is authenticated with OAuth2 client credentials.
finops:
- has_sources: true
  method: derived
  name: ROLLER Finops
  primary_unit: ''
  service_category: ''
  slug: roller-finops
  template: true
image: https://cdn.rollerdigital.com/assets/logos/roller-logo.svg
layout: provider
modified: '2026-10-06'
name: ROLLER
nav: Providers
network: true
overview: 'ROLLER is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venue Management, Attractions, Ticketing, and Booking.


  The ROLLER catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ROLLER''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 29 more developer resources.'
plans:
- name: ROLLER Plans Pricing
  plan_count: 4
  slug: roller-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: ROLLER Rate Limits
  slug: roller-rate-limits
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 58.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roller/roller-2026-08-17T081633.png
security:
- kind: authentication
  name: ROLLER Authentication
  slug: roller-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ROLLER Domain Security
  slug: roller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ROLLER Trust Center
  slug: roller-trust-center
  summary_line: SOC 2, PCI DSS
slug: roller
tags:
- Company
- Venue Management
- Attractions
- Ticketing
- Booking
- Point-of-Sale
- Payments
- Leisure
- Reservations
- Webhook
website: https://www.roller.software/
---
