---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST-like API for managing contacts, jobs, tasks, files, and workflow automation in JobNimbus. Supports GET, PUT, and POST methods with JSON payloads. Authentication uses an API key generated from the
  name: JobNimbus Open API
  slug: open-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jobnimbus/security/jobnimbus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobnimbus-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JobNimbus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jobnimbus
- group: company
  title: ''
  type: Website
  url: https://www.jobnimbus.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.jobnimbus.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jobnimbus.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.jobnimbus.com/signup
- group: build
  title: ''
  type: Integrations
  url: https://support.jobnimbus.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.jobnimbus.com
- group: company
  title: ''
  type: Blog
  url: https://www.jobnimbus.com/blog
created: '2026-05-11'
description: JobNimbus is a CRM and project management platform built for contractors, particularly in roofing, restoration, and home services industries. The platform enables lead tracking, job scheduling, estimating, invoicing, document management, and workflow automation. JobNimbus exposes a REST-like Open API supporting GET, PUT, and POST requests with JSON payloads, authenticated via API keys generated from the user dashboard.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobnimbus.png
layout: provider
modified: '2026-05-11'
name: JobNimbus
nav: Providers
network: true
overview: 'JobNimbus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Project Management, Contractors, Roofing, and Construction.


  JobNimbus'' developer surface includes documentation, pricing, signup flow, support, engineering blog, and 5 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobnimbus/jobnimbus-2026-06-20T183745.png
security:
- kind: domain-security
  name: JobNimbus Domain Security
  slug: jobnimbus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobnimbus
tags:
- CRM
- Project Management
- Contractors
- Roofing
- Construction
- Field Service Management
website: https://www.jobnimbus.com
---
