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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OYA AI Inc. API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: OYA AI Inc. API
  slug: getoya-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/getoya-ai/capabilities/getoya-ai-capability-edges.yml
  title: OYA AI Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/getoya-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getoya-ai/plans/getoya-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getoya-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getoya-ai/rules/getoya-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getoya-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getoya-ai/json-ld/getoya-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getoya-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getoya-ai/vocabulary/getoya-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getoya-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getoya-ai/data-model/getoya-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getoya-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/getoya-ai/cli/getoya-ai-cli.yml
  title: ''
  type: CLI
  url: cli/getoya-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/getoya-ai/authentication/getoya-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getoya-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/getoya-ai/conformance/getoya-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getoya-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getoya-ai/llms/getoya-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getoya-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getoya-ai/well-known/getoya-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getoya-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getoya-ai/hosts/getoya-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getoya-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getoya-ai/vendors/getoya-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getoya-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://getoya.ai/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getoya.ai/terms
- group: build
  title: ''
  type: SDKs
  url: https://github.com/OyadotAI/oya-browser/tree/main/packages/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.getoya.ai/
- group: auth
  href: https://artifacts.apis.io/getoya-ai/security/getoya-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getoya-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getoya.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getoya.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getoya.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getoya.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://getoya.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://getoya.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getoya.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getoya.ai/privacy
coverage:
  checked: '2026-11-10'
  detail: Documentation is HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://getoya.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: OYA AI Inc. provides an automation platform for AI agent builders, enabling repeatable task execution. The service offers a web‑based runtime where agents can be inspected, replayed with new inputs, and refined over time. It supports integration with Claude, OpenAI, and other LLMs, and includes a CLI for local development. Pricing includes a free tier with usage‑based billing, and the platform emphasizes sandboxed, secure execution of autonomous agents.
image: https://getoya.ai/opengraph-image?5f476ed1b2fd1cae
json_schemas:
- name: PostApiAgencyCustomersRequest
  property_count: 4
  slug: getoya-ai-post-api-agency-customers-request
- name: PostApiSkillsImportFolderRequest
  property_count: 1
  slug: getoya-ai-post-api-skills-import-folder-request
- name: PostApiTemplatesRequest
  property_count: 10
  slug: getoya-ai-post-api-templates-request
- name: PostApiV1ChatCompletionsRequest
  property_count: 2
  slug: getoya-ai-post-api-v1-chat-completions-request
- name: PostApiV1ChatCompletionsResponse
  property_count: 2
  slug: getoya-ai-post-api-v1-chat-completions-response
- name: PutApiAgentsIdSkillsSyncRequest
  property_count: 1
  slug: getoya-ai-put-api-agents-id-skills-sync-request
jsonld:
- class_count: 7
  name: Getoya Ai Context
  property_count: 21
  slug: getoya-ai-context
layout: provider
modified: '2026-11-10'
name: OYA AI Inc.
nav: Providers
network: true
overview: 'OYA AI Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Platform, and Agents.


  The OYA AI Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OYA AI Inc.''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
plans:
- name: OYA AI Inc. Plans Pricing
  plan_count: 3
  slug: getoya-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OYA AI Inc. API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: getoya-ai-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 65.1
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 40.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getoya-ai/getoya-ai-2026-12-08T212138.png
security:
- kind: authentication
  name: OYA AI Inc. Authentication
  slug: getoya-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OYA AI Inc. Domain Security
  slug: getoya-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getoya-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Platform
- Agents
website: https://getoya.ai/
---
