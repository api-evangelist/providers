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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A customer-only HTTP API host operated by GoSecure (formerly CounterTack) behind the GoSecure Titan platform. The host answers HTTP 401 on every path probed — including /robots.txt and every /.well-kn
  name: GoSecure Titan Platform API
  slug: gosecure-titan-platform-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gosecure.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.gosecure.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.gosecure.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoSecure
- group: start
  title: ''
  type: Login
  url: https://titan.gosecure.net/
- group: auth
  href: https://artifacts.apis.io/countertack/authentication/countertack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/countertack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/countertack/scopes/countertack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/countertack-scopes.yml
- group: agent
  href: https://artifacts.apis.io/countertack/well-known/countertack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/countertack-well-known.yml
- group: auth
  href: https://artifacts.apis.io/countertack/well-known/countertack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/countertack-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.gosecure.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/countertack/security/countertack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/countertack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/countertack/security/countertack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countertack-domain-security.yml
- group: design
  href: https://artifacts.apis.io/countertack/conformance/countertack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/countertack-conformance.yml
- group: design
  href: https://artifacts.apis.io/countertack/lifecycle/countertack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/countertack-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/countertack/plans/countertack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/countertack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/countertack/rate-limits/countertack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/countertack-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/countertack/packages/countertack-packages.yml
  title: ''
  type: Packages
  url: packages/countertack-packages.yml
- group: agent
  href: https://artifacts.apis.io/countertack/llms/countertack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/countertack-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/countertack_stock/
coverage:
  checked: '2026-08-11'
  detail: CounterTack now trades as GoSecure, and its live Titan API host api.gosecure.net returns HTTP 401 on every path probed — including /robots.txt and every /.well-known/ path — while the Titan console sits behind a Keycloak tenant login, so the contract and reference are reachable only by an existing GoSecure customer.
  evidence:
  - status: 401
    url: https://api.gosecure.net/openapi.json
  - status: 401
    url: https://api.gosecure.net/robots.txt
  - status: 200
    url: https://titan.gosecure.net/
  - status: 200
    url: https://www.gosecure.ai/sitemap.xml
  - status: 0
    url: https://countertack.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-11'
description: 'CounterTack, Inc. was a Waltham, Massachusetts endpoint detection and response (EDR) vendor whose Sentinel and Endpoint Threat Platform products applied behavioral analysis, memory forensics and machine learning to detect zero-days, rootkits and advanced persistent threats. In June 2018 CounterTack acquired its channel partner GoSecure, a managed detection and response (MDR) provider, and in March 2019 rebranded the combined company as "GoSecure powered by CounterTack"; the CounterTack name has since been retired in favour of GoSecure, which today markets a managed extended detection and response (MXDR) service and the GoSecure Titan platform covering EDR, IDR, NGAV, SIEM and professional services. The CounterTack surface is therefore historical: countertack.com still resolves to GoSecure infrastructure but serves no valid certificate, and the living platform is customer-only behind a Keycloak single sign-on at titan.gosecure.net.'
image: https://www.gosecure.ai/images/sharing/gosecure-facebook.jpg
layout: provider
modified: '2026-10-06'
name: CounterTack
nav: Providers
network: true
overview: 'CounterTack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Endpoint Security, and Endpoint Detection and Response.


  CounterTack''s developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
plans:
- name: CounterTack Plans Pricing
  plan_count: 0
  slug: countertack-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: CounterTack Rate Limits
  slug: countertack-rate-limits
scopes:
- name: CounterTack Scopes
  scope_count: 13
  slug: countertack-scopes
  summary_line: 13 scopes · authorizationCode/clientCredentials/deviceCode/implicit/password
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/countertack/countertack-2026-09-02T145151.png
security:
- kind: authentication
  name: CounterTack Authentication
  slug: countertack-authentication
  summary_line: openIdConnect/oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: CounterTack Domain Security
  slug: countertack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CounterTack Vulnerability Disclosure
  slug: countertack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: countertack
tags:
- Company
- Security
- Cybersecurity
- Endpoint Security
- Endpoint Detection and Response
- Managed Detection and Response
- Threat Detection
- Incident Response
- SIEM
website: https://www.gosecure.ai/
---
