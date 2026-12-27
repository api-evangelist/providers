---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Wandura AI Agentic Access
  operation_count: 9
  slug: wandura-ai-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.wandura.ai
  baseurl_source: declared
  description: The Jobs API from Wandura AI, for jobs.
  name: Wandura AI Jobs API
  slug: wandura-ai-jobs-api
- baseURL: https://api.wandura.ai
  baseurl_source: declared
  description: The Models API from Wandura AI, for models.
  name: Wandura AI Models API
  slug: wandura-ai-models-api
- baseURL: https://api.wandura.ai
  baseurl_source: declared
  description: The Styles API from Wandura AI, for styles.
  name: Wandura AI Styles API
  slug: wandura-ai-styles-api
artifact_total: 17
asyncapis:
- description: ''
  name: Wandura Ai Webhooks
  slug: wandura-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/wandura-ai/capabilities/wandura-ai-capability-edges.yml
  title: Wandura AI Business Capability Map
  type: CapabilityMap
  url: capabilities/wandura-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wandura-ai/agentic-access/wandura-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wandura-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wandura-ai/plans/wandura-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wandura-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/rules/wandura-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wandura-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/json-ld/wandura-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wandura-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/wandura-ai/vocabulary/wandura-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wandura-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wandura-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/asyncapi/wandura-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wandura-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/data-model/wandura-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wandura-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wandura-ai/changelog/wandura-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wandura-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/conventions/wandura-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wandura-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/conventions/wandura-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wandura-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wandura-ai/authentication/wandura-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wandura-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/wandura-ai/lifecycle/wandura-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wandura-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/lifecycle/wandura-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wandura-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/errors/wandura-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wandura-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wandura-ai/conformance/wandura-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wandura-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wandura-ai/llms/wandura-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wandura-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wandura-ai/well-known/wandura-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wandura-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wandura-ai/hosts/wandura-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wandura-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wandura-ai/vendors/wandura-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wandura-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wandura.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wandura.ai/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/wandura-ai/security/wandura-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wandura-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wandura.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wandura.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wandura.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.wandura.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wandura.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.wandura.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wandura.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wandura.ai/terms
created: '2026-11-28'
description: Wandura AI is a browser‑based AI creative studio that enables users to generate images, video, and audio using a variety of generative models. It offers tools such as Drama Studio, Cinema Studio, and Ads Studio, and operates on a credit‑based pricing model. The platform is a product of Apero Technologies Group Pte. Ltd., providing a no‑install, web‑only experience for creators and integrates with AI assistants via its MCP.
image: https://www.wandura.ai/og/20261030/home.jpg
json_schemas:
- name: JobRequest
  property_count: 28
  slug: wandura-ai-job-request
- name: Job
  property_count: 15
  slug: wandura-ai-job
- name: Model
  property_count: 27
  slug: wandura-ai-model
- name: RawJobRequest
  property_count: 20
  slug: wandura-ai-raw-job-request
- name: Style
  property_count: 14
  slug: wandura-ai-style
- name: ToolJobRequest
  property_count: 41
  slug: wandura-ai-tool-job-request
jsonld:
- class_count: 13
  name: Wandura Ai Context
  property_count: 117
  slug: wandura-ai-context
layout: provider
modified: '2026-11-28'
name: Wandura AI
nav: Providers
network: true
overview: 'Wandura AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Jobs API, Models API, and Styles API. Tagged areas include Artificial Intelligence, Creative, Media, Studio, and Generative.


  The Wandura AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wandura AI''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Wandura AI Plans Pricing
  plan_count: 5
  slug: wandura-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Wandura AI API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 2
  slug: wandura-ai-rules
score:
  band: developing
  composite: 51.8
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
    base: 52.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.82
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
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
  name: Wandura AI Authentication
  slug: wandura-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wandura AI Domain Security
  slug: wandura-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: wandura-ai-create-and-monitor-job
  slug: wandura-ai-create-and-monitor-job
  url: https://artifacts.apis.io/wandura-ai/skills/wandura-ai-create-and-monitor-job.md
slug: wandura-ai
tags:
- Artificial Intelligence
- Creative
- Media
- Studio
- Generative
website: https://wandura.ai/
---
