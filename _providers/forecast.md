---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.forecast.app/'', ''status'': 301, ''note'': ''declared website redirects to https://www.accelo.com/forecast — a different registrable domain (forecast.app -> accelo.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST-style JSON API exposing the full Forecast platform: projects, tasks, sub-tasks, phases, sprints, time registrations, allocations, persons, clients, rate cards, invoices, and webhook subscriptions'
  name: Forecast API
  slug: forecast-api
artifact_total: 9
asyncapis:
- description: ''
  name: Forecast Webhooks
  slug: forecast-webhooks
common:
- group: other
  title: Accelo
  type: ParentCompany
  url: https://apis.io/providers/accelo/
- group: company
  title: ''
  type: Website
  url: https://www.forecast.app/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Forecast-it/API
- group: docs
  title: ''
  type: APIReference
  url: https://support.forecast.app/hc/en-us/articles/5153680387473-API-Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Forecast-it/API/blob/master/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Forecast-it
- group: operate
  title: ''
  type: Support
  url: https://support.forecast.app/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.forecast.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forecast.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forecast.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forecast.app/privacy
- group: auth
  href: https://artifacts.apis.io/forecast/security/forecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forecast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forecast/security/forecast-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/forecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forecast/security/forecast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forecast/security/forecast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forecast-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/forecast/security/forecast-trust-center.yml
  title: ''
  type: Compliance
  url: security/forecast-trust-center.yml
- group: other
  href: https://artifacts.apis.io/forecast/compliance/forecast-compliance.yml
  title: ''
  type: Attestations
  url: compliance/forecast-compliance.yml
created: '2026-07-17'
description: Forecast is an AI-powered project and resource management platform (a professional services automation / PSA tool) for project-driven companies, covering predictive project planning, resource allocation, capacity planning, time tracking, budgets, rate cards, and financial forecasting. Forecast exposes a complete REST API (JSON over HTTPS at api.forecast.it) for projects, tasks, time registrations, allocations, people, clients, and webhooks, authenticated with a per-integration API key. Originally a Danish/UK startup backed by Balderton Capital, Forecast was acquired by Accelo in 2025 and the forecast.app brand has since been integrated into accelo.com, while the api.forecast.it API endpoints remain operational. Added to the API Evangelist network from a VC-portfolio lead and enriched from the public Forecast API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forecast.png
layout: provider
modified: '2026-07-19'
name: forecast
nav: Providers
network: true
overview: 'forecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Resource Management, Professional Services Automation, and Time Tracking.


  The forecast catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  forecast''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 37.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forecast/forecast-2026-07-25T214928.png
security:
- kind: authentication
  name: forecast Authentication
  slug: forecast-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: forecast Domain Security
  slug: forecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: forecast Vulnerability Disclosure
  slug: forecast-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: forecast Trust Center
  slug: forecast-trust-center
  summary_line: SOC 2, ISO 27017, ISO 27018, PCI DSS, FIPS 140
skill_count: 3
skills:
- name: forecast-create-project
  slug: forecast-create-project
  url: https://artifacts.apis.io/forecast/skills/forecast-create-project.md
- name: forecast-log-time
  slug: forecast-log-time
  url: https://artifacts.apis.io/forecast/skills/forecast-log-time.md
- name: forecast-webhook-subscribe
  slug: forecast-webhook-subscribe
  url: https://artifacts.apis.io/forecast/skills/forecast-webhook-subscribe.md
slug: forecast
tags:
- Company
- Project Management
- Resource Management
- Professional Services Automation
- Time Tracking
- PSA
website: https://www.forecast.app/
---
