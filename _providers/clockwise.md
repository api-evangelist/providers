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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Clockwise AI calendar optimization platform, providing programmatic access to focus time management, meeting preferences, scheduling links, and team calendar coordination features.
  name: Clockwise REST API
  slug: clockwise-rest-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/clockwise/json-ld/clockwise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clockwise-context.jsonld
- group: other
  href: https://artifacts.apis.io/clockwise/hosts/clockwise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clockwise-hosts.yml
- group: build
  href: https://artifacts.apis.io/clockwise/integrations/clockwise-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clockwise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clockwise/vendors/clockwise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clockwise-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getclockwise.com/app/plans-and-billingi
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/clockwise/security/clockwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getclockwise.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/clockwisehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clockwise-inc.
- group: other
  title: ''
  type: X
  url: https://x.com/getclockwise
- group: commercial
  href: https://artifacts.apis.io/clockwise/plans/clockwise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clockwise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clockwise/rate-limits/clockwise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clockwise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clockwise/finops/clockwise-finops.yml
  title: ''
  type: FinOps
  url: finops/clockwise-finops.yml
coverage:
  checked: '2026-11-25'
  detail: Every getclockwise.com URL (including /developers, /pricing, /blog) now redirects to a "Clockwise's Next Chapter" shutdown notice, and api.getclockwise.com, support.getclockwise.com and status.getclockwise.com no longer respond.
  evidence:
  - status: 200
    url: https://www.getclockwise.com/developers
  - status: 0
    url: https://api.getclockwise.com/openapi.yml
  - status: 0
    url: https://status.getclockwise.com/
  reason: defunct
  state: none
created: '2026-06-13'
description: Clockwise was an AI-powered calendar optimization platform that helped individuals, teams, and organizations protect focus time, reduce meeting overload, and coordinate scheduling intelligently. The platform provided REST APIs for managing focus time blocks, meeting preferences, smart scheduling links, and team calendar coordination. Clockwise was acquired by Salesforce and shut down on March 27, 2026.
finops:
- has_sources: false
  method: generated
  name: Clockwise Finops
  primary_unit: ''
  service_category: ''
  slug: clockwise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clockwise.png
jsonld:
- class_count: 20
  name: Clockwise Context
  property_count: 0
  slug: clockwise-context
layout: provider
modified: '2026-08-21'
name: Clockwise
nav: Providers
network: true
overview: 'Clockwise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, Artificial Intelligence, Scheduling, Focus Time, and Productivity.


  The Clockwise catalog on APIs.io includes 1 JSON-LD context.


  Clockwise''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Clockwise Plans Pricing
  plan_count: 4
  slug: clockwise-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Clockwise Rate Limits
  slug: clockwise-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clockwise/clockwise-2026-06-20T174529.png
security:
- kind: domain-security
  name: Clockwise Domain Security
  slug: clockwise-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: clockwise
tags:
- Calendar
- Artificial Intelligence
- Scheduling
- Focus Time
- Productivity
- Team Coordination
- Meeting Optimization
website: https://www.getclockwise.com
---
