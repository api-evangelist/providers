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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Charles Proxy is a cross-platform desktop HTTP proxy and monitor that sits between client applications and the Internet to capture, inspect, and modify traffic. It supports SSL proxying with certifica
  name: Charles Proxy
  slug: charles-proxy
- description: Charles Proxy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Charles Proxy API
  slug: charles-proxy-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/charles-proxy/rules/charles-proxy-rules.yml
  title: ''
  type: Spectral
  url: rules/charles-proxy-rules.yml
- group: design
  href: https://artifacts.apis.io/charles-proxy/vocabulary/charles-proxy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/charles-proxy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/charles-proxy/conformance/charles-proxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charles-proxy-conformance.yml
- group: other
  href: https://artifacts.apis.io/charles-proxy/hosts/charles-proxy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/charles-proxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/charles-proxy/vendors/charles-proxy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/charles-proxy-vendors.yml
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
- group: other
  href: https://artifacts.apis.io/charles-proxy/privacy/charles-proxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charles-proxy-privacy-policy.yml
coverage:
  checked: '2026-12-19'
  detail: Documentation pages exist but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://www.charlesproxy.com/documentation/
  reason: no-machine-readable-spec
  state: unreadable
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
overview: 'Charles Proxy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Debugging, API Testing, Developer Tools, HTTP Debugging, and HTTP Proxy.


  The Charles Proxy catalog on APIs.io includes 1 Spectral governance ruleset.


  Charles Proxy''s developer surface includes documentation, pricing, support, and 14 more developer resources.'
plans:
- name: Charles Proxy Plans Pricing
  plan_count: 3
  slug: charles-proxy-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Charles Proxy Rate Limits
  slug: charles-proxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Charles Proxy API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: charles-proxy-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 22.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 22.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
