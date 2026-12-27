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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Middleware Public API provides programmatic access to observability data including metrics, logs, traces, events, alerts, and dashboards, enabling integration of monitoring and observability into '
  name: Middleware API
  slug: middleware-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/middleware/plans/middleware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/middleware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/middleware/rate-limits/middleware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/middleware-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/middleware/finops/middleware-finops.yml
  title: ''
  type: FinOps
  url: finops/middleware-finops.yml
- group: auth
  href: https://artifacts.apis.io/middleware/security/middleware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/middleware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/middleware/security/middleware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/middleware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/middleware/security/middleware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/middleware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://middleware.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.middleware.io
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.middleware.io/public-api/api
- group: company
  title: ''
  type: Blog
  url: https://middleware.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://middleware.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/middleware-labs
- group: start
  title: ''
  type: Login
  url: https://app.middleware.io
- group: start
  title: ''
  type: Signup
  url: https://app.middleware.io/auth/signup
- group: operate
  title: ''
  type: Support
  url: https://middleware.io/support
- group: build
  title: ''
  type: Integrations
  url: https://middleware.io/integrations
- group: design
  href: https://artifacts.apis.io/middleware/json-ld/middleware-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/middleware-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://middleware.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/middleware-labs/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/middleware-labs/cursor-plugin
created: '2026-03-26'
description: Middleware is a cloud-native observability platform that provides full-stack monitoring including infrastructure, APM, log management, real user monitoring, database monitoring, container monitoring, synthetic monitoring, serverless monitoring, and LLM observability with AI-powered insights and auto-instrumentation across 200+ integrations.
finops:
- has_sources: false
  method: generated
  name: Middleware Finops
  primary_unit: request
  service_category: API
  slug: middleware-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/middleware.png
jsonld:
- class_count: 3
  name: Middleware Context
  property_count: 1
  slug: middleware-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.middleware.io over HTTP.
  name: Middleware MCP Server
  slug: middleware
modified: '2026-04-28'
name: Middleware
nav: Providers
network: true
overview: 'Middleware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Operations, APM, API Monitoring, Container Monitoring, and Database Monitoring.


  The Middleware catalog on APIs.io includes 1 JSON-LD context.


  Middleware''s developer surface includes documentation, engineering blog, pricing, GitHub presence, signup flow, support, and 14 more developer resources.'
plans:
- name: Middleware Plans Pricing
  plan_count: 3
  slug: middleware-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Middleware Rate Limits
  slug: middleware-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 25.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 28.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/middleware/middleware-2026-06-20T185551.png
security:
- kind: domain-security
  name: Middleware Domain Security
  slug: middleware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Middleware Vulnerability Disclosure
  slug: middleware-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Middleware Trust Center
  slug: middleware-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: middleware
tags:
- AI Operations
- APM
- API Monitoring
- Container Monitoring
- Database Monitoring
- Infrastructure Monitoring
- LLM Observability
- Log Management
- Observability
- Real User Monitoring
- Synthetic Monitoring
website: https://middleware.io
---
