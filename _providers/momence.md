---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 1
  name: Momence Agentic Access
  operation_count: 73
  slug: momence-agentic-access
  summary_line: 73 operations · 43 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The auth API from Momence — 4 operation(s) for auth.
  name: Momence Auth API
  slug: momence-auth-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The host API from Momence — 29 operation(s) for host.
  name: Momence Host API
  slug: momence-host-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The host-checkout API from Momence — 3 operation(s) for host-checkout.
  name: Momence Host Checkout API
  slug: momence-host-checkout-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The member-addresses API from Momence — 2 operation(s) for member-addresses.
  name: Momence Member Addresses API
  slug: momence-member-addresses-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The member API from Momence — 11 operation(s) for member.
  name: Momence Member API
  slug: momence-member-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The member-checkout API from Momence — 3 operation(s) for member-checkout.
  name: Momence Member Checkout API
  slug: momence-member-checkout-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The member-host API from Momence — 5 operation(s) for member-host.
  name: Momence Member Host API
  slug: momence-member-host-api
- baseURL: https://api.momence.com/api/v2
  baseurl_source: declared
  description: The member-sessions API from Momence — 2 operation(s) for member-sessions.
  name: Momence Member Sessions API
  slug: momence-member-sessions-api
artifact_total: 25
collections:
- collection_type: open
  name: Momence Public auth API
  slug: open-momence-auth-api
- collection_type: open
  name: Momence Public auth host API
  slug: open-momence-host-api
- collection_type: open
  name: Momence Public auth host-checkout API
  slug: open-momence-host-checkout-api
- collection_type: open
  name: Momence Public auth member-addresses API
  slug: open-momence-member-addresses-api
- collection_type: open
  name: Momence Public auth member API
  slug: open-momence-member-api
- collection_type: open
  name: Momence Public auth member-checkout API
  slug: open-momence-member-checkout-api
- collection_type: open
  name: Momence Public auth member-host API
  slug: open-momence-member-host-api
- collection_type: open
  name: Momence Public auth member-sessions API
  slug: open-momence-member-sessions-api
- collection_type: open
  name: Momence Public API
  slug: open-momence
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.momence.com/rss.xml
- group: other
  href: https://artifacts.apis.io/momence/capabilities/momence-capability-edges.yml
  title: Momence Business Capability Map
  type: CapabilityMap
  url: capabilities/momence-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/momence/agentic-access/momence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/momence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/momence/security/momence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momence-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/momence/authentication/momence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momence-authentication.yml
- group: auth
  href: https://artifacts.apis.io/momence/scopes/momence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/momence-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/momence
- group: company
  title: ''
  type: Website
  url: https://momence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.momence.com/
- group: commercial
  href: https://artifacts.apis.io/momence/plans/momence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/momence/rate-limits/momence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/momence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/momence/finops/momence-finops.yml
  title: ''
  type: FinOps
  url: finops/momence-finops.yml
created: '2026-07-04'
description: Momence is an all-in-one management platform for fitness, wellness, and experience-based businesses - studios, gyms, spas, and instructors - covering class and appointment scheduling, memberships and packages, point-of-sale and payments, marketing, and a branded member app. Momence exposes a documented public REST API (api.momence.com, /api/v2) split into a Host API for staff and back-office automation and a Member API scoped to the logged-in customer. The API is authenticated with OAuth2 (authorization code for customers, password grant for staff automation) using public API clients created in the Momence dashboard, and covers members, sessions and bookings, memberships, checkout and sales, reports, appointments, addresses, and saved payment methods.
finops:
- has_sources: true
  method: generated
  name: Momence Finops
  primary_unit: ''
  service_category: Business Management Software
  slug: momence-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/momence.png
layout: provider
modified: '2026-10-06'
name: Momence
nav: Providers
network: true
overview: 'Momence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Host API, Host Checkout API, and 5 more. Tagged areas include Fitness, Wellness, Studio Management, Booking, and Scheduling.


  The Momence catalog on APIs.io includes 1 Spectral governance ruleset.


  Momence''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Momence Plans Pricing
  plan_count: 3
  slug: momence-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Momence Rate Limits
  slug: momence-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Momence API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 7
  slug: momence-rules
scopes:
- name: Momence Scopes
  scope_count: 0
  slug: momence-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 45.5
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/momence/momence-2026-08-07T184120.png
security:
- kind: authentication
  name: Momence Authentication
  slug: momence-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Momence Domain Security
  slug: momence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: momence
tags:
- Fitness
- Wellness
- Studio Management
- Booking
- Scheduling
- Membership
- Payments
- Class Management
website: https://momence.com/
---
