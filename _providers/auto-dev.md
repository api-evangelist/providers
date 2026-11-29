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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Auto.dev Agentic Access
  operation_count: 5
  slug: auto-dev-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Dealers API from Auto.dev — 1 operation(s) for dealers.
  name: Auto.dev Dealers API
  slug: auto-dev-dealers-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Listings API from Auto.dev — 2 operation(s) for listings.
  name: Auto.dev Listings API
  slug: auto-dev-listings-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Market Value API from Auto.dev — 1 operation(s) for market value.
  name: Auto.dev Market Value API
  slug: auto-dev-market-value-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Recalls API from Auto.dev — 1 operation(s) for recalls.
  name: Auto.dev Recalls API
  slug: auto-dev-recalls-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The VIN Decoding API from Auto.dev — 2 operation(s) for vin decoding.
  name: Auto.dev VIN Decoding API
  slug: auto-dev-vin-decoding-api
artifact_total: 19
collections:
- collection_type: open
  name: Auto.dev Dealers API
  slug: open-auto-dev-dealers-api
- collection_type: open
  name: Auto.dev Dealers Listings API
  slug: open-auto-dev-listings-api
- collection_type: open
  name: Auto.dev Dealers Market Value API
  slug: open-auto-dev-market-value-api
- collection_type: open
  name: Auto.dev Dealers Recalls API
  slug: open-auto-dev-recalls-api
- collection_type: open
  name: Auto.dev Dealers VIN Decoding API
  slug: open-auto-dev-vin-decoding-api
- collection_type: open
  name: Auto.dev API
  slug: open-auto-dev
common:
- group: other
  href: https://artifacts.apis.io/auto-dev/capabilities/auto-dev-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/auto-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/agentic-access/auto-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auto-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/auto-dev/security/auto-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auto-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/auto-dev/authentication/auto-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auto-dev-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drivly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auto-dev
- group: company
  title: ''
  type: Website
  url: https://www.auto.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.auto.dev
- group: commercial
  href: https://artifacts.apis.io/auto-dev/plans/auto-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auto-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/auto-dev/rate-limits/auto-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/auto-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/auto-dev/finops/auto-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/auto-dev-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.auto.dev/blog/rss.xml
created: '2026-06-21'
description: Auto.dev provides automotive data APIs for developers and AI agents, including global VIN decoding, used-car vehicle listings with real-time market pricing and dealer data, vehicle specifications, photos, and NHTSA safety recalls. The REST API is served from https://api.auto.dev with API key authentication.
finops:
- has_sources: true
  method: generated
  name: Auto.dev Finops
  primary_unit: ''
  service_category: Web and Data
  slug: auto-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auto-dev.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.auto.dev over HTTP.
  name: Auto.dev MCP Server
  slug: auto-dev
modified: '2026-06-21'
name: Auto.dev
nav: Providers
network: true
overview: 'Auto.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dealers API, Listings API, Market Value API, and 2 more. Tagged areas include Automotive, Vehicle Data, VIN Decoding, Vehicle Listings, and Recalls.


  The Auto.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Auto.dev''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Auto.dev Plans Pricing
  plan_count: 3
  slug: auto-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Auto.dev Rate Limits
  slug: auto-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Auto.dev API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: auto-dev-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 31.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 31.0
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/auto-dev/auto-dev-2026-07-25T201815.png
security:
- kind: authentication
  name: Auto.dev Authentication
  slug: auto-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Auto.dev Domain Security
  slug: auto-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auto-dev
tags:
- Automotive
- Vehicle Data
- VIN Decoding
- Vehicle Listings
- Recalls
website: https://www.auto.dev
---
