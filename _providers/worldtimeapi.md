---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World Time API Agentic Access
  operation_count: 16
  slug: worldtimeapi-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Geo API from World Time API — 3 operation(s) for geo.
  name: World Time API Geo API
  slug: worldtimeapi-geo-api
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Geo.txt API from World Time API — 1 operation(s) for geo.txt.
  name: World Time API Geo.txt API
  slug: worldtimeapi-geo-txt-api
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Ip API from World Time API — 3 operation(s) for ip.
  name: World Time API Ip API
  slug: worldtimeapi-ip-api
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Ip.txt API from World Time API — 1 operation(s) for ip.txt.
  name: World Time API Ip.txt API
  slug: worldtimeapi-ip-txt-api
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Timezone API from World Time API — 7 operation(s) for timezone.
  name: World Time API Timezone API
  slug: worldtimeapi-timezone-api
- baseURL: https://timeapi.world/api
  baseurl_source: declared
  description: The Timezone.txt API from World Time API — 1 operation(s) for timezone.txt.
  name: World Time API Timezone.txt API
  slug: worldtimeapi-timezone-txt-api
artifact_total: 25
collections:
- collection_type: open
  name: World Time Geo API
  slug: open-worldtimeapi-geo-api
- collection_type: open
  name: World Time Geo Geo.txt API
  slug: open-worldtimeapi-geo-txt-api
- collection_type: open
  name: World Time Geo Ip API
  slug: open-worldtimeapi-ip-api
- collection_type: open
  name: World Time Geo Ip.txt API
  slug: open-worldtimeapi-ip-txt-api
- collection_type: open
  name: World Time Geo Timezone API
  slug: open-worldtimeapi-timezone-api
- collection_type: open
  name: World Time Geo Timezone.txt API
  slug: open-worldtimeapi-timezone-txt-api
common:
- group: other
  href: https://artifacts.apis.io/worldtimeapi/capabilities/worldtimeapi-capability-edges.yml
  title: World Time API Business Capability Map
  type: CapabilityMap
  url: capabilities/worldtimeapi-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sleeyax/world-time-api/issues
- group: agent
  href: https://artifacts.apis.io/worldtimeapi/agentic-access/worldtimeapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldtimeapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldtimeapi/security/worldtimeapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldtimeapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timeapi.world/
- group: docs
  title: ''
  type: Documentation
  url: https://timeapi.world/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sleeyax/world-time-api
- group: company
  title: ''
  type: Blog
  url: https://dev.to/sleeyax/i-built-a-better-world-time-api-14mh
- group: commercial
  title: ''
  type: Pricing
  url: https://timeapi.world/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/sleeyax
- group: commercial
  href: https://artifacts.apis.io/worldtimeapi/plans/worldtimeapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldtimeapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/worldtimeapi/rate-limits/worldtimeapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldtimeapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldtimeapi/finops/worldtimeapi-finops.yml
  title: ''
  type: FinOps
  url: finops/worldtimeapi-finops.yml
created: 2026-06-13
description: World Time API (timeapi.world) is a free REST API that provides current time, timezone information, UTC offset, DST status, and Unix epoch time for any timezone or IP address. Originally hosted at worldtimeapi.org (now sunset), the service continues as a source-available, drop-in compatible successor built on Cloudflare Workers with p99 latency under 40ms. It supports 537 IANA timezones, IP-to-timezone conversion, and IP geolocation. The API returns JSON or plain-text responses and requires no authentication on the free tier.
examples:
- key_count: 4
  name: Geo Lookup
  slug: geo-lookup
- key_count: 4
  name: Ip Lookup
  slug: ip-lookup
- key_count: 4
  name: Three Part Timezone Lookup
  slug: three-part-timezone-lookup
- key_count: 4
  name: Timezone Lookup
  slug: timezone-lookup
finops:
- has_sources: false
  method: generated
  name: World Time API Finops
  primary_unit: ''
  service_category: ''
  slug: worldtimeapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/worldtimeapi.png
json_schemas:
- name: DateTimeJsonResponse
  property_count: 15
  slug: datetime-response
- name: GeoJsonResponse
  property_count: 15
  slug: geo-response
jsonld:
- class_count: 0
  name: Worldtimeapi Context
  property_count: 31
  slug: worldtimeapi-context
layout: provider
modified: '2026-06-13'
name: World Time API
nav: Providers
network: true
overview: 'World Time API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Geo API, Geo.txt API, Ip API, and 3 more. Tagged areas include Time, Timezone, World Time, UTC, and DST.


  The World Time API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Time API''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: World Time API Plans Pricing
  plan_count: 5
  slug: worldtimeapi-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: World Time API Rate Limits
  slug: worldtimeapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: World Time API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: worldtimeapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 28.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 53.6
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/worldtimeapi/worldtimeapi-2026-06-20T201622.png
security:
- kind: domain-security
  name: World Time API Domain Security
  slug: worldtimeapi-domain-security
  summary_line: TLSv1.3
slug: worldtimeapi
tags:
- Time
- Timezone
- World Time
- UTC
- DST
- Daylight Saving Time
- IP Geolocation
- Unix Epoch
website: https://timeapi.world/
---
