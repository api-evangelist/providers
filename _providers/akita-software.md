---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Akita Software provided an API observability platform that used passive traffic monitoring to automatically discover, map, and model APIs without requiring code changes or proxying. It could generate '
  name: Akita Software
  slug: akita-software
- description: Postman Live Insights is the successor to Akita Software, now integrated into the Postman platform. The Postman Insights Agent (open source) makes it easy to see the behavior of production APIs, disco
  name: Postman Live Insights
  slug: postman-live-insights
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/akita-software/finops/akita-software-finops.yml
  title: ''
  type: FinOps
  url: finops/akita-software-finops.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/postmanlabs/postman-insights-agent/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/postmanlabs/postman-insights-agent/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/postmanlabs/postman-insights-agent/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/akita-software/security/akita-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akita-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akitasoftware.com
- group: docs
  title: ''
  type: Documentation
  url: https://learning.postman.com/docs/insights/overview/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akitasoftware
- group: other
  title: ''
  type: X
  url: https://x.com/akitasoftware
- group: build
  href: https://artifacts.apis.io/akita-software/packages/akita-software-packages.yml
  title: ''
  type: Packages
  url: packages/akita-software-packages.yml
- group: build
  href: https://artifacts.apis.io/akita-software/cli/akita-software-cli.yml
  title: ''
  type: CLI
  url: cli/akita-software-cli.yml
- group: operate
  href: https://artifacts.apis.io/akita-software/changelog/akita-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/akita-software-changelog.yml
- group: design
  href: https://artifacts.apis.io/akita-software/lifecycle/akita-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akita-software-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/akita-software/authentication/akita-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akita-software-authentication.yml
- group: design
  href: https://artifacts.apis.io/akita-software/errors/akita-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akita-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akita-software/conventions/akita-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akita-software-conventions.yml
- group: agent
  href: https://artifacts.apis.io/akita-software/llms/akita-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akita-software-llms.txt
- group: commercial
  href: https://artifacts.apis.io/akita-software/plans/akita-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akita-software-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akita-software/rate-limits/akita-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akita-software-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akita-software/
created: '2025-01-08'
description: Akita Software was an API observability and analysis platform that used passive traffic monitoring to automatically map APIs, detect changes, and identify issues without requiring code changes or proxies. Akita was acquired by Postman in July 2023 (announced 2023-07-19) and its technology has been integrated into the Postman platform as Postman Live Insights. The Akita agent is now available as the open-source Postman Insights Agent.
features:
- description: Monitors API traffic passively without code changes, SDK installation, or proxying, minimizing operational overhead and risk.
  name: Passive Traffic Monitoring
- description: Generates OpenAPI specifications automatically from observed traffic, keeping documentation always up to date.
  name: Automatic API Spec Generation
- description: Detects breaking API changes by comparing observed traffic patterns across deployments and branches.
  name: Breaking Change Detection
- description: Tracks API response times, error rates, and traffic patterns to help identify performance regressions.
  name: API Performance Monitoring
- description: Integrates with Docker, Kubernetes, NGINX, Rails, Django, Flask, FastAPI, and Heroku for broad platform coverage.
  name: Multi-Platform Integration
finops:
- has_sources: false
  method: generated
  name: Akita Software Finops
  primary_unit: request
  service_category: API
  slug: akita-software-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akita-software.png
integrations:
- description: Docker extension and container integration for traffic monitoring
  name: Docker
- description: Kubernetes deployment support for monitoring microservice APIs
  name: Kubernetes
- description: NGINX module for mirroring API traffic to the Akita agent
  name: NGINX
- description: Heroku buildpack for integrating Akita with Heroku applications
  name: Heroku
- description: Acquired by Postman in 2023; technology integrated as Postman Live Insights
  name: Postman
layout: provider
modified: '2026-08-30'
name: Akita Software
nav: Providers
network: true
overview: 'Akita Software is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, API Discovery, API Mapping, API Observability, and Traffic Analysis.


  Akita Software''s developer surface includes documentation, CLI, changelog, authentication, and 16 more developer resources.'
plans:
- name: Akita Software Plans Pricing
  plan_count: 0
  slug: akita-software-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Akita Software Rate Limits
  slug: akita-software-rate-limits
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    - against: base
      contribution: 2.75
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 24.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akita-software/akita-software-2026-10-11T093534.png
security:
- kind: authentication
  name: Akita Software Authentication
  slug: akita-software-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Akita Software Domain Security
  slug: akita-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akita-software
tags:
- Acquired
- API Discovery
- API Mapping
- API Observability
- Traffic Analysis
use_cases:
- description: Engineering teams automatically generate and maintain up-to-date API specs from production traffic without manual effort.
  name: API Documentation Generation
- description: Teams detect unintentional API breaking changes between branches or deployments before they reach production.
  name: API Change Management
- description: Organizations discover undocumented and shadow APIs by monitoring actual network traffic across their services.
  name: API Discovery
- description: DevOps teams monitor API behavior and performance in production to quickly identify and diagnose issues.
  name: Production API Monitoring
website: https://www.akitasoftware.com
---
