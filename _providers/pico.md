---
access_model:
  confidence: high
  label: Product retired
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.hype.co/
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Pico API let developers build custom workflows and integrations on the Pico creator platform — including searching and managing contacts across an account. Every request authenticated with an X-Ap
  name: Pico API
  slug: pico-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pico/plans/pico-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pico-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pico/rate-limits/pico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pico-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.hype.co/
- group: operate
  title: ''
  type: Support
  url: https://help.hype.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hype.co/terms/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hype.co/terms/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pico/authentication/pico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pico-authentication.yml
- group: design
  href: https://artifacts.apis.io/pico/lifecycle/pico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pico-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pico/security/pico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pico-domain-security.yml
coverage:
  checked: '2026-08-13'
  detail: Pico became Hype and was acquired by MMA.inc in February 2026 — the API host api.trypico.com is now NXDOMAIN and the docs.trypico.com reference returns an S3 "NoSuchBucket" 404, so the entire developer surface has been deleted rather than gated.
  evidence:
  - status: 0
    url: https://api.trypico.com/
  - status: 404
    url: https://docs.trypico.com/
  - status: 302
    url: https://trypico.com/
  - status: 200
    url: https://www.hype.co/
  - status: 404
    url: https://app.hype.co/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Pico was a creator-monetization and CRM platform for online creators, publishers, and media companies, built in New York and backed by Bloomberg Beta. It combined an audience CRM with email capture, landing pages, paywalls, memberships, and subscription payments in a single tool so creators could identify their audience, gate premium content, and convert readers into paying members. Pico raised a $6.5M round in 2021 ("Pico 2.0") and a $10M Series A in 2023, when it rebranded to Hype (hype.co) and refocused on link-in-bio, lead generation, and growth tools for creators, gyms, coaches, and athletes. In February 2026 Hype was acquired by MMA.inc and the product was wound down. The developer API — authenticated with an X-Api-Key header and documented at docs.trypico.com — is retired: the API host api.trypico.com no longer resolves, the reference bucket has been deleted, and hype.co now serves only an acquisition notice directing users to support@hype.co.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pico.png
layout: provider
modified: '2026-08-13'
name: Pico
nav: Providers
network: true
overview: 'Pico is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, CRM, Membership, and Payments.


  Pico''s developer surface includes support, authentication, and 7 more developer resources.'
plans:
- name: Pico Plans Pricing
  plan_count: 0
  slug: pico-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Pico Rate Limits
  slug: pico-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pico/pico-2026-09-02T151230.png
security:
- kind: authentication
  name: Pico Authentication
  slug: pico-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pico Domain Security
  slug: pico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pico
tags:
- Company
- Creator Economy
- CRM
- Membership
- Payments
- Email Marketing
- Newsletters
- Monetization
- Retired
website: https://www.hype.co/
---
