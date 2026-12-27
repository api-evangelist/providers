---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 1
  name: varg.ai Agentic Access
  operation_count: 115
  slug: varg-ai-agentic-access
  summary_line: 115 operations · 57 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Identity and API key management
  name: varg.ai Account API
  slug: varg-ai-account-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Spend, runs and files over time — summaries, time series, breakdowns, activity
  name: varg.ai Analytics API
  slug: varg-ai-analytics-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Balance, usage, and transaction history
  name: varg.ai Billing API
  slug: varg-ai-billing-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Upload, import, probe, and manage files
  name: varg.ai Files API
  slug: varg-ai-files-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Group files into folders and file generated output automatically
  name: varg.ai Folders API
  slug: varg-ai-folders-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Create generation jobs (image, video, speech, music, transcription, ffmpeg, render, pipeline)
  name: varg.ai Generation API
  slug: varg-ai-generation-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Poll and manage job lifecycle
  name: varg.ai Jobs API
  slug: varg-ai-jobs-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Resolve which job produced a file
  name: varg.ai Lineage API
  slug: varg-ai-lineage-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Browse and apply reusable parameter values — voices, styles
  name: varg.ai Presets API
  slug: varg-ai-presets-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Estimate costs and browse the price catalog
  name: varg.ai Pricing API
  slug: varg-ai-pricing-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Search and publish to varg how to — agent skills, components and tutorials for AI video
  name: varg.ai Skills API
  slug: varg-ai-skills-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Browse, publish, use and render community templates
  name: varg.ai Templates API
  slug: varg-ai-templates-api
- baseURL: https://api.varg.ai/v2
  baseurl_source: declared
  description: Discover tools, their schemas, and call any tool generically
  name: varg.ai Tools API
  slug: varg-ai-tools-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/varg-ai/capabilities/varg-ai-capability-edges.yml
  title: varg.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/varg-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/varg-ai/agentic-access/varg-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/varg-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/varg-ai/plans/varg-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varg-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/rules/varg-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/varg-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/json-ld/varg-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/varg-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/varg-ai/vocabulary/varg-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/varg-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/varg-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/data-model/varg-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/varg-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/varg-ai/cli/varg-ai-cli.yml
  title: ''
  type: CLI
  url: cli/varg-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/conventions/varg-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/varg-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/conventions/varg-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/varg-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/varg-ai/authentication/varg-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/varg-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/errors/varg-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/varg-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/varg-ai/conformance/varg-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varg-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/varg-ai/llms/varg-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varg-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/varg-ai/a2a/varg-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/varg-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/varg-ai/well-known/varg-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/varg-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/varg-ai/hosts/varg-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varg-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/varg-ai/vendors/varg-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/varg-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/varg-ai/packages/varg-ai-packages.yml
  title: ''
  type: Packages
  url: packages/varg-ai-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://varg.ai/dashboard/tools/playground
- group: build
  title: ''
  type: SDKs
  url: https://varg.ai/sdk
- group: start
  title: ''
  type: Login
  url: https://varg.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vargHQ
- group: operate
  title: ''
  type: ChangeLog
  url: https://varg.ai/changelog
- group: auth
  href: https://artifacts.apis.io/varg-ai/security/varg-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varg-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varg.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.varg.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.varg.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.varg.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://varg.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://varg.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://varg.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://varg.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://varg.ai/terms
created: '2026-11-27'
description: varg.ai is an AI video platform for teams that turns brief text prompts into finished, publish‑ready videos. Users can collaborate in shared workspaces, choose from over 2,000 AI video models and tools, and access the service via REST API, SDKs, and MCP connectors for Claude, ChatGPT, Cursor, and VS Code. The platform includes pricing plans, an academy, and extensive documentation.
image: https://varg.ai/meta.webp
json_schemas:
- name: EventBatch
  property_count: 2
  slug: varg-ai-event-batch
- name: Job
  property_count: 32
  slug: varg-ai-job
- name: ResourceFile
  property_count: 19
  slug: varg-ai-resource-file
- name: SkillCard
  property_count: 15
  slug: varg-ai-skill-card
- name: SkillPublishInput
  property_count: 24
  slug: varg-ai-skill-publish-input
- name: Template
  property_count: 21
  slug: varg-ai-template
jsonld:
- class_count: 120
  name: Varg Ai Context
  property_count: 328
  slug: varg-ai-context
layout: provider
modified: '2026-11-27'
name: varg.ai
nav: Providers
network: true
overview: 'varg.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Analytics API, Billing API, and 10 more. Tagged areas include Artificial Intelligence, Video, Platform, and Collaboration.


  The varg.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  varg.ai''s developer surface includes CLI, authentication, sandbox, changelog, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: varg.ai Plans Pricing
  plan_count: 5
  slug: varg-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: varg.ai API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 15
  slug: varg-ai-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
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
    score: 11.1
security:
- kind: authentication
  name: varg.ai Authentication
  slug: varg-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: varg.ai Domain Security
  slug: varg-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: varg-ai-create-and-share-api-key
  slug: varg-ai-create-and-share-api-key
  url: https://artifacts.apis.io/varg-ai/skills/varg-ai-create-and-share-api-key.md
- name: varg-ai-upload-and-list-files
  slug: varg-ai-upload-and-list-files
  url: https://artifacts.apis.io/varg-ai/skills/varg-ai-upload-and-list-files.md
slug: varg-ai
tags:
- Artificial Intelligence
- Video
- Platform
- Collaboration
website: https://varg.ai/
---
