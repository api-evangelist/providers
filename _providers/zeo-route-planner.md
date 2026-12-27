---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://zrprailsbackendapi.zeorouteplanner.com
  baseurl_source: declared
  description: 'REST API for Zeo Route Planner fleet accounts: list, create, update and delete drivers, add stops, create routes for drivers, retrieve route details and the optimized stop sequence, list driver and st'
  name: Zeo Route Planner API
  slug: zeo-route-planner-api
- baseURL: https://zeorouteplanner.com
  baseurl_source: declared
  description: 'The route-optimization endpoint Zeo Route Planner publishes for AI assistants through its ai-plugin.json manifest: it accepts a start address, optional end address, start time, stop duration and a lis'
  name: Zeo Route Planner Plugin API
  slug: zeo-route-planner-plugin-api
artifact_total: 16
common:
- group: start
  title: ''
  type: Sandbox
  url: https://app.zeorouteplanner.com/team/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.zeoroute.com/v1/routes
- group: operate
  href: https://artifacts.apis.io/zeo-route-planner/rate-limits/zeo-route-planner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zeo-route-planner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zeo-route-planner/plans/zeo-route-planner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeo-route-planner-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/rules/zeo-route-planner-rules.yml
  title: ''
  type: Spectral
  url: rules/zeo-route-planner-rules.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/json-ld/zeo-route-planner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeo-route-planner-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/vocabulary/zeo-route-planner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeo-route-planner-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zeo-route-planner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/data-model/zeo-route-planner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeo-route-planner-data-model.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/conventions/zeo-route-planner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zeo-route-planner-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zeo-route-planner/authentication/zeo-route-planner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeo-route-planner-authentication.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/errors/zeo-route-planner-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeo-route-planner-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zeo-route-planner/conformance/zeo-route-planner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeo-route-planner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zeo-route-planner/llms/zeo-route-planner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeo-route-planner-llms.txt
- group: agent
  href: https://artifacts.apis.io/zeo-route-planner/well-known/zeo-route-planner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeo-route-planner-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeo-route-planner/hosts/zeo-route-planner-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeo-route-planner-hosts.yml
- group: build
  href: https://artifacts.apis.io/zeo-route-planner/integrations/zeo-route-planner-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zeo-route-planner-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://zeorouteplanner.com/
- group: auth
  href: https://artifacts.apis.io/zeo-route-planner/security/zeo-route-planner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeo-route-planner-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.zeorouteplanner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zeorouteplanner.com/llms-docs/features/integrations-platform/zeo-api-webhooks.md
- group: company
  title: ''
  type: Blog
  url: https://zeorouteplanner.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://zeorouteplanner.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.zeorouteplanner.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.zeorouteplanner.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeorouteplanner.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeorouteplanner.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://zeorouteplanner.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://zeorouteplanner.com/faqs/
- group: build
  title: ''
  type: Integrations
  url: https://zeorouteplanner.com/llms-docs/features/integrations-platform/zeo-native-integrations.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeo-auto/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zeoauto
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCTi4bhVXm2WywS9cbjMjHWA
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zeorouteplanner.com/privacy-policy/
created: '2026-12-24'
description: Zeo Route Planner, built by Expronto Technologies Inc (founded 2019, Y Combinator backed), is route-optimization software for delivery drivers and fleet teams. It plans and optimizes multi-stop routes, dispatches them to drivers, tracks progress live, collects proof of delivery and keeps customers updated on iOS, Android and the web. Its REST API lets fleet owners manage drivers, create stops and routes, retrieve optimized route sequences and run pickup-and-delivery routes, with webhooks for stop progress events; API and webhook access is included in the Fleet Management and Enterprise plans.
image: https://zeorouteplanner.com/assets/logo_new/Group%20209@2x.png
json_schemas:
- name: PostApiV5RouteStopRequest
  property_count: 19
  slug: zeo-route-planner-post-api-v5-route-stop-request
- name: PostApiV5RoutesRequest
  property_count: 12
  slug: zeo-route-planner-post-api-v5-routes-request
- name: PostApiV6RoutesRequest
  property_count: 10
  slug: zeo-route-planner-post-api-v6-routes-request
- name: PostApiV6RoutesResponse
  property_count: 15
  slug: zeo-route-planner-post-api-v6-routes-response
- name: PostApiV6RoutesRouteidRequest
  property_count: 10
  slug: zeo-route-planner-post-api-v6-routes-routeid-request
- name: PutApiV5DriversDriveridRequest
  property_count: 5
  slug: zeo-route-planner-put-api-v5-drivers-driverid-request
jsonld:
- class_count: 23
  name: Zeo Route Planner Context
  property_count: 51
  slug: zeo-route-planner-context
layout: provider
modified: '2026-12-24'
name: Zeo Route Planner
nav: Providers
network: true
overview: 'Zeo Route Planner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Plugin API, and 1 more. Tagged areas include Company, Route Optimization, Logistics, Last Mile Delivery, and Fleet Management.


  The Zeo Route Planner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zeo Route Planner''s developer surface includes sandbox, authentication, API reference, documentation, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Zeo Route Planner Plans Pricing
  plan_count: 2
  slug: zeo-route-planner-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Zeo Route Planner Rate Limits
  slug: zeo-route-planner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Zeo Route Planner API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 2
  slug: zeo-route-planner-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zeo Route Planner Authentication
  slug: zeo-route-planner-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zeo Route Planner Domain Security
  slug: zeo-route-planner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: zeo-route-planner-dispatch-optimized-route
  slug: zeo-route-planner-dispatch-optimized-route
  url: https://artifacts.apis.io/zeo-route-planner/skills/zeo-route-planner-dispatch-optimized-route.md
- name: zeo-route-planner-manage-drivers
  slug: zeo-route-planner-manage-drivers
  url: https://artifacts.apis.io/zeo-route-planner/skills/zeo-route-planner-manage-drivers.md
slug: zeo-route-planner
tags:
- Company
- Route Optimization
- Logistics
- Last Mile Delivery
- Fleet Management
- Delivery
- Webhook
website: https://zeorouteplanner.com/
---
