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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: JavaScript APIs for building mashups and custom visualizations in Qlik Sense.
  name: Qlik Sense Capability APIs
  slug: qlik-sense-capability-apis
- description: JSON-RPC API for interacting with the Qlik Associative Engine.
  name: Qlik Engine API
  slug: qlik-engine-api
- description: REST API for managing Qlik Sense repository content and configuration.
  name: Qlik Repository API
  slug: qlik-repository-api
- description: API for configuring single integrations and mashup authentication.
  name: Qlik Single Configurator
  slug: qlik-single-configurator
- description: Modern framework for building visualization mashups with Qlik's next-generation APIs.
  name: Qlik Nebula.js
  slug: qlik-nebula-js
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/qlik-mashups/plans/qlik-mashups-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlik-mashups-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qlik-mashups/rate-limits/qlik-mashups-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qlik-mashups-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qlik-mashups/finops/qlik-mashups-finops.yml
  title: ''
  type: FinOps
  url: finops/qlik-mashups-finops.yml
- group: auth
  href: https://artifacts.apis.io/qlik-mashups/security/qlik-mashups-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qlik-mashups-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qlik-mashups/security/qlik-mashups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlik-mashups-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.qlik.com/en-US/sense-developer/Subsystems/Mashups/Content/Sense_Mashups/mashups-getting-started.htm
- group: operate
  title: ''
  type: Community
  url: https://community.qlik.com/t5/Developers/ct-p/qlik-developer
- group: operate
  title: ''
  type: Support
  url: https://support.qlik.com
- group: company
  title: ''
  type: Website
  url: https://www.qlik.com
- group: build
  title: ''
  type: Integrations
  url: https://www.qlik.com/us/partners
created: '2024-01-01'
description: APIs and resources for building custom visualizations and analytics applications using Qlik Sense mashups.
finops:
- has_sources: false
  method: generated
  name: Qlik Mashups Finops
  primary_unit: request
  service_category: API
  slug: qlik-mashups-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qlik-mashups.png
layout: provider
modified: '2026-04-28'
name: Qlik Mashups
nav: Providers
network: true
overview: 'Qlik Mashups is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Business Intelligence, Embedded Analytics, Mashup, and Visualization.


  Qlik Mashups'' developer surface includes getting-started guide, support, and 8 more developer resources.'
plans:
- name: Qlik Mashups Plans Pricing
  plan_count: 3
  slug: qlik-mashups-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Qlik Mashups Rate Limits
  slug: qlik-mashups-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qlik-mashups/qlik-mashups-2026-06-20T192342.png
security:
- kind: domain-security
  name: Qlik Mashups Domain Security
  slug: qlik-mashups-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Qlik Mashups Trust Center
  slug: qlik-mashups-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP
slug: qlik-mashups
tags:
- Analytics
- Business Intelligence
- Embedded Analytics
- Mashup
- Visualization
website: https://www.qlik.com
---
