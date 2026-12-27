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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Speedscale captures production API traffic and replays it in lower environments for load testing, regression testing, and chaos testing. It provides traffic capture, replay, mocking of backend depende
  name: Speedscale Platform
  slug: speedscale-platform
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/speedscale/plans/speedscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speedscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/speedscale/rate-limits/speedscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/speedscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/speedscale/finops/speedscale-finops.yml
  title: ''
  type: FinOps
  url: finops/speedscale-finops.yml
- group: auth
  href: https://artifacts.apis.io/speedscale/security/speedscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speedscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speedscale.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.speedscale.com
- group: company
  title: ''
  type: Blog
  url: https://speedscale.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://speedscale.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.speedscale.com
- group: start
  title: ''
  type: Signup
  url: https://app.speedscale.com/signup
- group: operate
  title: ''
  type: Support
  url: https://docs.speedscale.com/support/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/speedscale
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/speedscale
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/speedscaleinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/speedscale
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@speedscale
- group: build
  title: ''
  type: CLI
  url: https://github.com/speedscale/speedscale-cli
- group: other
  title: ''
  type: HelmChart
  url: https://github.com/speedscale/operator-helm
- group: build
  title: ''
  type: Examples
  url: https://github.com/speedscale/proxymock-examples
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.speedscale.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/speedscale/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/speedscale/speedy-template
created: '2026-03-26'
description: Speedscale is an API traffic replay and performance testing platform that captures production API traffic and replays it in test environments for load testing, regression testing, and validation of AI-generated code. It enables teams to simulate realistic traffic patterns without building test scripts from scratch, with native Kubernetes support, service virtualization for backend mocking, PII-safe replay, and MCP integration for AI coding agents (Claude Code, Cursor, Copilot).
examples:
- key_count: 10
  name: Speedscale Snapshot Example
  slug: speedscale-snapshot-example
finops:
- has_sources: false
  method: generated
  name: Speedscale Finops
  primary_unit: request
  service_category: API
  slug: speedscale-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speedscale.png
json_schemas:
- name: Speedscale Traffic Snapshot
  property_count: 10
  slug: speedscale-traffic
json_structures:
- name: Speedscale Traffic Structure
  property_count: 0
  slug: speedscale-traffic-structure
jsonld:
- class_count: 7
  name: Speedscale Context
  property_count: 11
  slug: speedscale-context
layout: provider
modified: '2026-05-02'
name: Speedscale
nav: Providers
network: true
overview: 'Speedscale is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Mocking, API Testing, Developer Tools, Kubernetes, and Load Testing.


  The Speedscale catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Speedscale''s developer surface includes documentation, engineering blog, pricing, signup flow, support, GitHub presence, YouTube channel, and 15 more developer resources.'
plans:
- name: Speedscale Plans Pricing
  plan_count: 3
  slug: speedscale-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Speedscale Rate Limits
  slug: speedscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Speedscale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: speedscale-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Speedscale API Rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: speedscale-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 34.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 33.8
    developer_ergonomics: 43.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speedscale/speedscale-2026-06-20T194303.png
security:
- kind: domain-security
  name: Speedscale Domain Security
  slug: speedscale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: speedscale
tags:
- API Mocking
- API Testing
- Developer Tools
- Kubernetes
- Load Testing
- Performance Testing
- Regression Testing
- Service Virtualization
- Traffic Replay
website: https://speedscale.com
---
