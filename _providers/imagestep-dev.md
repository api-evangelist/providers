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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: ImageStep Agentic Access
  operation_count: 53
  slug: imagestep-dev-agentic-access
  summary_line: 53 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'The agent contract face. `GET /api/v1/agent-guidelines` is the operating rules as one document — public, no key needed. `POST /api/v1/feedback` reports what ImageStep could not do, instead of routing '
  name: ImageStep Agent API
  slug: imagestep-dev-agent-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: The models the AI ops run on — what `model` may name on a job or a preset step, with each model's price, its categories and how big an image it is handed
  name: ImageStep AI Models API
  slug: imagestep-dev-ai-models-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'API keys are issued, listed and revoked from a signed-in console session: a key cannot manage credentials, because one that could mint more could outlive its own revocation. The one exception points t'
  name: ImageStep API Key Management API
  slug: imagestep-dev-api-key-management-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: The images you store. Three ways in — one call with the bytes as the body, the three-step upload for large files and batches, or a public URL this service fetches — then search, collections and tags t
  name: ImageStep Asset Management API
  slug: imagestep-dev-asset-management-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'Asynchronous work: an op, a saved preset or inline steps over a batch of assets, run as one job with a handle. Price it with a dry run, wait on it in the same call or follow it by id or webhook, cance'
  name: ImageStep Job Management API
  slug: imagestep-dev-job-management-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'The catalogue of atomic operations: what `POST /api/v1/jobs` accepts in `op`, with each op''s parameter contract, its price as data, an example request and the endpoint that runs it synchronously, if a'
  name: ImageStep Ops API
  slug: imagestep-dev-ops-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'Presets: named, versioned lists of steps — atomic ops and processing-registry steps — saved once and run by slug, id or slug@version'
  name: ImageStep Preset Management API
  slug: imagestep-dev-preset-management-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: Run a deterministic operation while you wait. Nothing is stored.
  name: ImageStep Synchronous images API
  slug: imagestep-dev-synchronous-images-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'HTML/CSS render templates for the render_template op: create, version, import/export'
  name: ImageStep Template Management API
  slug: imagestep-dev-template-management-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: 'What this account spent over a window — credits, jobs, items and synchronous calls — grouped by op, API key or day: the number an agent holds a budget against'
  name: ImageStep Usage API
  slug: imagestep-dev-usage-api
- baseURL: https://api.imagestep.dev
  baseurl_source: declared
  description: Register URLs to receive job events instead of polling, and read back what was delivered. At most 10 endpoints per account. Every delivery is signed with the endpoint's secret and retried until your r
  name: ImageStep Webhooks API
  slug: imagestep-dev-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Imagestep Dev Webhooks
  slug: imagestep-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/imagestep-dev/capabilities/imagestep-dev-capability-edges.yml
  title: ImageStep Business Capability Map
  type: CapabilityMap
  url: capabilities/imagestep-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/imagestep-dev/agentic-access/imagestep-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imagestep-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/imagestep-dev/plans/imagestep-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagestep-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/rules/imagestep-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/imagestep-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/json-ld/imagestep-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imagestep-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/imagestep-dev/vocabulary/imagestep-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imagestep-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/imagestep-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/asyncapi/imagestep-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/imagestep-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/data-model/imagestep-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imagestep-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/imagestep-dev/cli/imagestep-dev-cli.yml
  title: ''
  type: CLI
  url: cli/imagestep-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/imagestep-dev/changelog/imagestep-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imagestep-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/conventions/imagestep-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/imagestep-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/conventions/imagestep-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imagestep-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/imagestep-dev/authentication/imagestep-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imagestep-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/imagestep-dev/lifecycle/imagestep-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/imagestep-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/lifecycle/imagestep-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imagestep-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/errors/imagestep-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imagestep-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imagestep-dev/conformance/imagestep-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagestep-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imagestep-dev/llms/imagestep-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagestep-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagestep-dev/well-known/imagestep-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagestep-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagestep-dev/hosts/imagestep-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagestep-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagestep-dev/vendors/imagestep-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagestep-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/imagestep-dev/packages/imagestep-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/imagestep-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/imagestep-dev/packages/imagestep-dev-packages.yml
  title: ''
  type: Packages
  url: packages/imagestep-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagestep.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://imagestep.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagestep.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://imagestep.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://imagestep.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://imagestep.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://imagestep.dev/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://imagestep.dev/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.imagestep.dev</code
- group: docs
  title: ''
  type: APIReference
  url: https://api.imagestep.dev/docs
- group: auth
  href: https://artifacts.apis.io/imagestep-dev/security/imagestep-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagestep-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagestep.dev/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://imagestep.dev/.well-known/agent-skills/index.json
created: '2026-11-12'
description: ImageStep is built by an independent developer for people who wire image steps into n8n workflows, agents and scripts. It provides powerful image manipulation capabilities such as background removal, upscaling, conversion, and metadata extraction, all accessible via a simple REST API for automation and integration.
image: https://imagestep.dev/og.png
json_schemas:
- name: EndpointRequest
  property_count: 4
  slug: imagestep-dev-endpoint-request
- name: FinishUploadRequest
  property_count: 5
  slug: imagestep-dev-finish-upload-request
- name: FromUrlRequest
  property_count: 4
  slug: imagestep-dev-from-url-request
- name: JobRequest
  property_count: 18
  slug: imagestep-dev-job-request
- name: PresetData
  property_count: 14
  slug: imagestep-dev-preset-data
- name: TemplateData
  property_count: 13
  slug: imagestep-dev-template-data
jsonld:
- class_count: 110
  name: Imagestep Dev Context
  property_count: 244
  slug: imagestep-dev-context
layout: provider
modified: '2026-11-12'
name: ImageStep
nav: Providers
network: true
overview: 'ImageStep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent API, AI Models API, API Key Management API, and 8 more. Tagged areas include Automation, AIOps, Deterministic Ops, SDK, and CLI.


  The ImageStep catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ImageStep''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, getting-started guide, and 30 more developer resources.'
plans:
- name: ImageStep Plans Pricing
  plan_count: 5
  slug: imagestep-dev-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: ImageStep API Rules
  rule_count: 73
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 11
  slug: imagestep-dev-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.48
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imagestep-dev/imagestep-dev-2026-12-08T220049.png
security:
- kind: authentication
  name: ImageStep Authentication
  slug: imagestep-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ImageStep Domain Security
  slug: imagestep-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: imagestep-dev-feedback-cycle
  slug: imagestep-dev-feedback-cycle
  url: https://artifacts.apis.io/imagestep-dev/skills/imagestep-dev-feedback-cycle.md
- name: imagestep-dev-submit-and-fetch-job
  slug: imagestep-dev-submit-and-fetch-job
  url: https://artifacts.apis.io/imagestep-dev/skills/imagestep-dev-submit-and-fetch-job.md
- name: imagestep-dev-upload-and-retrieve-asset
  slug: imagestep-dev-upload-and-retrieve-asset
  url: https://artifacts.apis.io/imagestep-dev/skills/imagestep-dev-upload-and-retrieve-asset.md
- name: imagestep-dev-webhook-setup
  slug: imagestep-dev-webhook-setup
  url: https://artifacts.apis.io/imagestep-dev/skills/imagestep-dev-webhook-setup.md
slug: imagestep-dev
tags:
- Automation
- AIOps
- Deterministic Ops
- SDK
- CLI
website: https://imagestep.dev/
---
