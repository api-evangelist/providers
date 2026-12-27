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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: NASCAR Agentic Access
  operation_count: 41
  slug: nascar-agentic-access
  summary_line: 41 operations · 1 acting · 1 human-in-the-loop
api_count: 12
apis:
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Companies API from NASCAR — 3 operation(s) for companies.
  name: NASCAR Companies API
  slug: nascar-companies-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Drivers API from NASCAR — 2 operation(s) for drivers.
  name: NASCAR Drivers API
  slug: nascar-drivers-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The EntryList API from NASCAR — 1 operation(s) for entrylist.
  name: NASCAR EntryList API
  slug: nascar-entrylist-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Inspection API from NASCAR — 5 operation(s) for inspection.
  name: NASCAR Inspection API
  slug: nascar-inspection-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Live API from NASCAR — 7 operation(s) for live.
  name: NASCAR Live API
  slug: nascar-live-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Points API from NASCAR — 3 operation(s) for points.
  name: NASCAR Points API
  slug: nascar-points-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Races API from NASCAR — 5 operation(s) for races.
  name: NASCAR Races API
  slug: nascar-races-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Series API from NASCAR — 2 operation(s) for series.
  name: NASCAR Series API
  slug: nascar-series-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Stats API from NASCAR — 4 operation(s) for stats.
  name: NASCAR Stats API
  slug: nascar-stats-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Tracks API from NASCAR — 3 operation(s) for tracks.
  name: NASCAR Tracks API
  slug: nascar-tracks-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The TrackTemp API from NASCAR — 3 operation(s) for tracktemp.
  name: NASCAR TrackTemp API
  slug: nascar-tracktemp-api
- baseURL: https://feed.nascar.com
  baseurl_source: spec
  description: The Weekend API from NASCAR — 3 operation(s) for weekend.
  name: NASCAR Weekend API
  slug: nascar-weekend-api
artifact_total: 32
collections:
- collection_type: open
  name: NASCAR Feed Companies API
  slug: open-nascar-companies-api
- collection_type: open
  name: NASCAR Feed Companies Drivers API
  slug: open-nascar-drivers-api
- collection_type: open
  name: NASCAR Feed Companies EntryList API
  slug: open-nascar-entrylist-api
- collection_type: open
  name: NASCAR Feed Companies Inspection API
  slug: open-nascar-inspection-api
- collection_type: open
  name: NASCAR Feed Companies Live API
  slug: open-nascar-live-api
- collection_type: open
  name: NASCAR Feed Companies Points API
  slug: open-nascar-points-api
- collection_type: open
  name: NASCAR Feed Companies Races API
  slug: open-nascar-races-api
- collection_type: open
  name: NASCAR Feed Companies Series API
  slug: open-nascar-series-api
- collection_type: open
  name: NASCAR Feed Companies Stats API
  slug: open-nascar-stats-api
- collection_type: open
  name: NASCAR Feed Companies Tracks API
  slug: open-nascar-tracks-api
- collection_type: open
  name: NASCAR Feed Companies TrackTemp API
  slug: open-nascar-tracktemp-api
- collection_type: open
  name: NASCAR Feed Companies Weekend API
  slug: open-nascar-weekend-api
- collection_type: open
  name: NASCAR Feed API
  slug: open-nascar
common:
- group: commercial
  href: https://artifacts.apis.io/nascar/plans/nascar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nascar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nascar/rate-limits/nascar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nascar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nascar/finops/nascar-finops.yml
  title: ''
  type: FinOps
  url: finops/nascar-finops.yml
- group: agent
  href: https://artifacts.apis.io/nascar/agentic-access/nascar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nascar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nascar/security/nascar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nascar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nascar
- group: company
  title: ''
  type: Website
  url: https://www.nascar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://feed.nascar.com/swagger/ui/index
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nascar.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nascar.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/nascar/privacy/nascar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nascar-privacy-policy.yml
created: '2025-02-06'
description: NASCAR, the National Association for Stock Car Auto Racing, is a professional auto racing organization that sanctions and governs multiple racing series, including the popular NASCAR Cup Series. NASCAR exposes a feed API documented via Swagger that delivers race results, standings, schedules, driver and team information, and other motorsport data for partners, broadcasters, and fans.
finops:
- has_sources: false
  method: generated
  name: NASCAR Finops
  primary_unit: request
  service_category: API
  slug: nascar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nascar.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nascar.com over HTTP.
  name: NASCAR MCP Server
  slug: nascar
modified: '2026-05-19'
name: NASCAR
nav: Providers
network: true
overview: 'NASCAR is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Companies API, Drivers API, EntryList API, and 9 more. Tagged areas include Auto Racing, Sports, Stock Cars, Motorsports, and Race Results.


  The NASCAR catalog on APIs.io includes 1 Spectral governance ruleset.


  NASCAR''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: NASCAR Plans Pricing
  plan_count: 3
  slug: nascar-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: NASCAR Rate Limits
  slug: nascar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: NASCAR API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: nascar-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 16.3
    discoverability: 65.0
    operational_transparency: 7.1
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nascar/nascar-2026-06-20T185957.png
security:
- kind: domain-security
  name: NASCAR Domain Security
  slug: nascar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nascar
tags:
- Auto Racing
- Sports
- Stock Cars
- Motorsports
- Race Results
- Schedule
website: https://www.nascar.com/
---
