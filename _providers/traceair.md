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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/traceair/security/traceair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traceair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traceair.net
- group: commercial
  title: ''
  type: Pricing
  url: https://www.traceair.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://manual.traceair.net/en/
- group: company
  title: ''
  type: Blog
  url: https://www.traceair.net/whats-new
- group: start
  title: ''
  type: Login
  url: https://signin.traceair.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traceair.net/legal/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traceair.net/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TraceAir
- group: agent
  href: https://artifacts.apis.io/traceair/llms/traceair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traceair-llms.txt
- group: commercial
  href: https://artifacts.apis.io/traceair/terms/traceair-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/traceair-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/traceair/privacy/traceair-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/traceair-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/traceair/eligibility/traceair-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/traceair-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/traceair/data-license/traceair-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/traceair-data-license.yml
created: '2026-07-17'
description: TraceAir is a construction site intelligence platform for homebuilders and land developers, combining drone photogrammetry and LiDAR scans with cloud analytics to track sitework progress, verify earthwork cut/fill quantities, generate lot layouts and yield estimates, and document builds with 360-degree interior scans across the full project lifecycle from land acquisition to handover. The company publishes no public developer portal, API documentation, or SDKs; the platform is accessed through its web application.
image: https://avatars.githubusercontent.com/u/14792441?v=4
layout: provider
modified: '2026-07-21'
name: TraceAir
nav: Providers
network: true
overview: 'TraceAir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Site Intelligence, Drones, and LiDAR.


  TraceAir''s developer surface includes pricing, support, engineering blog, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/traceair/traceair-2026-09-02T164025.png
security:
- kind: domain-security
  name: TraceAir Domain Security
  slug: traceair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: traceair
tags:
- Company
- Construction
- Site Intelligence
- Drones
- LiDAR
- Homebuilding
- Land Development
website: https://traceair.net
---
