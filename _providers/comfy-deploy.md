---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Comfy Deploy Agentic Access
  operation_count: 3
  slug: comfy-deploy-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.comfydeploy.com/api
  baseurl_source: declared
  description: The Callbacks API from Comfy Deploy, for callbacks.
  name: Comfy Deploy Callbacks API
  slug: comfy-deploy-callbacks-api
- baseURL: https://api.comfydeploy.com/api
  baseurl_source: declared
  description: The Run API from Comfy Deploy, for run.
  name: Comfy Deploy Run API
  slug: comfy-deploy-run-api
artifact_total: 11
asyncapis:
- description: ''
  name: Comfy Deploy Webhooks
  slug: comfy-deploy-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/comfy-deploy/agentic-access/comfy-deploy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comfy-deploy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/rules/comfy-deploy-rules.yml
  title: ''
  type: Spectral
  url: rules/comfy-deploy-rules.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/json-ld/comfy-deploy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comfy-deploy-context.jsonld
- group: design
  href: https://artifacts.apis.io/comfy-deploy/vocabulary/comfy-deploy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comfy-deploy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/asyncapi/comfy-deploy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/comfy-deploy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/data-model/comfy-deploy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comfy-deploy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/comfy-deploy/changelog/comfy-deploy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comfy-deploy-changelog.yml
- group: auth
  href: https://artifacts.apis.io/comfy-deploy/authentication/comfy-deploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comfy-deploy-authentication.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/errors/comfy-deploy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comfy-deploy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comfy-deploy/conformance/comfy-deploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comfy-deploy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comfy-deploy/llms/comfy-deploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comfy-deploy-llms.txt
- group: other
  href: https://artifacts.apis.io/comfy-deploy/hosts/comfy-deploy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comfy-deploy-hosts.yml
- group: other
  href: https://artifacts.apis.io/comfy-deploy/vendors/comfy-deploy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comfy-deploy-vendors.yml
- group: build
  href: https://artifacts.apis.io/comfy-deploy/packages/comfy-deploy-packages.yml
  title: ''
  type: SDKs
  url: packages/comfy-deploy-packages.yml
- group: build
  href: https://artifacts.apis.io/comfy-deploy/packages/comfy-deploy-packages.yml
  title: ''
  type: Packages
  url: packages/comfy-deploy-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.comfydeploy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.comfydeploy.com/docs/upgrade/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.comfydeploy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.comfydeploy.com/docs/machines/on-premise-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.comfydeploy.com/
- group: auth
  href: https://artifacts.apis.io/comfy-deploy/security/comfy-deploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comfy-deploy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comfydeploy.com
created: '2026-12-14'
description: ComfyDeploy provides cloud‑hosted ComfyUI services, offering teams GPU‑accelerated workspaces, a playground UI, and one‑click production APIs. Users can share workflows, deploy scalable APIs on H100 and A100 GPUs, and integrate with existing tools without managing infrastructure. The platform aims to simplify AI‑driven image generation for developers and enterprises, delivering reliable performance and easy onboarding.
image: https://www.comfydeploy.com/og.png
json_schemas:
- name: CreateRunResponse
  property_count: 1
  slug: comfy-deploy-create-run-response
- name: DeploymentRunRequest
  property_count: 6
  slug: comfy-deploy-deployment-run-request
- name: WorkflowRunModel
  property_count: 32
  slug: comfy-deploy-workflow-run-model
jsonld:
- class_count: 47
  name: Comfy Deploy Context
  property_count: 114
  slug: comfy-deploy-context
layout: provider
modified: '2026-12-14'
name: Comfy Deploy
nav: Providers
network: true
overview: 'Comfy Deploy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Callbacks API and Run API. Tagged areas include Cloud GPU, ComfyUI, Team Collaboration, and Generative AI.


  The Comfy Deploy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Comfy Deploy''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Comfy Deploy API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: comfy-deploy-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.67
      facet: regulatory
      mean: 17.9
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comfy Deploy Authentication
  slug: comfy-deploy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Comfy Deploy Domain Security
  slug: comfy-deploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comfy-deploy
tags:
- Cloud GPU
- ComfyUI
- Team Collaboration
- Generative AI
website: https://comfydeploy.com
---
