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
api_count: 1
apis:
- description: The Runbooks platform provides an integrated IT operations suite covering ITSM (service desk, incident management, knowledge base, change management, CSAT tracking, SLA management), ITAM (hardware and
  name: Runbooks IT Operations Platform
  slug: runbooks
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/runbooks/plans/runbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runbooks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runbooks/rate-limits/runbooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runbooks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runbooks/finops/runbooks-finops.yml
  title: ''
  type: FinOps
  url: finops/runbooks-finops.yml
- group: auth
  href: https://artifacts.apis.io/runbooks/security/runbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runbooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runbooks.com
- group: commercial
  title: ''
  type: Pricing
  url: https://runbooks.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.runbooks.com
- group: auth
  title: ''
  type: Security
  url: https://runbooks.com/security
created: '2025-01-01'
description: Runbooks is an all-in-one IT operations platform purpose-built for IT teams and managed service providers (MSPs). It consolidates ITSM (service desk, ticketing, incident management, knowledge base, SLA management), ITAM (hardware and software asset tracking, lifecycle management, warranty tracking, QR code asset labels), BizOps (CRM, client management, quarterly business reviews, budget forecasting, vendor management), SecOps (audit logs, MFA, password management), and Insights (automated reports, satisfaction tracking, quality assurance, KPI analytics) into a single integrated system. The platform targets IT departments and MSPs managing 50-5,000 users at a flat $25 per tech per month pricing model with no tiers or hidden fees. Runbooks is SOC 2 compliant with 99.9% uptime.
finops:
- has_sources: false
  method: generated
  name: Runbooks Finops
  primary_unit: request
  service_category: API
  slug: runbooks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runbooks.png
layout: provider
modified: '2026-05-02'
name: Runbooks
nav: Providers
network: true
overview: 'Runbooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ITSM, ITAM, IT Operations, Managed Service Providers, and Help Desk.


  Runbooks'' developer surface includes pricing and 7 more developer resources.'
plans:
- name: Runbooks Plans Pricing
  plan_count: 3
  slug: runbooks-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Runbooks Rate Limits
  slug: runbooks-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 13.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runbooks/runbooks-2026-06-20T193248.png
security:
- kind: domain-security
  name: Runbooks Domain Security
  slug: runbooks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: runbooks
tags:
- ITSM
- ITAM
- IT Operations
- Managed Service Providers
- Help Desk
- Asset Management
- Incident Management
- Security Operations
- CRM
website: https://runbooks.com
---
