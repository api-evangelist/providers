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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Better Uptime Agentic Access
  operation_count: 16
  slug: betteruptime-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: Manage heartbeat monitors for cron jobs and background workers
  name: Better Uptime Heartbeats API
  slug: betteruptime-heartbeats-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: View and manage incidents triggered by monitors
  name: Better Uptime Incidents API
  slug: betteruptime-incidents-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: Manage uptime monitors for websites and services
  name: Better Uptime Monitors API
  slug: betteruptime-monitors-api
- baseURL: https://uptime.betterstack.com/api/v2
  baseurl_source: declared
  description: Manage public status pages for communicating service health
  name: Better Uptime Status Pages API
  slug: betteruptime-status-pages-api
artifact_total: 26
collections:
- collection_type: open
  name: Better Stack Uptime Heartbeats API
  slug: open-betteruptime-heartbeats-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Incidents API
  slug: open-betteruptime-incidents-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Monitors API
  slug: open-betteruptime-monitors-api
- collection_type: open
  name: Better Stack Uptime Heartbeats Status Pages API
  slug: open-betteruptime-status-pages-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/better-uptime/overview
- group: other
  href: https://artifacts.apis.io/betteruptime/capabilities/betteruptime-capability-edges.yml
  title: Better Uptime Business Capability Map
  type: CapabilityMap
  url: capabilities/betteruptime-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/betteruptime/agentic-access/betteruptime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betteruptime-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/betteruptime/security/betteruptime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/betteruptime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/betteruptime/security/betteruptime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/betteruptime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/betteruptime/security/betteruptime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betteruptime-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/betteruptime/authentication/betteruptime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betteruptime-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://betterstack.com/uptime
- group: docs
  title: ''
  type: Documentation
  url: https://betterstack.com/docs/uptime/api/getting-started-with-uptime-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BetterStackHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betterstack
- group: other
  title: ''
  type: X
  url: https://x.com/betteruptime
- group: company
  title: ''
  type: Blog
  url: https://betterstack.com/community/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://betterstack.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.betterstack.com/
- group: commercial
  href: https://artifacts.apis.io/betteruptime/plans/betteruptime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betteruptime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betteruptime/rate-limits/betteruptime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betteruptime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betteruptime/finops/betteruptime-finops.yml
  title: ''
  type: FinOps
  url: finops/betteruptime-finops.yml
- group: design
  href: https://artifacts.apis.io/betteruptime/vocabulary/betteruptime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/betteruptime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/betteruptime/json-ld/betteruptime-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/betteruptime-context.jsonld
- group: company
  href: https://artifacts.apis.io/betteruptime/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: other
  href: https://artifacts.apis.io/betteruptime/compliance/betteruptime-compliance.yml
  title: ''
  type: Attestations
  url: compliance/betteruptime-compliance.yml
created: '2026-06-12'
description: Better Uptime (now part of Better Stack) is an uptime monitoring and incident management platform that helps engineering teams detect outages, manage on-call schedules, and communicate incidents through status pages. The platform provides a REST API following the JSON:API specification for programmatic management of monitors, heartbeats, on-call schedules, status pages, and integrations. Better Stack supports Bearer token authentication with both global and team-scoped API tokens, and offers a Terraform provider for infrastructure-as-code workflows.
examples:
- key_count: 2
  name: Better Uptime Create Monitor Example
  slug: betteruptime-create-monitor-example
- key_count: 1
  name: Better Uptime Get Monitor Example
  slug: betteruptime-get-monitor-example
- key_count: 2
  name: Better Uptime List Incidents Example
  slug: betteruptime-list-incidents-example
- key_count: 2
  name: Better Uptime List Monitors Example
  slug: betteruptime-list-monitors-example
finops:
- has_sources: true
  method: generated
  name: Better Uptime Finops
  primary_unit: ''
  service_category: Monitoring
  slug: betteruptime-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betteruptime.png
json_schemas:
- name: Better Stack Heartbeat
  property_count: 1
  slug: betteruptime-heartbeat
- name: Better Stack Incident
  property_count: 1
  slug: betteruptime-incident
- name: Better Stack Monitor
  property_count: 1
  slug: betteruptime-monitor
- name: Better Stack Status Page
  property_count: 1
  slug: betteruptime-status-page
jsonld:
- class_count: 2
  name: Betteruptime Context
  property_count: 48
  slug: betteruptime-context
layout: provider
modified: '2026-06-12'
name: Better Uptime
nav: Providers
network: true
overview: 'Better Uptime publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Heartbeats API, Incidents API, Monitors API, and 1 more. Tagged areas include Uptime Monitoring, Incident Management, Status Pages, On-Call Scheduling, and Observability.


  The Better Uptime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Better Uptime''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Better Uptime Plans Pricing
  plan_count: 3
  slug: betteruptime-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Better Uptime Rate Limits
  slug: betteruptime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Better Uptime — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: betteruptime-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 65.0
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betteruptime/betteruptime-2026-06-20T173208.png
security:
- kind: authentication
  name: Better Uptime Authentication
  slug: betteruptime-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Better Uptime Domain Security
  slug: betteruptime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Better Uptime Vulnerability Disclosure
  slug: betteruptime-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Better Uptime Trust Center
  slug: betteruptime-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: betteruptime
tags:
- Uptime Monitoring
- Incident Management
- Status Pages
- On-Call Scheduling
- Observability
- DevOps
website: https://betterstack.com/uptime
---
