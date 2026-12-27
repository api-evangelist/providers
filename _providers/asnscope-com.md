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
    auth_clarity: open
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
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, unauthenticated JSON endpoint that returns the caller's current exit IP together with ASN and organisation, a datacenter-likelihood reading, reverse-geolocation (country, region, city, timezone)
  name: AsnScope IP check
  slug: asnscope-ip-check
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/asnscope-com/conventions/asnscope-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asnscope-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/asnscope-com/authentication/asnscope-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asnscope-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/asnscope-com/lifecycle/asnscope-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asnscope-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/asnscope-com/hosts/asnscope-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/asnscope-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/asnscope-com/vendors/asnscope-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/asnscope-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asnscope-com/security/asnscope-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asnscope-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asnscope.com/
- group: docs
  title: ''
  type: Documentation
  url: https://asnscope.com/en/tools
- group: other
  title: ''
  type: Methodology
  url: https://asnscope.com/en/methodology
- group: company
  title: ''
  type: Blog
  url: https://asnscope.com/en/articles
- group: operate
  title: ''
  type: Support
  url: https://asnscope.com/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asnscope.com/en/privacy
- group: other
  title: ''
  type: RSS
  url: https://asnscope.com/feed.xml
coverage:
  checked: '2026-12-24'
  detail: The /api/ip endpoint is live and returns real JSON, but AsnScope publishes no OpenAPI, AsyncAPI or GraphQL contract and no API-reference page describing the response shape; the docs site explicitly says "no endpoint addresses, no subscriptions, clients, config files or tutorials" and the generate-from-docs pass read zero pages with endpoint patterns, so no operation passed the verbatim gate.
  evidence:
  - status: 200
    url: https://asnscope.com/api/ip
  - status: 404
    url: https://asnscope.com/openapi.json
  - status: 200
    url: https://asnscope.com/en/tools
  - status: 200
    url: https://asnscope.com/en/data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: AsnScope is an independent measurement project that probes public network exits across several regions each day and publishes reachability, in-country rate, latency percentiles and operator mix as aggregate datasets with written analysis. The site also exposes a free JSON endpoint for a live check of the caller's exit IP, returning the IP, ASN and organisation plus a rough datacenter-likelihood grade. It does not sell, resell or broker network access; the measurement method is published so that results can be reproduced and challenged.
image: https://asnscope.com/assets/og-cover.png
layout: provider
modified: '2026-12-24'
name: AsnScope
nav: Providers
network: true
overview: 'AsnScope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP Lookup, ASN, Network Measurement, and Proxy.


  AsnScope''s developer surface includes authentication, documentation, engineering blog, support, and 9 more developer resources.'
plans:
- name: AsnScope Plans Pricing
  plan_count: 0
  slug: asnscope-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: AsnScope Rate Limits
  slug: asnscope-com-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AsnScope Authentication
  slug: asnscope-com-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: AsnScope Domain Security
  slug: asnscope-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: asnscope-com
tags:
- Company
- IP Lookup
- ASN
- Network Measurement
- Proxy
- Geolocation
- Reachability
- Datacenter Detection
website: https://asnscope.com/
---
