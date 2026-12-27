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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pulse Grow Agentic Access
  operation_count: 19
  slug: pulse-grow-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to devices.
  name: Pulse Grow AllDevices API
  slug: pulse-grow-alldevices-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to devices.
  name: Pulse Grow Devices API
  slug: pulse-grow-devices-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to users.
  name: Pulse Grow Hub API
  slug: pulse-grow-hub-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to inviting users.
  name: Pulse Grow Invitation API
  slug: pulse-grow-invitation-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to light readings.
  name: Pulse Grow ProLightReading API
  slug: pulse-grow-prolightreading-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to devices.
  name: Pulse Grow Sensors API
  slug: pulse-grow-sensors-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to timeline events.
  name: Pulse Grow TimeLineEvent API
  slug: pulse-grow-timelineevent-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to timeline events.
  name: Pulse Grow TriggeredThreshold API
  slug: pulse-grow-triggeredthreshold-api
- baseURL: https://api.pulsegrow.com
  baseurl_source: declared
  description: A collection of API operations related to users.
  name: Pulse Grow User API
  slug: pulse-grow-user-api
artifact_total: 25
collections:
- collection_type: open
  name: Pulse Api AllDevices API
  slug: open-pulse-grow-alldevices-api
- collection_type: open
  name: Pulse Api AllDevices Devices API
  slug: open-pulse-grow-devices-api
- collection_type: open
  name: Pulse Api AllDevices Hub API
  slug: open-pulse-grow-hub-api
- collection_type: open
  name: Pulse Api AllDevices Invitation API
  slug: open-pulse-grow-invitation-api
- collection_type: open
  name: Pulse Api AllDevices ProLightReading API
  slug: open-pulse-grow-prolightreading-api
- collection_type: open
  name: Pulse Api AllDevices Sensors API
  slug: open-pulse-grow-sensors-api
- collection_type: open
  name: Pulse Api AllDevices TimeLineEvent API
  slug: open-pulse-grow-timelineevent-api
- collection_type: open
  name: Pulse Api AllDevices TriggeredThreshold API
  slug: open-pulse-grow-triggeredthreshold-api
- collection_type: open
  name: Pulse Api AllDevices User API
  slug: open-pulse-grow-user-api
- collection_type: open
  name: Pulse Api
  slug: open-pulse-grow
common:
- group: commercial
  href: https://artifacts.apis.io/pulse-grow/plans/pulse-grow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulse-grow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pulse-grow/rate-limits/pulse-grow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pulse-grow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pulse-grow/finops/pulse-grow-finops.yml
  title: ''
  type: FinOps
  url: finops/pulse-grow-finops.yml
- group: company
  title: ''
  type: Website
  url: https://pulsegrow.com
- group: agent
  href: https://artifacts.apis.io/pulse-grow/agentic-access/pulse-grow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pulse-grow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pulse-grow/security/pulse-grow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulse-grow-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pulsegrow
created: '2025-02-24'
description: The Pulse API is an HTTP API that is designed to interact with your pulse account and devices.
finops:
- has_sources: false
  method: generated
  name: Pulse Grow Finops
  primary_unit: request
  service_category: API
  slug: pulse-grow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pulse-grow.png
layout: provider
modified: '2026-09-16'
name: Pulse Grow
nav: Providers
network: true
overview: 'Pulse Grow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including AllDevices API, Devices API, Hub API, and 6 more. Tagged areas include Devices, Sensors, Hub, Monitoring, and Growing.


  The Pulse Grow catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Pulse Grow Plans Pricing
  plan_count: 3
  slug: pulse-grow-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Pulse Grow Rate Limits
  slug: pulse-grow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Pulse Grow API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: pulse-grow-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 24.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.8
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pulse-grow/pulse-grow-2026-06-20T192255.png
security:
- kind: domain-security
  name: Pulse Grow Domain Security
  slug: pulse-grow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pulse-grow
tags:
- Devices
- Sensors
- Hub
- Monitoring
- Growing
website: https://pulsegrow.com
---
