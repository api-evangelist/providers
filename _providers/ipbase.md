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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 42.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API providing geolocation, timezone, currency, connection, and security data for IPv4 and IPv6 addresses. Returns location coordinates, city, region, country, ISP, ASN, proxy/VPN/Tor detection, a
  name: ipbase IP Geolocation API
  slug: ipbase-ip-geolocation-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/ipbase/security/ipbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipbase.com
- group: docs
  title: ''
  type: Documentation
  url: https://ipbase.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/everapihq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everapi/
- group: commercial
  title: ''
  type: Pricing
  url: https://ipbase.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://ipbase.freshstatus.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/everapi
- group: commercial
  href: https://artifacts.apis.io/ipbase/plans/ipbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ipbase/rate-limits/ipbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipbase/finops/ipbase-finops.yml
  title: ''
  type: FinOps
  url: finops/ipbase-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ipbase.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: ipbase is an IP geolocation REST API providing accurate location, currency, timezone, connection type, proxy/VPN detection, and security threat data for any IPv4 or IPv6 address. Operated by Everapi GmbH, the API serves businesses needing programmatic IP address intelligence for fraud detection, content localization, and data-driven decisions.
finops:
- has_sources: false
  method: generated
  name: ipbase Finops
  primary_unit: ''
  service_category: ''
  slug: ipbase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ipbase.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.ipbase.com over HTTP; 5 tools listed.
  name: ipbase MCP Server
  slug: ipbase
modified: '2026-06-13'
name: ipbase
nav: Providers
network: true
overview: 'ipbase is listed with 1 API on the [APIs.io](https://apis.io/) network: IP Geolocation API. Tagged areas include IP Geolocation, IP Address, Geolocation, Security, and VPN Detection.


  ipbase''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: ipbase Plans Pricing
  plan_count: 5
  slug: ipbase-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: ipbase Rate Limits
  slug: ipbase-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 24.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 22.2
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ipbase/ipbase-2026-06-20T183549.png
security:
- kind: domain-security
  name: ipbase Domain Security
  slug: ipbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ipbase
tags:
- IP Geolocation
- IP Address
- Geolocation
- Security
- VPN Detection
- Proxy Detection
- Timezone
- Currency
- ASN
- Threat Intelligence
website: https://ipbase.com
---
