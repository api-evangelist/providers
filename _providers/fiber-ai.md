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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Fiber AI platform
  name: Fiber AI API
  slug: fiber-ai-api
- baseURL: https://api.fiber.ai
  baseurl_source: declared
  description: Welcome to the Fiber AI API!
  name: Fiber AI API API
  slug: fiber-ai-api-api
artifact_total: 15
asyncapis:
- description: ''
  name: Fiber Ai Webhooks
  slug: fiber-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/fiber-ai/rate-limits/fiber-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiber-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiber-ai/plans/fiber-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiber-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/rules/fiber-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fiber-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/json-ld/fiber-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiber-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fiber-ai/vocabulary/fiber-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiber-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/asyncapi/fiber-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fiber-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/data-model/fiber-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fiber-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/conventions/fiber-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fiber-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/conventions/fiber-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fiber-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fiber-ai/authentication/fiber-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiber-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/errors/fiber-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiber-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fiber-ai/conformance/fiber-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiber-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fiber-ai/llms/fiber-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiber-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fiber-ai/hosts/fiber-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiber-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiber-ai/vendors/fiber-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiber-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/fiber-ai/packages/fiber-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fiber-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.fiber.ai/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiber.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.fiber.ai/sign-up
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@fiberai/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiber.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fiber.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adarshal
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fiber.ai/account/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fiber.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.fiber.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://api.fiber.ai/docs/
- group: auth
  href: https://artifacts.apis.io/fiber-ai/security/fiber-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiber-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiber.ai/
created: '2026-11-07'
description: Fiber AI provides an agent‑native B2B data platform enabling sales, recruiting, and go‑to‑market teams to discover companies and contacts, enrich profiles, and run bulk audience workflows via API, MCP, or the Fiber AI plugin. The service offers clear cost controls, privacy‑first data handling, and integrates with LLM agents to automate outreach and talent sourcing.
image: https://www.fiber.ai/favicon.ico
json_schemas:
- name: Department size threshold
  property_count: 8
  slug: fiber-ai-department-size-threshold-response
- name: Job posting with keyword
  property_count: 11
  slug: fiber-ai-job-posting-with-keyword-response
- name: Job posting with keyword
  property_count: 10
  slug: fiber-ai-job-posting-with-keyword
- name: Person changed company
  property_count: 10
  slug: fiber-ai-person-changed-company-response
- name: Contact change
  property_count: 10
  slug: fiber-ai-person-contact-change-response
- name: Tracker signal output
  property_count: 15
  slug: fiber-ai-tracker-signal-output
jsonld:
- class_count: 120
  name: Fiber Ai Context
  property_count: 164
  slug: fiber-ai-context
layout: provider
modified: '2026-11-07'
name: Fiber AI
nav: Providers
network: true
overview: 'Fiber AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include B2B, Data Platform, Sales, Recruiting, and Artificial Intelligence.


  The Fiber AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fiber AI''s developer surface includes authentication, signup flow, pricing, getting-started guide, documentation, API reference, and 23 more developer resources.'
plans:
- name: Fiber AI Plans Pricing
  plan_count: 5
  slug: fiber-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Fiber AI Rate Limits
  slug: fiber-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Fiber AI API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 12
  slug: fiber-ai-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fiber AI Authentication
  slug: fiber-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Fiber AI Domain Security
  slug: fiber-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fiber-ai
tags:
- B2B
- Data Platform
- Sales
- Recruiting
- Artificial Intelligence
website: https://fiber.ai/
---
