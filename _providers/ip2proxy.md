---
access_model:
  confidence: high
  label: Paid prepaid credits (WSP $50 / 10,000 credits); existing customers only — new registrations closed
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.ip2location.com/web-service/ip2proxy
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful GET endpoint at api.ip2proxy.com that looks up an IPv4 or IPv6 address and returns whether it is a proxy, its proxy type (VPN, TOR, DCH, PUB, WEB, SES, RES) and, depending on the PX package, c
  name: IP2Proxy
  slug: ip2proxy
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/ip2proxy/conformance/ip2proxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip2proxy-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ip2proxy/plans/ip2proxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ip2proxy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ip2proxy/conventions/ip2proxy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ip2proxy-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.ip2location.com/web-service/ip2proxy
- group: design
  href: https://artifacts.apis.io/ip2proxy/lifecycle/ip2proxy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ip2proxy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ip2proxy/errors/ip2proxy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip2proxy-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/ip2proxy/llms/ip2proxy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip2proxy-llms.txt
- group: other
  href: https://artifacts.apis.io/ip2proxy/hosts/ip2proxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip2proxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/ip2proxy/vendors/ip2proxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ip2proxy-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip2proxy/packages/ip2proxy-packages.yml
  title: ''
  type: SDKs
  url: packages/ip2proxy-packages.yml
- group: build
  href: https://artifacts.apis.io/ip2proxy/packages/ip2proxy-packages.yml
  title: ''
  type: Packages
  url: packages/ip2proxy-packages.yml
- group: auth
  href: https://artifacts.apis.io/ip2proxy/security/ip2proxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip2proxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ip2location.com/web-service/ip2proxy
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ip2location.com/development-libraries
- group: docs
  title: ''
  type: Documentation
  url: https://www.ip2location.com/documentation/main
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ip2location.com/documentation/ip2proxy-libraries/c/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.ip2location.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ip2location/
- group: start
  title: ''
  type: Login
  url: https://www.ip2location.com/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ip2location.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ip2location.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ip2location.com/
- group: other
  title: ''
  type: Successor
  url: https://www.ip2location.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ip2location.com/web-service/ip2proxy
coverage:
  checked: '2026-12-06'
  detail: IP2Proxy Web Service at https://api.ip2proxy.com answers 401 without a key, publishes no OpenAPI, and its page states IP2Location no longer accepts new registrations (new users are sent to ip2location.io), so only existing customers can call it.
  evidence:
  - status: 401
    url: https://api.ip2proxy.com/
  - status: 200
    url: https://www.ip2location.com/web-service/ip2proxy
  reason: auth-required
  state: gated
created: '2026-05-28'
description: IP2Proxy Proxy Detection Web Service from IP2Location is a hosted REST API that detects anonymous proxies, VPNs, Tor exit nodes, data center ranges, search engine robots and residential proxies by IP address, returning proxy type, location, ISP, usage type, ASN, last-seen and threat data in JSON or XML across PX1-PX11 packages billed in prepaid query credits. IP2Location no longer accepts new registrations for this service and points new users to IP2Location.io; existing customers keep their API keys.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ip2proxy.png
layout: provider
modified: '2026-12-06'
name: IP2Proxy
nav: Providers
network: true
overview: 'IP2Proxy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IP Intelligence, Proxy Detection, VPN Detection, Fraud Prevention, and Cybersecurity.


  IP2Proxy''s developer surface includes documentation, getting-started guide, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: IP2Proxy Plans Pricing
  plan_count: 3
  slug: ip2proxy-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: IP2Proxy Rate Limits
  slug: ip2proxy-rate-limits
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 32.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 32.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ip2proxy/ip2proxy-2026-06-20T183542.png
security:
- kind: domain-security
  name: IP2Proxy Domain Security
  slug: ip2proxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ip2proxy
tags:
- IP Intelligence
- Proxy Detection
- VPN Detection
- Fraud Prevention
- Cybersecurity
- Public APIs
website: https://www.ip2location.com/web-service/ip2proxy
---
