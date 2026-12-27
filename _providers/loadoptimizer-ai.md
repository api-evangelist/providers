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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: LoadOptimizer.ai Agentic Access
  operation_count: 24
  slug: loadoptimizer-ai-agentic-access
  summary_line: 24 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.loadoptimizer.ai/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from LoadOptimizer.ai — 1 operation(s) for health.
  name: LoadOptimizer.ai Health API
  slug: loadoptimizer-ai-health-api
- baseURL: https://api.loadoptimizer.ai/v2
  baseurl_source: declared
  description: The Jobs API from LoadOptimizer.ai — 2 operation(s) for jobs.
  name: LoadOptimizer.ai Jobs API
  slug: loadoptimizer-ai-jobs-api
- baseURL: https://api.loadoptimizer.ai/v2
  baseurl_source: declared
  description: Store your own carriers and cargo units (SKUs) once and reference them from a job by id.
  name: LoadOptimizer.ai Libraries API
  slug: loadoptimizer-ai-libraries-api
- baseURL: https://api.loadoptimizer.ai/v2
  baseurl_source: declared
  description: Keep the runs that matter under a name, within your plan's limit per problem type.
  name: LoadOptimizer.ai Saved loads API
  slug: loadoptimizer-ai-saved-loads-api
artifact_total: 13
asyncapis:
- description: ''
  name: Loadoptimizer Ai Webhooks
  slug: loadoptimizer-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/loadoptimizer-ai/mcp/loadoptimizer-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/loadoptimizer-ai-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/loadoptimizer-ai/capabilities/loadoptimizer-ai-capability-edges.yml
  title: LoadOptimizer.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/loadoptimizer-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loadoptimizer-ai/agentic-access/loadoptimizer-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loadoptimizer-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loadoptimizer-ai/plans/loadoptimizer-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loadoptimizer-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loadoptimizer-ai/rules/loadoptimizer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/loadoptimizer-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/loadoptimizer-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loadoptimizer-ai/asyncapi/loadoptimizer-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loadoptimizer-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/loadoptimizer-ai/conventions/loadoptimizer-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/loadoptimizer-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/loadoptimizer-ai/conventions/loadoptimizer-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loadoptimizer-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loadoptimizer-ai/authentication/loadoptimizer-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loadoptimizer-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/loadoptimizer-ai/conformance/loadoptimizer-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loadoptimizer-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loadoptimizer-ai/llms/loadoptimizer-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loadoptimizer-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/loadoptimizer-ai/well-known/loadoptimizer-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loadoptimizer-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/loadoptimizer-ai/hosts/loadoptimizer-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loadoptimizer-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loadoptimizer.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loadoptimizer.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.loadoptimizer.ai/auth/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.loadoptimizer.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.loadoptimizer.ai/docs/quickstart.html
- group: auth
  href: https://artifacts.apis.io/loadoptimizer-ai/security/loadoptimizer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loadoptimizer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loadoptimizer.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.loadoptimizer.ai/docs/
- group: commercial
  href: https://artifacts.apis.io/loadoptimizer-ai/terms/loadoptimizer-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loadoptimizer-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loadoptimizer-ai/eligibility/loadoptimizer-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loadoptimizer-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/loadoptimizer-ai/ai-preferences/loadoptimizer-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/loadoptimizer-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/loadoptimizer-ai/data-license/loadoptimizer-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loadoptimizer-ai-data-license.yml
created: '2026-10-02'
description: LoadOptimizer.ai provides an AI‑powered 3‑D load‑planning service for containers, trucks and pallets. Its API lets developers submit a job describing items, dimensions and constraints, then poll for a detailed load plan that optimizes space utilization, reduces trips and cuts costs. The platform supports REST/JSON with OpenAPI 3.1, offers idempotent job handling, and includes authentication via API keys. It targets logistics, shipping and warehousing companies seeking automated load optimization.
finops:
- has_sources: true
  method: derived
  name: LoadOptimizer.ai Finops
  primary_unit: ''
  service_category: ''
  slug: loadoptimizer-ai-finops
  template: true
layout: provider
modified: '2026-10-02'
name: LoadOptimizer.ai
nav: Providers
network: true
overview: 'LoadOptimizer.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Jobs API, Libraries API, and 1 more. Tagged areas include Logistics, Artificial Intelligence, Load Planning, Optimization, and Shipping.


  The LoadOptimizer.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LoadOptimizer.ai''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: LoadOptimizer.ai Plans Pricing
  plan_count: 5
  slug: loadoptimizer-ai-plans-pricing
- name: LoadOptimizer.ai Price Estimates
  plan_count: 0
  slug: loadoptimizer-ai-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: LoadOptimizer.ai API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: loadoptimizer-ai-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 30
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 69.5
    developer_ergonomics: 36.6
    discoverability: 71.7
    operational_transparency: 7.1
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loadoptimizer-ai/loadoptimizer-ai-2026-10-11T110541.png
security:
- kind: authentication
  name: LoadOptimizer.ai Authentication
  slug: loadoptimizer-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LoadOptimizer.ai Domain Security
  slug: loadoptimizer-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: loadoptimizer-ai-submit-optimization-job
  slug: loadoptimizer-ai-submit-optimization-job
  url: https://artifacts.apis.io/loadoptimizer-ai/skills/loadoptimizer-ai-submit-optimization-job.md
slug: loadoptimizer-ai
tags:
- Logistics
- Artificial Intelligence
- Load Planning
- Optimization
- Shipping
website: https://www.loadoptimizer.ai/
---
