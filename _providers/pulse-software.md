---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Pulse Software Agentic Access
  operation_count: 29
  slug: pulse-software-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 1
apis:
- description: The Pulse API is targeted towards developers looking to automate tasks in Pulse.
  name: Pulse Software
  slug: pulse-software
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: Authentication for accessing Pulse Public API
  name: Pulse Software Authentication API
  slug: pulse-software-authentication-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing CPR data in Pulse
  name: Pulse Software Corporate Planning API
  slug: pulse-software-corporate-planning-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing forms and records in Pulse
  name: Pulse Software Forms API
  slug: pulse-software-forms-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing learning info in Pulse
  name: Pulse Software Learning API
  slug: pulse-software-learning-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing project info in Pulse
  name: Pulse Software Project API
  slug: pulse-software-project-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing recruitment info in Pulse
  name: Pulse Software Recruitment API
  slug: pulse-software-recruitment-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for handling synchronisation data from and/or to Pulse including for managing sync history records
  name: Pulse Software Sync API
  slug: pulse-software-sync-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing user details in Pulse
  name: Pulse Software User Details API
  slug: pulse-software-user-details-api-api
- baseURL: https://*.pulsesoftware.com/webservices/api
  baseurl_source: spec
  description: API for managing user details in Pulse including additional attributes
  name: Pulse Software User Details API v2 API
  slug: pulse-software-user-details-api-v2-api
artifact_total: 27
collections:
- collection_type: open
  name: Pulse Public Authentication API
  slug: open-pulse-software-authentication-api
- collection_type: open
  name: Pulse Public Authentication Corporate Planning API API
  slug: open-pulse-software-corporate-planning-api-api
- collection_type: open
  name: Pulse Public Authentication Forms API API
  slug: open-pulse-software-forms-api-api
- collection_type: open
  name: Pulse Public Authentication Learning API API
  slug: open-pulse-software-learning-api-api
- collection_type: open
  name: Pulse Public Authentication Project API API
  slug: open-pulse-software-project-api-api
- collection_type: open
  name: Pulse Public Authentication Recruitment API API
  slug: open-pulse-software-recruitment-api-api
- collection_type: open
  name: Pulse Public Authentication Sync API API
  slug: open-pulse-software-sync-api-api
- collection_type: open
  name: Pulse Public Authentication User Details API API
  slug: open-pulse-software-user-details-api-api
- collection_type: open
  name: Pulse Public Authentication User Details API v2 API
  slug: open-pulse-software-user-details-api-v2-api
- collection_type: open
  name: Pulse Public API
  slug: open-pulse-software
common:
- group: commercial
  href: https://artifacts.apis.io/pulse-software/plans/pulse-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulse-software-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pulse-software/rate-limits/pulse-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pulse-software-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pulse-software/finops/pulse-software-finops.yml
  title: ''
  type: FinOps
  url: finops/pulse-software-finops.yml
- group: other
  href: https://artifacts.apis.io/pulse-software/capabilities/pulse-software-capability-edges.yml
  title: Pulse Software Business Capability Map
  type: CapabilityMap
  url: capabilities/pulse-software-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://pulsesoftware.com
- group: agent
  href: https://artifacts.apis.io/pulse-software/agentic-access/pulse-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pulse-software-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pulse-software/security/pulse-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulse-software-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pulse-software/authentication/pulse-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pulse-software-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pulsesoftware
created: '2025-02-24'
description: The Pulse API is targeted towards developers looking to automate tasks in Pulse.
finops:
- has_sources: false
  method: generated
  name: Pulse Software Finops
  primary_unit: request
  service_category: API
  slug: pulse-software-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pulse-software.png
layout: provider
modified: '2026-09-16'
name: Pulse Software
nav: Providers
network: true
overview: 'Pulse Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Corporate Planning API, Forms API, and 7 more. Tagged areas include Pulse, Automation, and Developers.


  The Pulse Software catalog on APIs.io includes 1 Spectral governance ruleset.


  Pulse Software''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: Pulse Software Plans Pricing
  plan_count: 3
  slug: pulse-software-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Pulse Software Rate Limits
  slug: pulse-software-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Pulse Software API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 10
  slug: pulse-software-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 20.9
    discoverability: 39.3
    operational_transparency: 7.1
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    score: 33.3
screenshot: https://apis.io/screenshots/pulse-software/pulse-software-2026-06-20T192256.png
security:
- kind: authentication
  name: Pulse Software Authentication
  slug: pulse-software-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Pulse Software Domain Security
  slug: pulse-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pulse-software
tags:
- Pulse
- Automation
- Developers
website: https://pulsesoftware.com
---
