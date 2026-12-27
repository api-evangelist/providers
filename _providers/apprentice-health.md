---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/apprentice-health/conformance/apprentice-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apprentice-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/apprentice-health/hosts/apprentice-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apprentice-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/apprentice-health/vendors/apprentice-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apprentice-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apprentice-health/security/apprentice-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apprentice-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apprenticehealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.apprenticehealth.com/resources/index.html
coverage:
  checked: '2026-12-09'
  detail: Apprentice Health's static marketing site (home, workflow, scheduling, analytics, smart-hospital, about, resources pages) routes every buyer to a demo email and links no API, docs, SDK, developer portal or GitHub org, and api.apprenticehealth.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.apprenticehealth.com
  - status: 200
    url: https://www.apprenticehealth.com/hospital.html
  - status: 200
    url: https://www.apprenticehealth.com/resources/index.html
  - status: 403
    url: https://www.apprenticehealth.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Apprentice Health is a Y Combinator-backed clinical operations company founded by physicians and data scientists. Its software uses ambient sensors, a Bluetooth Low Energy real-time location system (RTLS), simulation and AI to optimize clinic scheduling templates, orchestrate real-time workflow and room allocation, track hospital equipment, and provide operations analytics for clinics, infusion suites, peri-operative units and emergency departments. It sells to health systems by demo and publishes no public API.
layout: provider
modified: '2026-12-09'
name: Apprentice Health
nav: Providers
network: true
overview: 'Apprentice Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Operations, Patient Flow, and Scheduling.


  Apprentice Health''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Apprentice Health Plans Pricing
  plan_count: 0
  slug: apprentice-health-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Apprentice Health Rate Limits
  slug: apprentice-health-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Apprentice Health Domain Security
  slug: apprentice-health-domain-security
  summary_line: TLSv1.3
slug: apprentice-health
tags:
- Company
- Healthcare
- Clinical Operations
- Patient Flow
- Scheduling
- RTLS
- Analytics
- IoT
website: https://www.apprenticehealth.com
---
