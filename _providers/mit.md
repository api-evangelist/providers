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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MIT Roles API provides programmatic access to institutional role and authorization data, enabling MIT applications and authorized integrators to query, manage, and synchronize roles assigned to pe
  name: MIT Roles API
  slug: roles
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mit/plans/mit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mit/rate-limits/mit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mit/finops/mit-finops.yml
  title: ''
  type: FinOps
  url: finops/mit-finops.yml
- group: auth
  href: https://artifacts.apis.io/mit/security/mit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mit.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mit.edu/
- group: auth
  title: ''
  type: Authentication
  url: https://ist.mit.edu/touchstone
created: '2025-02-08'
description: The Massachusetts Institute of Technology (MIT) operates an internal developer portal that exposes APIs for the institution's information systems. The MIT developer environment publishes APIs such as the Roles API for managing institutional roles and authorizations. Access to the developer portal and most APIs requires MIT authentication via Shibboleth / Touchstone single sign-on, making the catalog primarily available to community members, partners, and authorized integrators rather than to the general public.
finops:
- has_sources: false
  method: generated
  name: MIT Finops
  primary_unit: request
  service_category: API
  slug: mit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mit.png
layout: provider
modified: '2026-09-16'
name: MIT
nav: Providers
network: true
overview: 'MIT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, Identity, Research, and Roles.


  MIT''s developer surface includes authentication and 6 more developer resources.'
plans:
- name: MIT Plans Pricing
  plan_count: 3
  slug: mit-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: MIT Rate Limits
  slug: mit-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mit/mit-2026-06-20T185615.png
security:
- kind: domain-security
  name: MIT Domain Security
  slug: mit-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mit
tags:
- Education
- Higher Education
- Identity
- Research
- Roles
- University
- Identity Federation
website: https://www.mit.edu/
---
