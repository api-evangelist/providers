---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Mosaic Agentic Access
  operation_count: 23
  slug: mosaic-app-agentic-access
  summary_line: 23 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Mosaic Open API exposes the workforce, project, and financial data Mosaic manages so firms can build custom integrations beyond the packaged ERP and PM connectors. It authenticates via API token a
  name: Mosaic Open API
  slug: open-api
- baseURL: https://api-server.prod.prod.us-east-1.mosaicapp.com
  baseurl_source: spec
  description: Team membership / people management
  name: Mosaic Members API
  slug: mosaic-app-members-api
- baseURL: https://api-server.prod.prod.us-east-1.mosaicapp.com
  baseurl_source: spec
  description: The Projects API from Mosaic — 3 operation(s) for projects.
  name: Mosaic Projects API
  slug: mosaic-app-projects-api
- baseURL: https://api-server.prod.prod.us-east-1.mosaicapp.com
  baseurl_source: spec
  description: The Tasks API from Mosaic — 2 operation(s) for tasks.
  name: Mosaic Tasks API
  slug: mosaic-app-tasks-api
- baseURL: https://api-server.prod.prod.us-east-1.mosaicapp.com
  baseurl_source: spec
  description: The Time Entries API from Mosaic — 2 operation(s) for time entries.
  name: Mosaic Time Entries API
  slug: mosaic-app-time-entries-api
- baseURL: https://api-server.prod.prod.us-east-1.mosaicapp.com
  baseurl_source: spec
  description: The Work Plans API from Mosaic — 3 operation(s) for work plans.
  name: Mosaic Work Plans API
  slug: mosaic-app-work-plans-api
artifact_total: 20
collections:
- collection_type: open
  name: Mosaic Open Members API
  slug: open-mosaic-app-members-api
- collection_type: open
  name: Mosaic Open Members Projects API
  slug: open-mosaic-app-projects-api
- collection_type: open
  name: Mosaic Open Members Tasks API
  slug: open-mosaic-app-tasks-api
- collection_type: open
  name: Mosaic Open Members Time Entries API
  slug: open-mosaic-app-time-entries-api
- collection_type: open
  name: Mosaic Open Members Work Plans API
  slug: open-mosaic-app-work-plans-api
- collection_type: open
  name: Mosaic Open API
  slug: open-mosaic-app
common:
- group: other
  href: https://artifacts.apis.io/mosaic-app/capabilities/mosaic-app-capability-edges.yml
  title: Mosaic Business Capability Map
  type: CapabilityMap
  url: capabilities/mosaic-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mosaic-app/agentic-access/mosaic-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mosaic-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mosaic-app/security/mosaic-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mosaic-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mosaic-app/security/mosaic-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosaic-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mosaic-app/authentication/mosaic-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mosaic-app-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mosaicapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://readme.mosaicapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://readme.mosaicapp.com/reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://readme.mosaicapp.com/docs/integration-steps
- group: operate
  title: ''
  type: ChangeLog
  url: https://readme.mosaicapp.com/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://readme.mosaicapp.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://mosaicapp.com/pricing
- group: commercial
  href: https://artifacts.apis.io/mosaic-app/plans/mosaic-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mosaic-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mosaic-app/rate-limits/mosaic-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mosaic-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mosaic-app/finops/mosaic-app-finops.yml
  title: ''
  type: FinOps
  url: finops/mosaic-app-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://mosaicapp.com/blog
- group: other
  href: https://artifacts.apis.io/mosaic-app/compliance/mosaic-app-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mosaic-app-compliance.yml
created: '2026-05-23'
description: Mosaic is a resource management, workforce planning, and AI-assisted project management platform built for architecture, engineering, and professional services firms. It plugs into the ERPs those firms already run — Deltek (Ajera, Vantagepoint, Vision, Costpoint), Unanet, BST10, BQE Core, QuickBooks, Salesforce, and Microsoft Dynamics 365 — plus project management systems (Asana, Jira, GitHub, Karbon) and HRIS (BambooHR), then unifies the data into a single forecasting, time-entry, and capacity-planning surface. Mosaic exposes an Open API for custom integrations alongside its packaged connectors.
finops:
- has_sources: false
  method: generated
  name: Mosaic Finops
  primary_unit: ''
  service_category: API
  slug: mosaic-app-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mosaic-app.png
layout: provider
modified: '2026-05-23'
name: Mosaic
nav: Providers
network: true
overview: 'Mosaic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Members API, Projects API, Tasks API, and 3 more. Tagged areas include Resource Management, Workforce Planning, Project Management, AEC, and Professional Services.


  The Mosaic catalog on APIs.io includes 1 Spectral governance ruleset.


  Mosaic''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Mosaic Plans Pricing
  plan_count: 1
  slug: mosaic-app-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Mosaic Rate Limits
  slug: mosaic-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Mosaic API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mosaic-app-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mosaic-app/mosaic-app-2026-06-20T185820.png
security:
- kind: authentication
  name: Mosaic Authentication
  slug: mosaic-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mosaic Domain Security
  slug: mosaic-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mosaic Trust Center
  slug: mosaic-app-trust-center
  summary_line: SOC 2
slug: mosaic-app
tags:
- Resource Management
- Workforce Planning
- Project Management
- AEC
- Professional Services
- Time Tracking
- Forecasting
- AI Assistant
- Integration Platform
- Fortune 500
website: https://mosaicapp.com/
---
