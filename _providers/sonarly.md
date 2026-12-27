---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sonarly.com/api/v1/public
  baseurl_source: declared
  description: Read triaged, deduplicated bugs and their analysis runs.
  name: Sonarly Bugs API
  slug: sonarly-bugs-api
- baseURL: https://sonarly.com/api/v1/public
  baseurl_source: declared
  description: Read incidents and their analysis runs.
  name: Sonarly Incidents API
  slug: sonarly-incidents-api
- baseURL: https://sonarly.com/api/v1/public
  baseurl_source: declared
  description: Device-code style setup-session API to onboard a tenant.
  name: Sonarly Setup API
  slug: sonarly-setup-api
artifact_total: 15
asyncapis:
- description: Sonarly delivers signed outbound webhooks on bug and incident lifecycle events. Register a receiver via POST /api/setup/webhook-endpoint (the URL is SSRF-checked; a whsec_ signing secret is returned o
  name: Sonarly Webhooks
  slug: sonarly-events-asyncapi
collections:
- collection_type: open
  name: Sonarly Bugs API
  slug: open-sonarly-bugs-api
- collection_type: open
  name: Sonarly Bugs Incidents API
  slug: open-sonarly-incidents-api
- collection_type: open
  name: Sonarly Bugs Setup API
  slug: open-sonarly-setup-api
common:
- group: company
  title: ''
  type: Blog
  url: https://sonarly.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.sonarly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sonarly.com/docs/public-api
- group: docs
  title: ''
  type: Documentation
  url: https://sonarly.com/docs/public-api
- group: docs
  title: ''
  type: APIReference
  url: https://sonarly.com/docs/public-api
- group: agent
  href: https://artifacts.apis.io/sonarly/llms/sonarly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonarly-llms.txt
- group: auth
  href: https://artifacts.apis.io/sonarly/authentication/sonarly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonarly-authentication.yml
- group: design
  href: https://artifacts.apis.io/sonarly/conventions/sonarly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonarly-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sonarly/rate-limits/sonarly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonarly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sonarly/errors/sonarly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonarly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonarly/data-model/sonarly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonarly-data-model.yml
- group: design
  href: https://artifacts.apis.io/sonarly/lifecycle/sonarly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonarly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sonarly/conformance/sonarly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonarly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sonarly/mcp/sonarly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sonarly-mcp.yml
- group: docs
  href: https://artifacts.apis.io/sonarly/asyncapi/sonarly-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sonarly-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sonarly/asyncapi/sonarly-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sonarly-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/sonarly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sonarly/security/sonarly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonarly-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sonarly.com/pricing
- group: commercial
  href: https://artifacts.apis.io/sonarly/plans/sonarly-plans.yml
  title: ''
  type: Plans
  url: plans/sonarly-plans.yml
- group: start
  title: ''
  type: SignUp
  url: https://sonarly.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonarly
created: '2026-07-17'
description: Sonarly is an AI production-reliability platform (Y Combinator W2026, Paris) that turns noisy production alerts into clear, deduplicated bug reports and ships ready-to-merge fix pull requests. It connects to a team's code (GitHub/GitLab) and their error and observability stack — Sentry, Datadog, Grafana, New Relic, SigNoz, CloudWatch, GCP, and many more — then triages every alert to remove noise and duplicates, investigates logs, traces and metrics to find the root cause, and generates a fix PR or alerting-rule recommendation. Sonarly exposes a read-only public REST API (v1) for pulling bugs, incidents and analysis runs into custom dashboards, signed outbound webhooks for live events, and a device-code style setup-session API that lets a coding agent (Claude Code, Cursor) onboard a tenant end-to-end. Onboarding is fully agent-native and documented at sonarly.com/llms.txt.
image: https://sonarly.com/logo_sonarly.png
layout: provider
modified: '2026-10-06'
name: Sonarly
nav: Providers
network: true
overview: 'Sonarly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bugs API, Incidents API, and Setup API. Tagged areas include Company, Reliability, Observability, Monitoring, and Bug Detection.


  The Sonarly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sonarly''s developer surface includes engineering blog, documentation, API reference, authentication, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Sonarly Plans
  plan_count: 4
  slug: sonarly-plans
random_paper: 16
rate_limits:
- limit_count: 1
  name: Sonarly Rate Limits
  slug: sonarly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Sonarly API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: sonarly-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sonarly/sonarly-2026-08-17T081959.png
security:
- kind: authentication
  name: Sonarly Authentication
  slug: sonarly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sonarly Domain Security
  slug: sonarly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Register and verify Sonarly webhooks
  slug: sonarly-consume-webhooks
  url: https://artifacts.apis.io/sonarly/skills/sonarly-consume-webhooks.md
- name: Onboard a Sonarly tenant from a coding agent
  slug: sonarly-onboard-tenant
  url: https://artifacts.apis.io/sonarly/skills/sonarly-onboard-tenant.md
- name: Pull Sonarly bugs and incidents into a dashboard
  slug: sonarly-pull-bugs
  url: https://artifacts.apis.io/sonarly/skills/sonarly-pull-bugs.md
slug: sonarly
tags:
- Company
- Reliability
- Observability
- Monitoring
- Bug Detection
- Incident Management
- Root Cause Analysis
- AI Agents
- Developer Tools
- DevOps
website: https://www.sonarly.com/
---
