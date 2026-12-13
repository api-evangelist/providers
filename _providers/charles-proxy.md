---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Charles Proxy is a cross-platform desktop HTTP proxy and monitor that sits between client applications and the Internet to capture, inspect, and modify traffic. It supports SSL proxying with certifica
  name: Charles Proxy
  slug: charles-proxy
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/charles-proxy/plans/charles-proxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charles-proxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charles-proxy/rate-limits/charles-proxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charles-proxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charles-proxy/finops/charles-proxy-finops.yml
  title: ''
  type: FinOps
  url: finops/charles-proxy-finops.yml
- group: auth
  href: https://artifacts.apis.io/charles-proxy/security/charles-proxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charles-proxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.charlesproxy.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.charlesproxy.com/documentation/
- group: other
  title: ''
  type: Download
  url: https://www.charlesproxy.com/download/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.charlesproxy.com/buy/
- group: operate
  title: ''
  type: Support
  url: https://www.charlesproxy.com/documentation/faqs/
- group: design
  title: ''
  type: LatestVersion
  url: https://www.charlesproxy.com/latest-release/download.do
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charlesproxy.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.charlesproxy.com/news/
- group: other
  href: https://artifacts.apis.io/charles-proxy/privacy/charles-proxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charles-proxy-privacy-policy.yml
created: '2026-03-26'
description: Charles Proxy is an HTTP proxy and HTTP monitor that enables developers to view all HTTP and SSL/HTTPS traffic between their machine and the Internet, including requests, responses, and HTTP headers. It supports SSL proxying, bandwidth throttling, AJAX debugging, AMF inspection, breakpoints, content rewriting, and traffic recording for API debugging, testing, and development workflows on Windows, macOS, and Linux.
finops:
- has_sources: false
  method: generated
  name: Charles Proxy Finops
  primary_unit: request
  service_category: API
  slug: charles-proxy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charles-proxy.png
layout: provider
modified: '2026-04-23'
name: Charles Proxy
nav: Providers
network: true
overview: 'Charles Proxy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Debugging, API Testing, Developer Tools, HTTP Debugging, and HTTP Proxy.


  Charles Proxy''s developer surface includes documentation, pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: Charles Proxy Plans Pricing
  plan_count: 3
  slug: charles-proxy-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Charles Proxy Rate Limits
  slug: charles-proxy-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 17.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charles-proxy/charles-proxy-2026-06-20T174225.png
security:
- kind: domain-security
  name: Charles Proxy Domain Security
  slug: charles-proxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: charles-proxy
tags:
- API Debugging
- API Testing
- Developer Tools
- HTTP Debugging
- HTTP Proxy
- SSL Proxying
- Traffic Monitoring
- Web Development
website: https://www.charlesproxy.com
---
