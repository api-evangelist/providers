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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A REST API that resolves IPv4/IPv6 addresses and Autonomous System Numbers to rich intelligence including geolocation, ISP/carrier details, company data, currency and time zone, and threat classificat
  name: IPregistry IP Geolocation and Threat Intelligence API
  slug: ipregistry-ip-geolocation-and-threat-intelligence-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/ipregistry/security/ipregistry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ipregistry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ipregistry/security/ipregistry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipregistry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipregistry.co
- group: docs
  title: ''
  type: Documentation
  url: https://ipregistry.co/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ipregistry
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ipregistry
- group: company
  title: ''
  type: Blog
  url: https://ipregistry.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ipregistry.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://ipregistry.co/status
- group: other
  title: ''
  type: X
  url: https://twitter.com/ipregistryco
- group: operate
  title: ''
  type: ChangeLog
  url: https://ipregistry.co/changelog
- group: commercial
  href: https://artifacts.apis.io/ipregistry/plans/ipregistry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipregistry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ipregistry/rate-limits/ipregistry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipregistry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipregistry/finops/ipregistry-finops.yml
  title: ''
  type: FinOps
  url: finops/ipregistry-finops.yml
- group: start
  href: https://artifacts.apis.io/ipregistry/blogs/blogs.json
  title: ''
  type: BlogIndex
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/ipregistry/json-ld/ipregistry-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/ipregistry-context.jsonld
created: '2026-06-12'
description: IPregistry provides a fast, reliable IP geolocation and threat intelligence REST API for looking up information associated with IPv4 or IPv6 addresses and Autonomous Systems (AS). The API returns location data, connection details, company and carrier information, time zone, currency, and comprehensive security threat assessments from over 220 OSINT threat feeds. It supports single and batch IP lookups, user-agent parsing, ASN queries, and optional EU-region routing for data residency compliance. All lookups are authenticated via API key and billed against prepaid credits that never expire.
finops:
- has_sources: false
  method: generated
  name: IPregistry Finops
  primary_unit: ''
  service_category: ''
  slug: ipregistry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ipregistry.png
jsonld:
- class_count: 4
  name: Ipregistry Context
  property_count: 76
  slug: ipregistry-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ipregistry.co over HTTP; 7 tools listed.
  name: IPregistry MCP Server
  slug: ipregistry
modified: '2026-06-12'
name: IPregistry
nav: Providers
network: true
overview: 'IPregistry is listed with 1 API on the [APIs.io](https://apis.io/) network: IP Geolocation and Threat Intelligence API. Tagged areas include IP Geolocation, Threat Intelligence, IP Address, ASN, and Carrier.


  The IPregistry catalog on APIs.io includes 1 JSON-LD context.


  IPregistry''s developer surface includes documentation, engineering blog, pricing, changelog, and 12 more developer resources.'
plans:
- name: IPregistry Plans Pricing
  plan_count: 6
  slug: ipregistry-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: IPregistry Rate Limits
  slug: ipregistry-rate-limits
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 20.4
      score: 16.3
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 29.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipregistry/ipregistry-2026-06-20T183556.png
security:
- kind: domain-security
  name: IPregistry Domain Security
  slug: ipregistry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IPregistry Vulnerability Disclosure
  slug: ipregistry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ipregistry
tags:
- IP Geolocation
- Threat Intelligence
- IP Address
- ASN
- Carrier
- Security
- Location Data
- User-Agent Parsing
- VPN Detection
- Proxy Detection
website: https://ipregistry.co
---
