---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Kardinal Agentic Access
  operation_count: 15
  slug: kardinal-agentic-access
  summary_line: 15 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.kardinal.ai/api/v2
  baseurl_source: declared
  description: How to create, retrieve, update and delete plans.
  name: Kardinal Plan API
  phrasing_intents:
  - id: postPlan
    intent: Create an optimization plan
    question: How do I start optimizing a delivery plan from my resources and orders?
  - id: getPlansLight
    intent: List optimization plans
    question: Which delivery plans does Kardinal have for my agency?
  - id: getPlan
    intent: Get an optimization plan
    question: What resources and orders are in a particular plan?
  - id: putPlan
    intent: Update an optimization plan
    question: How do I change the orders in a plan I already created?
  - id: deletePlan
    intent: Delete an optimization plan
    question: How do I permanently delete a plan and its solution?
  - id: putPlanRunning
    intent: Stop or restart a plan's optimization
    question: How do I pause the optimization of a plan?
  - id: getLastPlanState
    intent: Get a plan's latest optimization state
    question: Is my plan still optimizing, or has it finished?
  phrasing_ops: 7
  slug: kardinal-plan-api
- baseURL: https://app.kardinal.ai/api/v2
  baseurl_source: declared
  description: The Solution API from Kardinal — 2 operation(s) for solution.
  name: Kardinal Solution API
  phrasing_intents:
  - id: getPlanSolution
    intent: Get the current best solution for a plan
    question: What is the best solution found so far for my plan?
  - id: getPlanSolutionObjectives
    intent: Get a plan solution's objective values
    question: How do I see how well a plan solution met its objectives?
  phrasing_ops: 2
  slug: kardinal-solution-api
- baseURL: https://app.kardinal.ai/api/v2
  baseurl_source: declared
  description: How to register, retrieve, update, and delete plan webhooks, and inspect their delivery results.
  name: Kardinal Webhook API
  phrasing_intents:
  - id: postPlanWebhook
    intent: Add a webhook to a plan
    question: How do I get plan events pushed to my own endpoint?
  - id: getPlanWebhooks
    intent: List a plan's webhooks
    question: Which webhooks are attached to a route plan?
  - id: getPlanWebhook
    intent: Get one webhook of a plan
    question: What URL and headers does a specific plan webhook use?
  - id: putPlanWebhook
    intent: Update a plan webhook
    question: How do I deactivate a webhook on a plan?
  - id: deletePlanWebhook
    intent: Delete a webhook from a plan
    question: How do I stop a plan from sending events to a webhook?
  - id: getPlanWebhookResults
    intent: List a plan webhook's delivery results
    question: Did my plan webhook reach its destination?
  phrasing_ops: 6
  slug: kardinal-webhook-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/kardinal/rate-limits/kardinal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kardinal-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/kardinal/capabilities/kardinal-capability-edges.yml
  title: Kardinal Business Capability Map
  type: CapabilityMap
  url: capabilities/kardinal-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://kardinal.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kardinal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kardinal.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kardinal.ai/api-reference/authenticate/request-a-password-token
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kardinal.ai/getting-started/first-api-call
- group: operate
  title: ''
  type: Support
  url: https://kardinal.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://kardinal.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://kardinal.ai/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KardinalAI
- group: commercial
  title: ''
  type: Pricing
  url: https://kardinal.ai/route-optimization-api/
- group: commercial
  title: Terms of Service (Laskar mobile application)
  type: TermsOfService
  url: https://kardinal.ai/terms-of-service-laskar/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kardinal.ai/privacy-policy/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://kardinal.ai/legal-notice/
- group: operate
  title: ''
  type: FAQ
  url: https://kardinal.ai/fr/faq-route-optimization/
- group: agent
  href: https://artifacts.apis.io/kardinal/mcp/kardinal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kardinal-mcp.yml
- group: build
  href: https://artifacts.apis.io/kardinal/mcp/kardinal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kardinal-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/kardinal/a2a/kardinal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kardinal-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kardinal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kardinal/llms/kardinal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kardinal-llms.txt
- group: auth
  href: https://artifacts.apis.io/kardinal/authentication/kardinal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kardinal-authentication.yml
- group: design
  href: https://artifacts.apis.io/kardinal/conventions/kardinal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kardinal-conventions.yml
- group: design
  href: https://artifacts.apis.io/kardinal/conventions/kardinal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kardinal-conventions.yml
- group: design
  href: https://artifacts.apis.io/kardinal/errors/kardinal-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kardinal-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kardinal/lifecycle/kardinal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kardinal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kardinal/conformance/kardinal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kardinal-conformance.yml
- group: design
  href: https://artifacts.apis.io/kardinal/data-model/kardinal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kardinal-data-model.yml
- group: start
  href: https://artifacts.apis.io/kardinal/sandbox/kardinal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kardinal-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/kardinal/plans/kardinal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kardinal-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kardinal/overlays/kardinal-aro-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kardinal-aro-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kardinal/agentic-access/kardinal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kardinal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kardinal/security/kardinal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kardinal-domain-security.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@kardinal.ai
- group: commercial
  href: https://artifacts.apis.io/kardinal/terms/kardinal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kardinal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kardinal/privacy/kardinal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kardinal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kardinal/eligibility/kardinal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kardinal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kardinal/ai-preferences/kardinal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kardinal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kardinal/data-license/kardinal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kardinal-data-license.yml
created: '2026-08-17'
description: Kardinal is a Paris-based logistics optimization company whose Always-on Route Optimization (ARO) API solves vehicle routing problems for last-mile delivery, post and parcel, waste and bulk transport, fresh delivery, field services and retail operators. Integrators submit a plan — resources (vehicles), orders (stops) and constraints such as capacities, time windows, driver skills and breaks — with a single idempotent PUT, and the engine optimizes it continuously rather than in a nightly batch, so new orders, cancellations, traffic and field updates are absorbed into the running solution instead of forcing a rerun. The REST API is documented with a published OpenAPI 3.0.3 definition covering 40 operations across authentication, plans, resources, orders and solutions, and is reachable per customer environment at https://<env>.kardinal.ai/api/v2 using short-lived JWT bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Kardinal Finops
  primary_unit: addresses
  service_category: ''
  slug: kardinal-finops
  template: false
image: https://kardinal.ai/wp-content/uploads/2020/01/cropped-Icon-blue-270x270.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.kardinal.ai over HTTP; 3 tools listed.
  name: Kardinal MCP Server
  slug: kardinal-api-docs
modified: '2026-08-17'
name: Kardinal
nav: Providers
network: true
overview: 'Kardinal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Plan API, Solution API, and Webhook API. Tagged areas include Company, Software-as-a-Service, Route Optimization, Vehicle Routing, and Last Mile Delivery.


  The Kardinal catalog on APIs.io includes 1 Spectral governance ruleset.


  Kardinal''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, FAQ, and 32 more developer resources.'
plans:
- name: Kardinal Plans Pricing
  plan_count: 2
  slug: kardinal-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Kardinal Rate Limits
  slug: kardinal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kardinal API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: kardinal-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.74
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 68.1
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kardinal/kardinal-2026-09-02T150130.png
security:
- kind: authentication
  name: Kardinal Authentication
  slug: kardinal-authentication
  summary_line: http · 5 schemes
- kind: domain-security
  name: Kardinal Domain Security
  slug: kardinal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate against the Kardinal ARO API and keep the token alive
  slug: kardinal-authenticate-and-refresh
  url: https://artifacts.apis.io/kardinal/skills/kardinal-authenticate-and-refresh.md
- name: Create a Kardinal plan and retrieve its optimized solution
  slug: kardinal-create-plan-and-get-solution
  url: https://artifacts.apis.io/kardinal/skills/kardinal-create-plan-and-get-solution.md
- name: Re-optimize a running Kardinal plan after a field disruption
  slug: kardinal-realtime-reoptimization
  url: https://artifacts.apis.io/kardinal/skills/kardinal-realtime-reoptimization.md
- name: Kardinal
  slug: kardinal-route-optimization
  url: https://artifacts.apis.io/kardinal/skills/kardinal-route-optimization.md
slug: kardinal
tags:
- Company
- Software-as-a-Service
- Route Optimization
- Vehicle Routing
- Last Mile Delivery
- Logistics
- Supply Chain
- Transportation
- Fleet Management
- Optimization
- A2A
website: https://kardinal.ai/
---
