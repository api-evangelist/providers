---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Portcast Agentic Access
  operation_count: 13
  slug: portcast-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.portcast.io/api/v2/eta
  baseurl_source: declared
  description: Manage custom augmentation data on a bookmark.
  name: Portcast Augmentation API
  slug: portcast-augmentation-api
- baseURL: https://api.portcast.io/api/v2/eta
  baseurl_source: declared
  description: Container route, risks, and terminal data sub-APIs.
  name: Portcast Container Detail API
  slug: portcast-container-detail-api
- baseURL: https://api.portcast.io/api/v2/eta
  baseurl_source: declared
  description: Supported carrier SCAC reference data.
  name: Portcast Reference API
  slug: portcast-reference-api
- baseURL: https://api.portcast.io/api/v2/eta
  baseurl_source: declared
  description: Retrieve tracking results, predicted ETA/ETD, and milestones.
  name: Portcast Tracking Data API
  slug: portcast-tracking-data-api
- baseURL: https://api.portcast.io/api/v2/eta
  baseurl_source: declared
  description: Start tracking an ocean shipment.
  name: Portcast Tracking Upload API
  slug: portcast-tracking-upload-api
artifact_total: 18
collections:
- collection_type: open
  name: Portcast Container Tracking Augmentation API
  slug: open-portcast-augmentation-api
- collection_type: open
  name: Portcast Container Tracking Augmentation Container Detail API
  slug: open-portcast-container-detail-api
- collection_type: open
  name: Portcast Container Tracking Augmentation Reference API
  slug: open-portcast-reference-api
- collection_type: open
  name: Portcast Container Tracking Augmentation Tracking Data API
  slug: open-portcast-tracking-data-api
- collection_type: open
  name: Portcast Container Tracking Augmentation Tracking Upload API
  slug: open-portcast-tracking-upload-api
- collection_type: open
  name: Portcast Container Tracking API
  slug: open-portcast
common:
- group: company
  title: ''
  type: Blog
  url: https://www.portcast.io/blog
- group: other
  href: https://artifacts.apis.io/portcast/capabilities/portcast-capability-edges.yml
  title: Portcast Business Capability Map
  type: CapabilityMap
  url: capabilities/portcast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portcast/agentic-access/portcast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portcast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/portcast/security/portcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portcast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/portcast/authentication/portcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portcast-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portcast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portcast
- group: company
  title: ''
  type: Website
  url: https://www.portcast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://portcast.stoplight.io/docs/portcast-api/
- group: commercial
  href: https://artifacts.apis.io/portcast/plans/portcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/portcast/rate-limits/portcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portcast/finops/portcast-finops.yml
  title: ''
  type: FinOps
  url: finops/portcast-finops.yml
created: '2026-06-21'
description: Portcast is a predictive supply-chain visibility platform whose Container Tracking API delivers the full journey of an ocean container - milestones, vessel schedules, port codes, and machine-learning predicted ETAs and ETDs - in a single JSON response, tracked by container number, bill of lading, or booking number plus carrier SCAC, with push (webhook) callbacks on every update.
finops:
- has_sources: true
  method: generated
  name: Portcast Finops
  primary_unit: ''
  service_category: Supply Chain and Logistics
  slug: portcast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portcast.png
layout: provider
modified: '2026-10-06'
name: Portcast
nav: Providers
network: true
overview: 'Portcast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Augmentation API, Container Detail API, Reference API, and 2 more. Tagged areas include Supply Chain, Container Tracking, Logistics, Predictive ETA, and Ocean Freight.


  The Portcast catalog on APIs.io includes 1 Spectral governance ruleset.


  Portcast''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Portcast Plans Pricing
  plan_count: 2
  slug: portcast-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Portcast Rate Limits
  slug: portcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Portcast API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: portcast-rules
score:
  band: thin
  composite: 28.9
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
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.1
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/portcast/portcast-2026-09-02T151804.png
security:
- kind: authentication
  name: Portcast Authentication
  slug: portcast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Portcast Domain Security
  slug: portcast-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: portcast
tags:
- Supply Chain
- Container Tracking
- Logistics
- Predictive ETA
- Ocean Freight
- Freight
website: https://www.portcast.io/
---
