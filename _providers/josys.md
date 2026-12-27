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
- description: The Josys API provides programmatic access to the Josys SaaS and IT asset management platform, including endpoints for users, applications, devices, licenses, and provisioning workflows.
  name: Josys API
  slug: josys-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/josys/plans/josys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/josys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/josys/rate-limits/josys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/josys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/josys/finops/josys-finops.yml
  title: ''
  type: FinOps
  url: finops/josys-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.josys.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.josys.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/josys/security/josys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/josys-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JoSys
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/josys-inc
- group: company
  title: ''
  type: Website
  url: https://www.josys.com
- group: other
  title: ''
  type: Developer
  url: https://developer.josys.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.josys.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.josys.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://josys.com/llms.txt
created: '2026-03-27'
description: Josys is a SaaS and IT asset management platform providing automated provisioning, license optimization, and device management. Josys publishes a developer API for programmatic access to the platform.
finops:
- has_sources: false
  method: generated
  name: Josys Finops
  primary_unit: request
  service_category: API
  slug: josys-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/josys.png
layout: provider
modified: '2026-10-06'
name: Josys
nav: Providers
network: true
overview: 'Josys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IT Asset Management, SaaS Management, Identity, and Device Management.


  Josys'' developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Josys Plans Pricing
  plan_count: 3
  slug: josys-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Josys Rate Limits
  slug: josys-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/josys/josys-2026-06-20T183803.png
security:
- kind: domain-security
  name: Josys Domain Security
  slug: josys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: josys
tags:
- IT Asset Management
- SaaS Management
- Identity
- Device Management
website: https://www.josys.com
---
