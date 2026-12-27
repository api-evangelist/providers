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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: flatmark Agentic Access
  operation_count: 10
  slug: flatmark-dev-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.flatmark.dev
  baseurl_source: declared
  description: Check your plan, your remaining requests and credits, and what your plan includes. `GET /v1/me` is always free.
  name: flatmark Account API
  slug: flatmark-dev-account-api
- baseURL: https://api.flatmark.dev
  baseurl_source: declared
  description: The Convert API from flatmark — 3 operation(s) for convert.
  name: flatmark Convert API
  slug: flatmark-dev-convert-api
- baseURL: https://api.flatmark.dev
  baseurl_source: declared
  description: Track work submitted to the queue. Poll one job by id, or list your recent jobs. The submitting call returns the job id and its poll URL. Polling and listing are free.
  name: flatmark Jobs API
  slug: flatmark-dev-jobs-api
- baseURL: https://api.flatmark.dev
  baseurl_source: declared
  description: 'Get events POSTed to your own https endpoint, signed per [Standard Webhooks](https://www.standardwebhooks.com/): verify the `webhook-signature` header with the endpoint''s secret, and use `webhook-id` '
  name: flatmark Webhooks API
  slug: flatmark-dev-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Flatmark Dev Webhooks
  slug: flatmark-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/flatmark-dev/capabilities/flatmark-dev-capability-edges.yml
  title: flatmark Business Capability Map
  type: CapabilityMap
  url: capabilities/flatmark-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flatmark-dev/agentic-access/flatmark-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flatmark-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flatmark-dev/plans/flatmark-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flatmark-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/rules/flatmark-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/flatmark-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/json-ld/flatmark-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flatmark-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/flatmark-dev/vocabulary/flatmark-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flatmark-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flatmark-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/asyncapi/flatmark-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flatmark-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/data-model/flatmark-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flatmark-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/errors/flatmark-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flatmark-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flatmark-dev/conformance/flatmark-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flatmark-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flatmark-dev/llms/flatmark-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flatmark-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/flatmark-dev/well-known/flatmark-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flatmark-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/flatmark-dev/hosts/flatmark-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flatmark-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flatmark.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://flatmark.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flatmark.dev/privacy
- group: auth
  href: https://artifacts.apis.io/flatmark-dev/authentication/flatmark-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flatmark-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flatmark-dev/security/flatmark-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatmark-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flatmark.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://flatmark.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flatmark.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://flatmark.dev/auth/register
- group: start
  title: ''
  type: Login
  url: https://flatmark.dev/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://flatmark.dev/connect
created: '2026-11-08'
description: Flatmark provides a REST API and MCP server that converts PDF, Word, PowerPoint, Excel, and HTML documents into Markdown format, enabling efficient retrieval-augmented generation (RAG) and agent workflows. Hosted in Germany, the service offers a free tier and paid plans (Essential and Scale) with transparent pricing. The platform emphasizes developer-friendly tooling, clear documentation, and open-source SDKs for easy integration into applications.
image: https://flatmark.dev/app-static/brand/og.png
json_schemas:
- name: Body_submit_conversion_job
  property_count: 2
  slug: flatmark-dev-body-submit-conversion-job
- name: JobResponse
  property_count: 8
  slug: flatmark-dev-job-response
- name: JobSubmitResponse
  property_count: 5
  slug: flatmark-dev-job-submit-response
- name: MeResponse
  property_count: 5
  slug: flatmark-dev-me-response
- name: WebhookEndpointCreated
  property_count: 8
  slug: flatmark-dev-webhook-endpoint-created
- name: WebhookEndpointRequest
  property_count: 3
  slug: flatmark-dev-webhook-endpoint-request
jsonld:
- class_count: 15
  name: Flatmark Dev Context
  property_count: 44
  slug: flatmark-dev-context
layout: provider
modified: '2026-11-08'
name: flatmark
nav: Providers
network: true
overview: 'flatmark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Convert API, Jobs API, and 1 more. Tagged areas include PDF, Markdown, Conversion, and RAG.


  The flatmark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  flatmark''s developer surface includes support, authentication, documentation, pricing, signup flow, getting-started guide, and 19 more developer resources.'
plans:
- name: flatmark Plans Pricing
  plan_count: 3
  slug: flatmark-dev-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: flatmark API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 4
  slug: flatmark-dev-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.92
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 26.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: flatmark Authentication
  slug: flatmark-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: flatmark Domain Security
  slug: flatmark-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: convert-document
  slug: flatmark-dev-convert-document
  url: https://artifacts.apis.io/flatmark-dev/skills/flatmark-dev-convert-document.md
slug: flatmark-dev
tags:
- PDF
- Markdown
- Conversion
- RAG
website: https://flatmark.dev/
---
