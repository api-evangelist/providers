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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: mitmproxy is a free and open source interactive HTTPS proxy for intercepting, inspecting, modifying, and replaying HTTP and HTTPS traffic. It provides console-based, web-based, and command-line interf
  name: Mitmproxy
  slug: mitmproxy
- description: mitmweb is the web-based interface for mitmproxy, providing a graphical user interface in the browser for intercepting and inspecting HTTP and HTTPS traffic flows.
  name: Mitmweb
  slug: mitmweb
- description: mitmdump is the command-line companion to mitmproxy, providing tcpdump-like functionality for HTTP and HTTPS traffic. It can be used for scripted traffic manipulation and automated testing workflows.
  name: Mitmdump
  slug: mitmdump
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/mitmproxy/plans/mitmproxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mitmproxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mitmproxy/rate-limits/mitmproxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mitmproxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mitmproxy/finops/mitmproxy-finops.yml
  title: ''
  type: FinOps
  url: finops/mitmproxy-finops.yml
- group: auth
  href: https://artifacts.apis.io/mitmproxy/security/mitmproxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitmproxy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mitmproxy
- group: company
  title: ''
  type: Website
  url: https://mitmproxy.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mitmproxy.org/stable/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mitmproxy/mitmproxy
- group: company
  title: ''
  type: Blog
  url: https://mitmproxy.org/posts/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/mitmproxy/mitmproxy/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/mitmproxy/mitmproxy/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/mitmproxy/mitmproxy/blob/main/LICENSE
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/mitmproxy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/maboroshi_inc
- group: commercial
  href: https://artifacts.apis.io/mitmproxy/terms/mitmproxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mitmproxy-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mitmproxy/data-license/mitmproxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mitmproxy-data-license.yml
created: '2026-03-26'
description: mitmproxy is a free and open source interactive HTTPS proxy that allows developers and security researchers to intercept, inspect, modify, and replay HTTP and HTTPS traffic flows. It includes mitmproxy (interactive console), mitmweb (web-based interface), and mitmdump (command-line tool), providing powerful capabilities for debugging, testing, and analyzing API traffic and web applications.
finops:
- has_sources: false
  method: generated
  name: Mitmproxy Finops
  primary_unit: request
  service_category: API
  slug: mitmproxy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mitmproxy.png
layout: provider
modified: '2026-04-28'
name: Mitmproxy
nav: Providers
network: true
overview: 'Mitmproxy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, HTTP Debugging, HTTPS Proxy, Open Source, and Security Testing.


  Mitmproxy''s developer surface includes documentation, GitHub presence, engineering blog, release notes, and 12 more developer resources.'
plans:
- name: Mitmproxy Plans Pricing
  plan_count: 3
  slug: mitmproxy-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Mitmproxy Rate Limits
  slug: mitmproxy-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mitmproxy/mitmproxy-2026-06-20T185616.png
security:
- kind: domain-security
  name: Mitmproxy Domain Security
  slug: mitmproxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mitmproxy
tags:
- API Testing
- HTTP Debugging
- HTTPS Proxy
- Open Source
- Security Testing
- Traffic Analysis
- Traffic Interception
website: https://mitmproxy.org
---
