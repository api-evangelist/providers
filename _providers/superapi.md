---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SuperAPI caching gateway data plane. Clients call their existing API routes through a per-gateway hostname under superapi.cloud, naming the origin host in the SS4-HOST request header; SuperAPI ret
  name: SuperAPI Gateway
  slug: superapi-gateway
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/superapi/plans/superapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superapi/conventions/superapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/superapi/authentication/superapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superapi-authentication.yml
- group: other
  href: https://artifacts.apis.io/superapi/hosts/superapi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/superapi/integrations/superapi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/superapi-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/superapi/security/superapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trysuperapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://trysuperapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://trysuperapi.com/docs/get-started/create-gateway
- group: commercial
  title: ''
  type: Pricing
  url: https://trysuperapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://trysuperapi.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trysuperapi.com/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trysuperapi.com/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trysuperapi.com/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://trysuperapi.com/docs/architecture
created: '2026-12-23'
description: SuperAPI (Super API, Inc.) is a Y Combinator-backed, plug-and-play API caching gateway with automatic cache invalidation. It sits in front of a customer's existing API as a managed reverse proxy on AWS or GCP, serves cached responses for read endpoints, and keeps the cache fresh by listening to the customer's database replication stream (change data capture on Postgres, MySQL and MongoDB) and to mutation requests, invalidating or updating only the affected cache entries. Gateways, databases and endpoints are configured in a dashboard; the product publishes no management API, SDK or machine-readable contract of its own.
image: https://trysuperapi.com/logo_wbg.svg
layout: provider
modified: '2026-12-24'
name: SuperAPI
nav: Providers
network: true
overview: 'SuperAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Gateway, Caching, Change Data Capture, and Performance.


  SuperAPI''s developer surface includes authentication, documentation, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: SuperAPI Plans Pricing
  plan_count: 2
  slug: superapi-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: SuperAPI Rate Limits
  slug: superapi-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SuperAPI Authentication
  slug: superapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SuperAPI Domain Security
  slug: superapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superapi
tags:
- Company
- API Gateway
- Caching
- Change Data Capture
- Performance
- Developer Tools
- Y Combinator
website: https://trysuperapi.com
---
