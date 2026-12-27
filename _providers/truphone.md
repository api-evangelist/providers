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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Truphone (1GLOBAL) Agentic Access
  operation_count: 17
  slug: truphone-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- baseURL: https://iot.truphone.com/api
  baseurl_source: declared
  description: Data sessions, call detail records, status, and location updates.
  name: Truphone (1GLOBAL) Connectivity API
  slug: truphone-connectivity-api
- baseURL: https://iot.truphone.com/api
  baseurl_source: declared
  description: Connected device management and automation rules.
  name: Truphone (1GLOBAL) Devices API
  slug: truphone-devices-api
- baseURL: https://iot.truphone.com/api
  baseurl_source: declared
  description: Tags and custom attributes for organizing SIM fleets.
  name: Truphone (1GLOBAL) Organization API
  slug: truphone-organization-api
- baseURL: https://iot.truphone.com/api
  baseurl_source: declared
  description: Rate plans and SIM subscriptions.
  name: Truphone (1GLOBAL) Plans API
  slug: truphone-plans-api
- baseURL: https://iot.truphone.com/api
  baseurl_source: declared
  description: SIM / eSIM listing, retrieval, update, and lifecycle status changes.
  name: Truphone (1GLOBAL) SI Ms API
  slug: truphone-sims-api
artifact_total: 18
collections:
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal Connectivity API
  slug: open-truphone-connectivity-api
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal Connectivity Devices API
  slug: open-truphone-devices-api
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal Connectivity Organization API
  slug: open-truphone-organization-api
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal Connectivity Plans API
  slug: open-truphone-plans-api
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal Connectivity SIMs API
  slug: open-truphone-sims-api
- collection_type: open
  name: Truphone (1GLOBAL) IoT Portal API
  slug: open-truphone
common:
- group: company
  title: ''
  type: Blog
  url: https://www.1global.com/press
- group: other
  href: https://artifacts.apis.io/truphone/capabilities/truphone-capability-edges.yml
  title: Truphone (1GLOBAL) Business Capability Map
  type: CapabilityMap
  url: capabilities/truphone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/truphone/agentic-access/truphone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truphone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truphone/security/truphone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truphone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truphone/authentication/truphone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truphone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Truphone
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1global
- group: company
  title: ''
  type: Website
  url: https://www.1global.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.1global.com
- group: commercial
  href: https://artifacts.apis.io/truphone/plans/truphone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truphone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truphone/rate-limits/truphone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truphone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truphone/finops/truphone-finops.yml
  title: ''
  type: FinOps
  url: finops/truphone-finops.yml
created: '2026-06-21'
description: Truphone is a global eSIM, IoT, and enterprise connectivity provider now operating as 1GLOBAL after its 2022 acquisition. It runs its own global mobile network supplemented by roaming across 600+ partner networks in 190+ countries, and exposes REST APIs for SIM/eSIM lifecycle management, data usage and connectivity, rate plans, and IoT device management across its 1GLOBAL IoT Portal, 1GLOBAL Connect, and the 1GLOBAL platform API.
finops:
- has_sources: true
  method: generated
  name: Truphone (1GLOBAL) Finops
  primary_unit: ''
  service_category: IoT and Connectivity
  slug: truphone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truphone.png
layout: provider
modified: '2026-10-06'
name: Truphone (1GLOBAL)
nav: Providers
network: true
overview: 'Truphone (1GLOBAL) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connectivity API, Devices API, Organization API, and 2 more. Tagged areas include eSIM, IoT, Connectivity, SIM Management, and Telecommunications.


  The Truphone (1GLOBAL) catalog on APIs.io includes 1 Spectral governance ruleset.


  Truphone (1GLOBAL)''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Truphone (1GLOBAL) Plans Pricing
  plan_count: 4
  slug: truphone-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Truphone (1GLOBAL) Rate Limits
  slug: truphone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Truphone (1GLOBAL) API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: truphone-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truphone/truphone-2026-09-02T164407.png
security:
- kind: authentication
  name: Truphone (1GLOBAL) Authentication
  slug: truphone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Truphone (1GLOBAL) Domain Security
  slug: truphone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truphone
tags:
- eSIM
- IoT
- Connectivity
- SIM Management
- Telecommunications
- Mobile Network
website: https://www.1global.com
---
