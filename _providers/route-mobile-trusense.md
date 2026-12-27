---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Route Mobile's messaging and communication services, as listed in the developer portal.
  name: Route Mobile API
  slug: route-mobile-api
artifact_total: 5
asyncapis:
- description: ''
  name: Route Mobile Trusense Webhooks
  slug: route-mobile-trusense-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/route-mobile-trusense/rate-limits/route-mobile-trusense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/route-mobile-trusense-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/route-mobile-trusense/asyncapi/route-mobile-trusense-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/route-mobile-trusense-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/route-mobile-trusense/authentication/route-mobile-trusense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/route-mobile-trusense-authentication.yml
- group: agent
  href: https://artifacts.apis.io/route-mobile-trusense/well-known/route-mobile-trusense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/route-mobile-trusense-well-known.yml
- group: other
  href: https://artifacts.apis.io/route-mobile-trusense/hosts/route-mobile-trusense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/route-mobile-trusense-hosts.yml
- group: other
  href: https://artifacts.apis.io/route-mobile-trusense/vendors/route-mobile-trusense-vendors.yml
  title: ''
  type: Vendors
  url: vendors/route-mobile-trusense-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rmlconnect.net/route-mobile-project/docs/wbm-kh-getting-started-on-the-route-mobile-panel
- group: auth
  href: https://artifacts.apis.io/route-mobile-trusense/security/route-mobile-trusense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/route-mobile-trusense-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.rmlconnect.net/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rmlconnect.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routemobile.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://routemobile.com/contact-us/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://developer.rmlconnect.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Route Mobile, operating also under the TruSense brand, is a global Communications Platform as a Service (CPaaS) provider delivering cloud‑based messaging, voice, email and verification solutions. Their platform enables enterprises to integrate SMS, OTT messaging, voice calls, email and two‑factor authentication via programmable APIs, supporting omnichannel customer engagement across finance, e‑commerce, healthcare and telecom sectors. Route Mobile serves over 3,000 active billable clients, processes billions of transactions annually, and offers products such as Route Shield firewall, Route Hub interoperability, and bespoke regulatory compliance solutions.
layout: provider
modified: '2026-11-30'
name: Route Mobile / TruSense
nav: Providers
network: true
overview: 'Route Mobile / TruSense is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CPaaS, Messaging, Voice, Email, and Verification.


  The Route Mobile / TruSense catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Route Mobile / TruSense''s developer surface includes authentication, getting-started guide, documentation, support, and 8 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 4
  name: Route Mobile / TruSense Rate Limits
  slug: route-mobile-trusense-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 20.4
      score: 8.9
      weight: 0.15
    base: 27.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Route Mobile / TruSense Authentication
  slug: route-mobile-trusense-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Route Mobile / TruSense Domain Security
  slug: route-mobile-trusense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: route-mobile-trusense
tags:
- CPaaS
- Messaging
- Voice
- Email
- Verification
- Company
website: https://developer.rmlconnect.net/
---
