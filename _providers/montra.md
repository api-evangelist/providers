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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Montra Agentic Access
  operation_count: 15
  slug: montra-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- baseURL: https://montra.run
  baseurl_source: declared
  description: The Assets API from Montra, for assets.
  name: Montra Assets API
  slug: montra-assets-api
- baseURL: https://montra.run
  baseurl_source: declared
  description: The Datasets API from Montra, for datasets.
  name: Montra Datasets API
  slug: montra-datasets-api
- baseURL: https://montra.run
  baseurl_source: declared
  description: The Runs API from Montra, for runs.
  name: Montra Runs API
  slug: montra-runs-api
- baseURL: https://montra.run
  baseurl_source: declared
  description: The Workflows API from Montra, for workflows.
  name: Montra Workflows API
  slug: montra-workflows-api
- baseURL: https://montra.run
  baseurl_source: declared
  description: The Workspace API from Montra, for workspace.
  name: Montra Workspace API
  slug: montra-workspace-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/montra/agentic-access/montra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/montra-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/montra/rate-limits/montra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/montra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/montra/plans/montra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/montra-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/montra/rules/montra-rules.yml
  title: ''
  type: Spectral
  url: rules/montra-rules.yml
- group: design
  href: https://artifacts.apis.io/montra/json-ld/montra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/montra-context.jsonld
- group: design
  href: https://artifacts.apis.io/montra/vocabulary/montra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/montra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/montra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/montra/data-model/montra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/montra-data-model.yml
- group: operate
  href: https://artifacts.apis.io/montra/changelog/montra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/montra-changelog.yml
- group: design
  href: https://artifacts.apis.io/montra/conventions/montra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/montra-conventions.yml
- group: design
  href: https://artifacts.apis.io/montra/conventions/montra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/montra-conventions.yml
- group: start
  href: https://artifacts.apis.io/montra/sandbox/montra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/montra-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/montra/lifecycle/montra-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/montra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/montra/lifecycle/montra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/montra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/montra/errors/montra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/montra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/montra/conformance/montra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/montra-conformance.yml
- group: other
  href: https://artifacts.apis.io/montra/overlays/montra-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/montra-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/montra/llms/montra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/montra-llms.txt
- group: build
  href: https://artifacts.apis.io/montra/mcp/montra-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/montra-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/montra/mcp/montra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/montra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/montra/well-known/montra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/montra-well-known.yml
- group: other
  href: https://artifacts.apis.io/montra/hosts/montra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/montra-hosts.yml
- group: other
  href: https://artifacts.apis.io/montra/vendors/montra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/montra-vendors.yml
- group: auth
  href: https://artifacts.apis.io/montra/authentication/montra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/montra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/montra/security/montra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://montra.com
- group: docs
  title: ''
  type: Documentation
  url: https://montra.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://montra.com/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://montra.com/docs/get-started/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.montra.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.montra.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://montra.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://montra.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://montra.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://montra.com/signup
- group: start
  title: ''
  type: Login
  url: https://montra.com/login
- group: operate
  title: ''
  type: Contact
  url: https://montra.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://montra.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://montra.com/privacy
created: '2026-12-22'
description: Montra provides a unified API for evaluating and shipping generative media workflows across images, video, voice, and 3D models. It aggregates models from across the industry alongside their pricing, and offers dataset creation and automated scoring so developers can compare model quality and cost. The service builds datasets from real inputs, tests candidates against custom criteria, and lets teams switch to better-performing models without changing their integration — every call stays on the same endpoint.
image: https://montra.run/opengraph-image.png?opengraph-image.0_fl48zvk2m25.png
json_schemas:
- name: Asset
  property_count: 13
  slug: montra-asset
- name: AssetUpload
  property_count: 5
  slug: montra-asset-upload
- name: DatasetImport
  property_count: 8
  slug: montra-dataset-import
- name: Run
  property_count: 21
  slug: montra-run
- name: RunsImportRequest
  property_count: 5
  slug: montra-runs-import-request
- name: Workflow
  property_count: 11
  slug: montra-workflow
jsonld:
- class_count: 63
  name: Montra Context
  property_count: 122
  slug: montra-context
layout: provider
mcp_servers:
- description: Remote MCP server at montra.run over HTTP requiring OAuth; 39 tools listed.
  name: Montra MCP Server
  slug: montra
modified: '2026-12-24'
name: Montra
nav: Providers
network: true
overview: 'Montra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Assets API, Datasets API, Runs API, and 2 more. Tagged areas include Company, Generative AI, Media, and Marketplace.


  The Montra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Montra''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: Montra Plans Pricing
  plan_count: 3
  slug: montra-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 8
  name: Montra Rate Limits
  slug: montra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Montra API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 5
  slug: montra-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.86
  coverage:
    artifact_dirs: 30
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 59.9
    discoverability: 66.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Montra Authentication
  slug: montra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Montra Domain Security
  slug: montra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: montra-discover-workflows
  slug: montra-discover-workflows
  url: https://artifacts.apis.io/montra/skills/montra-discover-workflows.md
- name: montra-import-rows-into-a-dataset
  slug: montra-import-rows-into-a-dataset
  url: https://artifacts.apis.io/montra/skills/montra-import-rows-into-a-dataset.md
- name: montra-list-and-manage-runs
  slug: montra-list-and-manage-runs
  url: https://artifacts.apis.io/montra/skills/montra-list-and-manage-runs.md
- name: montra-start-and-follow-a-run
  slug: montra-start-and-follow-a-run
  url: https://artifacts.apis.io/montra/skills/montra-start-and-follow-a-run.md
- name: montra-upload-an-asset
  slug: montra-upload-an-asset
  url: https://artifacts.apis.io/montra/skills/montra-upload-an-asset.md
slug: montra
tags:
- Company
- Generative AI
- Media
- Marketplace
website: https://montra.com
---
