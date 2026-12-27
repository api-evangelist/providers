---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Datalastic Agentic Access
  operation_count: 12
  slug: datalastic-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Past AIS positions for vessels and zones.
  name: Datalastic Historical API
  slug: datalastic-historical-api
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Real-time AIS vessel position and voyage data.
  name: Datalastic Live Tracking API
  slug: datalastic-live-tracking-api
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Global maritime port search.
  name: Datalastic Ports API
  slug: datalastic-ports-api
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Asynchronous bulk report jobs and account usage statistics.
  name: Datalastic Reports and Usage API
  slug: datalastic-reports-and-usage-api
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Static ship specifications and vessel search.
  name: Datalastic Vessel Data API
  slug: datalastic-vessel-data-api
- baseURL: https://api.datalastic.com/api/v0
  baseurl_source: declared
  description: Vessels within a radius of a point, port, or moving vessel.
  name: Datalastic Zone Traffic API
  slug: datalastic-zone-traffic-api
artifact_total: 21
collections:
- collection_type: open
  name: Datalastic Maritime Historical API
  slug: open-datalastic-historical-api
- collection_type: open
  name: Datalastic Maritime Historical Live Tracking API
  slug: open-datalastic-live-tracking-api
- collection_type: open
  name: Datalastic Maritime Historical Ports API
  slug: open-datalastic-ports-api
- collection_type: open
  name: Datalastic Maritime Historical Reports and Usage API
  slug: open-datalastic-reports-and-usage-api
- collection_type: open
  name: Datalastic Maritime Historical Vessel Data API
  slug: open-datalastic-vessel-data-api
- collection_type: open
  name: Datalastic Maritime Historical Zone Traffic API
  slug: open-datalastic-zone-traffic-api
- collection_type: open
  name: Datalastic Maritime API
  slug: open-datalastic
common:
- group: other
  href: https://artifacts.apis.io/datalastic/capabilities/datalastic-capability-edges.yml
  title: Datalastic Business Capability Map
  type: CapabilityMap
  url: capabilities/datalastic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datalastic/agentic-access/datalastic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datalastic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datalastic/security/datalastic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalastic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datalastic/authentication/datalastic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datalastic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datalastic/
- group: company
  title: ''
  type: Website
  url: https://datalastic.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datalastic.com/
- group: docs
  title: ''
  type: APIReference
  url: https://datalastic.com/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://datalastic.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/datalastic/plans/datalastic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datalastic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datalastic/rate-limits/datalastic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datalastic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datalastic/finops/datalastic-finops.yml
  title: ''
  type: FinOps
  url: finops/datalastic-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://datalastic.com/blog/
created: '2026-07-11'
description: Datalastic is a maritime data API providing real-time AIS vessel tracking, historical ship movements, vessel specifications, and global port data over a simple REST interface. A database of 750,000+ ships is queryable by MMSI, IMO, or UUID for live position, speed, course, heading, destination, and ETA, plus zone traffic monitoring around any coordinate or port, up to 31 days of historical track per request, vessel and port finder search, and asynchronous bulk reports. Access is subscription-based with a monthly credit model and api-key authentication.
finops:
- has_sources: true
  method: generated
  name: Datalastic Finops
  primary_unit: ''
  service_category: Maritime Data and Vessel Tracking
  slug: datalastic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datalastic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datalastic.com over HTTP; 25 tools listed.
  name: Datalastic MCP Server
  slug: datalastic
modified: '2026-07-11'
name: Datalastic
nav: Providers
network: true
overview: 'Datalastic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Historical API, Live Tracking API, Ports API, and 3 more. Tagged areas include Vessel Tracking, Maritime, AIS, Ships, and Ports.


  The Datalastic catalog on APIs.io includes 1 Spectral governance ruleset.


  Datalastic''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Datalastic Plans Pricing
  plan_count: 6
  slug: datalastic-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 7
  name: Datalastic Rate Limits
  slug: datalastic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Datalastic API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 4
  slug: datalastic-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 7.1
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datalastic/datalastic-2026-07-25T211330.png
security:
- kind: authentication
  name: Datalastic Authentication
  slug: datalastic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Datalastic Domain Security
  slug: datalastic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datalastic
tags:
- Vessel Tracking
- Maritime
- AIS
- Ships
- Ports
- Shipping
website: https://datalastic.com
---
